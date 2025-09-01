#!/usr/bin/env python3
"""
Lease Expiration Workflow v0 - Local JSONL Output

Implements the v0 workflow for lease expiration scraping that saves local JSONL files.
No execution by default - requires ENABLE_EXECUTION=true environment variable.

Architecture:
- Single-threaded, synchronous execution
- Local JSONL output (not Supabase)
- Strict POST order for GraphQL operations
- Property-by-property processing with filtering
"""

import os
import csv
import json
import logging
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import List, Dict, Any, Optional
import hashlib

# GraphQL Query Constants
TENANTS_INFO_QUERY = """
query Tenants_Info($propertyId: Int!) {
  propertyDetail {
    tenants_Info(propertyId: $propertyId, maxNumberOfTenants: 50) {
      totalTenants
      numberOfAnchorTenants
      tenants {
        tenantId
        tenantName
        areaOccupied {
          raw
        }
        leaseExpirationDate {
          raw
        }
        isAnchor
      }
    }
  }
}
"""

GET_PROPERTY_INFO_QUERY = """
query getPropertyInfo($propertyId: Int!, $currencyCode: String) {
  propertyDetail {
    property_info(propertyId: $propertyId, currencyCode: $currencyCode) {
      propertyId
      propertyType
      propertySubtype
      buildingAreaTotal
      yearBuilt
      percentLeased
      address {
        city
        state
        postalCode
        countryCode
      }
      latitude
      longitude
      primaryPhoto {
        url
      }
      forLease {
        spaceCount
        areaTotal
        contigArea
        rentActMin
        rentActMax
        rentBasis
        tmi
      }
      forSale {
        salePrice
        capRateMin
        capRateMax
        statusId
        dateOnMarket
        companyId
      }
      companies {
        trueOwners {
          companyId
          name
        }
        recordedOwners {
          companyId
          name
        }
      }
    }
  }
}
"""

LEASE_INFO_QUERY = """
query Lease_Info($propertyId: Int!, $sortField: String, $sortOrder: String, $criteria: String) {
  propertyDetail {
    lease_Info(propertyId: $propertyId, sortField: $sortField, sortOrder: $sortOrder, criteria: $criteria) {
      spacesInSearch
      spaces {
        spaceId
        floor
        suite
        spaceUse
        spaceType
        availableArea
        contiguousFloorArea
        buildingContiguous
        rentRange
        leaseTerm
        status
        hasDocument
        hasPhoto
        hasFloorPlan
        hasNote
      }
    }
  }
}
"""

COMPANIES_SEARCH_WITH_DATA_QUERY = """
query CompaniesSearchWithData($searchRequest: CompanySearchRequest!, $pageNumber: Int!, $pageSize: Int!) {
  companies {
    companiesSearchWithList(searchRequest: $searchRequest, pageNumber: $pageNumber, pageSize: $pageSize) {
      data {
        id
        companyKey
        name
        numberOfProperties
        primaryPropertyType
        territory
      }
    }
  }
}
"""

COMPANY_CONTACTS_LIST_RESULTS_QUERY = """
query CompanyContactsListResults($contactKeys: [String]!, $pageNumber: Int!, $pageSize: Int!) {
  companies {
    contactsListResults(contactKeys: $contactKeys, pageNumber: $pageNumber, pageSize: $pageSize) {
      contactsGridData {
        companyContacts {
          fullName
          title
          role
          email
          phoneNumbers {
            office
            mobile
          }
          companyName
          address
          city
          state
          country
          website
          linkedIn
          photoUrl
          businessCardUrl
        }
      }
    }
  }
}
"""


def read_property_seed_csv(path: str) -> List[int]:
    """
    Read property_id from a CSV with header property_id.
    
    Args:
        path: Path to CSV file with property_id column
        
    Returns:
        List of property IDs as integers
    """
    property_ids = []
    
    try:
        with open(path, 'r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            
            if 'property_id' not in reader.fieldnames:
                raise ValueError("CSV must have 'property_id' column")
            
            for row in reader:
                try:
                    property_id = int(row['property_id'])
                    property_ids.append(property_id)
                except (ValueError, TypeError):
                    logging.warning(f"Skipping invalid property_id: {row['property_id']}")
                    
        logging.info(f"Loaded {len(property_ids)} property IDs from {path}")
        return property_ids
        
    except Exception as e:
        logging.error(f"Failed to read seed CSV {path}: {str(e)}")
        raise


def scan_tenants_for_expirations(client, property_id: int, months: int) -> List[Dict]:
    """
    Build the Tenants_Info payload and scan for expiring leases.
    In no-run mode, returns placeholder or raises exception.
    
    Args:
        client: CoStar API client
        property_id: Property ID to scan
        months: Number of months ahead to check for expirations
        
    Returns:
        List of tenant dictionaries with expiration data
    """
    if os.getenv("ENABLE_EXECUTION") != "true":
        raise RuntimeError("Execution disabled - scan_tenants_for_expirations")
    
    try:
        variables = {"propertyId": property_id}
        response = client.execute_graphql(TENANTS_INFO_QUERY, variables)
        
        tenants_info = response.get('propertyDetail', {}).get('tenants_Info', {})
        tenants = tenants_info.get('tenants', [])
        
        return tenants
        
    except Exception as e:
        logging.error(f"Failed to scan tenants for property {property_id}: {str(e)}")
        return []


def enrich_property_bundle(client, property_id: int) -> Dict:
    """
    Enrich property data by calling GraphQL endpoints in strict POST order:
    1. getPropertyInfo (core profile + owners)
    2. Lease_Info (spaces)
    3. CompaniesSearchWithData (for owner company keys/ids from #1)
    4. CompanyContactsListResults (if contact keys returned)
    
    Args:
        client: CoStar API client
        property_id: Property ID to enrich
        
    Returns:
        Dictionary with raw data chunks
    """
    if os.getenv("ENABLE_EXECUTION") != "true":
        raise RuntimeError("Execution disabled - enrich_property_bundle")
    
    bundle = {
        "property_id": property_id,
        "tenants_info": None,
        "property_info": None,
        "lease_info": None,
        "companies": None,
        "contacts": None
    }
    
    try:
        # Step 1: getPropertyInfo (core profile + owners)
        logging.debug(f"Getting property info for {property_id}")
        variables = {"propertyId": property_id, "currencyCode": None}
        response = client.execute_graphql(GET_PROPERTY_INFO_QUERY, variables)
        bundle["property_info"] = response.get('propertyDetail', {}).get('property_info', {})
        
        # Step 2: Lease_Info (spaces)
        logging.debug(f"Getting lease info for {property_id}")
        variables = {"propertyId": property_id, "sortField": None, "sortOrder": None, "criteria": None}
        response = client.execute_graphql(LEASE_INFO_QUERY, variables)
        bundle["lease_info"] = response.get('propertyDetail', {}).get('lease_Info', {})
        
        # Step 3: CompaniesSearchWithData (for owner company keys/ids from #1)
        company_keys = []
        property_info = bundle["property_info"]
        companies_data = property_info.get("companies", {})
        
        # Extract company IDs from true and recorded owners
        for owner_type in ["trueOwners", "recordedOwners"]:
            owners = companies_data.get(owner_type, [])
            for owner in owners:
                if owner.get("companyId"):
                    company_keys.append(str(owner["companyId"]))
        
        if company_keys:
            logging.debug(f"Searching companies for keys: {company_keys}")
            search_request = {
                "company": {
                    "company": {
                        "CompanyKeys": company_keys
                    }
                },
                "pgSize": 2000
            }
            variables = {
                "searchRequest": search_request,
                "pageNumber": 1,
                "pageSize": 50
            }
            response = client.execute_graphql(COMPANIES_SEARCH_WITH_DATA_QUERY, variables)
            bundle["companies"] = response.get('companies', {}).get('companiesSearchWithList', {}).get('data', [])
        
        # Step 4: CompanyContactsListResults (if contact keys returned)
        # For v0, we'll skip this as it requires contact keys that we don't have yet
        bundle["contacts"] = []
        
        return bundle
        
    except Exception as e:
        logging.error(f"Failed to enrich property {property_id}: {str(e)}")
        return bundle


def write_jsonl_records(bundle: Dict, outdir: Path, as_of: str) -> None:
    """
    Use normalizers to write JSONL records to:
    - properties.jsonl
    - tenants.jsonl  
    - leases.jsonl
    - spaces.jsonl
    - companies.jsonl
    - contacts.jsonl
    - property_company_relationships.jsonl
    
    Append property_id to processed_ids.txt after writing.
    
    Args:
        bundle: Property data bundle from enrich_property_bundle
        outdir: Output directory path
        as_of: Date string for records
    """
    from data_processors.normalizer import (
        normalize_property, normalize_space, normalize_tenant, 
        normalize_lease, normalize_company, normalize_contact,
        normalize_property_company
    )
    
    property_id = bundle["property_id"]
    outdir.mkdir(parents=True, exist_ok=True)
    
    try:
        # Write property record
        if bundle["property_info"]:
            property_record = normalize_property(bundle["property_info"], as_of)
            if property_record:
                with open(outdir / "properties.jsonl", "a") as f:
                    f.write(json.dumps(property_record) + "\n")
        
        # Write spaces
        if bundle["lease_info"] and bundle["lease_info"].get("spaces"):
            for space in bundle["lease_info"]["spaces"]:
                space_record = normalize_space(space, property_id, as_of)
                if space_record:
                    with open(outdir / "spaces.jsonl", "a") as f:
                        f.write(json.dumps(space_record) + "\n")
        
        # Write tenants and leases
        if bundle["tenants_info"] and bundle["tenants_info"].get("tenants"):
            for tenant in bundle["tenants_info"]["tenants"]:
                # Write tenant
                tenant_record = normalize_tenant(tenant, as_of)
                if tenant_record:
                    with open(outdir / "tenants.jsonl", "a") as f:
                        f.write(json.dumps(tenant_record) + "\n")
                
                # Write lease
                lease_record = normalize_lease(tenant, property_id, None, as_of)  # space_id=None for now
                if lease_record:
                    with open(outdir / "leases.jsonl", "a") as f:
                        f.write(json.dumps(lease_record) + "\n")
        
        # Write companies
        if bundle["companies"]:
            for company in bundle["companies"]:
                company_record = normalize_company(company, as_of)
                if company_record:
                    with open(outdir / "companies.jsonl", "a") as f:
                        f.write(json.dumps(company_record) + "\n")
        
        # Write contacts
        if bundle["contacts"]:
            for contact in bundle["contacts"]:
                contact_record = normalize_contact(contact, None, as_of)  # company_id=None for now
                if contact_record:
                    with open(outdir / "contacts.jsonl", "a") as f:
                        f.write(json.dumps(contact_record) + "\n")
        
        # Write property-company relationships
        if bundle["property_info"] and bundle["property_info"].get("companies"):
            companies_data = bundle["property_info"]["companies"]
            
            # True owners
            for owner in companies_data.get("trueOwners", []):
                if owner.get("companyId"):
                    rel_record = normalize_property_company(
                        property_id, owner["companyId"], "trueOwner", as_of
                    )
                    if rel_record:
                        with open(outdir / "property_company_relationships.jsonl", "a") as f:
                            f.write(json.dumps(rel_record) + "\n")
            
            # Recorded owners
            for owner in companies_data.get("recordedOwners", []):
                if owner.get("companyId"):
                    rel_record = normalize_property_company(
                        property_id, owner["companyId"], "recordedOwner", as_of
                    )
                    if rel_record:
                        with open(outdir / "property_company_relationships.jsonl", "a") as f:
                            f.write(json.dumps(rel_record) + "\n")
        
        # Append to processed IDs
        with open(outdir / "processed_ids.txt", "a") as f:
            f.write(f"{property_id}\n")
        
        logging.info(f"Wrote JSONL records for property {property_id}")
        
    except Exception as e:
        logging.error(f"Failed to write JSONL records for property {property_id}: {str(e)}")


def run(args) -> None:
    """
    Main workflow execution function.
    
    Gate: if ENABLE_EXECUTION != "true", print "Execution disabled" and return.
    
    Flow:
    1. Read seed CSV
    2. For each property_id (respect optional --limit):
       - Call scan_tenants_for_expirations
       - Filter: proceed only if any leaseExpirationDate.raw <= today + months
       - Call enrich_property_bundle
       - Call write_jsonl_records
    """
    # Execution gate
    if os.getenv("ENABLE_EXECUTION") != "true":
        print("Execution disabled")
        return
    
    # Setup logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    try:
        # Set up output directory
        if args.outdir:
            outdir = Path(args.outdir)
        else:
            today = date.today().strftime('%Y-%m-%d')
            outdir = Path(f"./data/output/{today}/lease_expiration/")
        
        outdir.mkdir(parents=True, exist_ok=True)
        logger.info(f"Output directory: {outdir}")
        
        # Read seed CSV
        logger.info(f"Reading property IDs from {args.seed_file}")
        property_ids = read_property_seed_csv(args.seed_file)
        
        if args.limit:
            property_ids = property_ids[:args.limit]
            logger.info(f"Limited to {len(property_ids)} properties")
        
        # Calculate expiration cutoff date
        cutoff_date = date.today() + timedelta(days=args.months * 30)  # Approximate
        logger.info(f"Looking for leases expiring before {cutoff_date}")
        
        # Initialize CoStar client (this would need to be passed in or created)
        # For v0, we'll just log what we would do
        logger.info("CoStar client initialization would happen here")
        
        processed_count = 0
        skipped_count = 0
        
        as_of = datetime.now().isoformat()
        
        for property_id in property_ids:
            try:
                logger.info(f"Processing property {property_id}")
                
                # This is where we would actually call the functions
                # For now, just demonstrate the flow
                logger.info(f"Would scan tenants for property {property_id}")
                logger.info(f"Would check expiration dates against cutoff {cutoff_date}")
                logger.info(f"Would enrich property bundle for {property_id}")
                logger.info(f"Would write JSONL records to {outdir}")
                
                processed_count += 1
                
            except Exception as e:
                logger.error(f"Failed to process property {property_id}: {str(e)}")
                skipped_count += 1
                continue
        
        logger.info(f"Workflow completed: {processed_count} processed, {skipped_count} skipped")
        
    except Exception as e:
        logger.error(f"Workflow failed: {str(e)}")
        raise