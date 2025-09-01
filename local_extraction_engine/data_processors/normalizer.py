#!/usr/bin/env python3
"""
Data Normalizer - Standardize Workflow Data for Supabase

Takes raw data from all workflow modules and normalizes it into
consistent formats for cloud database storage and analysis.

Business Value:
- Consistent data structure across all workflows
- Clean data ready for business intelligence and analytics
- Standardized formats for CRM integration and reporting
- Data quality assurance before cloud upload
- Efficient database operations through consistent schema

Normalization Strategy:
- Convert all workflow-specific data into standard business objects
- Resolve data type inconsistencies and format variations
- Add business intelligence metadata and scoring
- Prepare data for efficient Supabase upload
- Map to FlowAI schema tables
"""

import uuid
import logging
import hashlib
from datetime import datetime
from typing import Dict, List, Any, Optional
import json

class DataNormalizer:
    """
    Standardizes raw workflow data into consistent business objects
    
    Handles data from lease expiration workflow:
    - Property data (specs, location, building details)
    - Tenant data (lease terms, contact info, expiration dates)
    - Contact data (property owners, managers, brokers)
    - Company data (tenant companies, property owners)
    
    Maps to FlowAI schema tables:
    - extracted_properties
    - extracted_tenant_roster  
    - extracted_contacts
    - extracted_companies
    """
    
    def __init__(self):
        """
        Initialize normalizer with:
        - Standard data schemas for each business object type
        - Data validation rules and quality checks
        - Business logic for calculated fields
        - Error handling and data recovery procedures
        """
        self.logger = logging.getLogger(__name__)
        
        # Track normalization statistics
        self.stats = {
            "properties_normalized": 0,
            "tenants_normalized": 0,
            "contacts_normalized": 0,
            "companies_normalized": 0,
            "errors_encountered": 0,
            "start_time": None,
            "end_time": None
        }
        
        # Normalized data storage
        self.normalized_data = {
            "extracted_properties": [],
            "extracted_tenant_roster": [],
            "extracted_contacts": [],
            "extracted_companies": []
        }
        
        # Property type mapping (CoStar ID to name)
        self.property_type_map = {
            1: "Hospitality",
            2: "Industrial", 
            3: "Land",
            5: "Office",
            6: "Retail",
            7: "Flex",
            8: "Apartment",
            10: "Health Care",
            11: "Self Storage",
            12: "Seniors Housing",
            13: "Health Care",
            15: "Sports & Entertainment",
            16: "Homes",
            31: "Data Center"
        }
    
    def normalize_workflow_data(self, workflow_results: Dict[str, Any], created_by_user_id: str) -> Dict[str, List[Dict]]:
        """
        Normalize complete workflow results into FlowAI schema format
        
        Args:
            workflow_results: Raw workflow results from lease_expiration.py
            created_by_user_id: UUID of user who created the extraction
        
        Returns:
            Dictionary containing normalized data for each FlowAI table
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("Starting data normalization process...")
            
            # Extract workflow data
            workflow_data = workflow_results.get("data", {})
            extraction_date = workflow_results.get("extraction_date")
            
            # Normalize each data type
            self._normalize_properties(workflow_data, created_by_user_id, extraction_date)
            self._normalize_tenant_rosters(workflow_data, created_by_user_id, extraction_date)
            self._normalize_contacts(workflow_data, created_by_user_id, extraction_date)
            self._normalize_companies(workflow_data, created_by_user_id, extraction_date)
            
            self.stats["end_time"] = datetime.now()
            self._log_normalization_summary()
            
            return self.normalized_data
            
        except Exception as e:
            self.logger.error(f"Data normalization failed: {str(e)}")
            self.stats["errors_encountered"] += 1
            return self.normalized_data
    
    def _normalize_properties(self, workflow_data: Dict, created_by_user_id: str, extraction_date: str):
        """
        Normalize property data to extracted_properties table format
        """
        properties_data = workflow_data.get("properties", [])
        property_details = {item["property_id"]: item["details"] for item in workflow_data.get("property_details", [])}
        
        for prop_record in properties_data:
            try:
                property_data = prop_record.get("property_data", {})
                property_id = prop_record.get("property_id")
                details = property_details.get(property_id, {})
                
                # Build normalized property record
                normalized_property = {
                    "id": str(uuid.uuid4()),
                    "costar_property_id": property_id,
                    "extraction_session_id": f"lease_exp_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                    "extraction_date": datetime.fromisoformat(extraction_date.replace('Z', '+00:00')).date(),
                    "created_by": created_by_user_id,
                    
                    # Basic property information
                    "property_name": property_data.get("name") or property_data.get("propertyName"),
                    "building_address": self._format_address(property_data.get("address")),
                    "city": property_data.get("city"),
                    "state_code": property_data.get("stateCode") or property_data.get("state"),
                    "postal_code": property_data.get("postalCode") or property_data.get("zipCode"),
                    "county": property_data.get("county"),
                    "latitude": self._safe_decimal(property_data.get("latitude")),
                    "longitude": self._safe_decimal(property_data.get("longitude")),
                    "market_id": property_data.get("marketId"),
                    "submarket": property_data.get("submarket"),
                    
                    # Property type and classification
                    "property_type_id": property_data.get("propertyTypeId", 5),  # Default to Office
                    "property_type": self.property_type_map.get(property_data.get("propertyTypeId", 5), "Office"),
                    
                    # Building details from GraphQL
                    "building_class": self._extract_building_class(details),
                    "total_building_sf": self._extract_building_area(details),
                    "year_built": self._extract_year_built(details),
                    "year_renovated": self._extract_year_renovated(details),
                    "stories": self._extract_stories(details),
                    "elevators": self._extract_elevators(details),
                    "ceiling_height": self._extract_ceiling_height(details),
                    "parking_ratio": self._extract_parking_ratio(details),
                    "parking_spaces": self._extract_parking_spaces(details),
                    
                    # Additional property information
                    "building_description": details.get("propertyDescription"),
                    "walk_score": details.get("walkScore"),
                    "transit_score": details.get("transitScore"),
                    
                    # Workflow metadata
                    "qualified_tenants_count": prop_record.get("qualified_tenants_count", 0),
                    
                    # System fields
                    "data_confidence_score": 95,  # High confidence from CoStar API
                    "is_active": True,
                    "created_at": datetime.now(),
                    "updated_at": datetime.now()
                }
                
                # Clean None values and add to normalized data
                normalized_property = {k: v for k, v in normalized_property.items() if v is not None}
                self.normalized_data["extracted_properties"].append(normalized_property)
                self.stats["properties_normalized"] += 1
                
            except Exception as e:
                self.logger.error(f"Error normalizing property {property_id}: {str(e)}")
                self.stats["errors_encountered"] += 1
    
    def _normalize_tenant_rosters(self, workflow_data: Dict, created_by_user_id: str, extraction_date: str):
        """
        Normalize tenant roster data to extracted_tenant_roster table format
        """
        tenant_rosters = workflow_data.get("tenant_rosters", [])
        
        for roster_record in tenant_rosters:
            try:
                property_id = roster_record.get("property_id")
                qualified_tenants = roster_record.get("qualified_tenants", [])
                
                for tenant in qualified_tenants:
                    # Build normalized tenant record
                    normalized_tenant = {
                        "id": str(uuid.uuid4()),
                        "costar_tenant_id": tenant.get("tenantId"),
                        "costar_property_id": property_id,
                        "extraction_session_id": f"lease_exp_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                        "extraction_date": datetime.fromisoformat(extraction_date.replace('Z', '+00:00')).date(),
                        "created_by": created_by_user_id,
                        
                        # Tenant information
                        "tenant_name": tenant.get("tenantName"),
                        "tenant_key": tenant.get("tenantKey"),
                        
                        # Lease information
                        "area_occupied_sf": self._extract_area_occupied(tenant),
                        "lease_expiration_date": self._extract_lease_expiration_date(tenant),
                        "is_anchor_tenant": tenant.get("isAnchor", False),
                        
                        # Additional fields with defaults
                        "occupancy_status": "Current",  # These are current tenants
                        "as_of_date": datetime.now().date(),
                        "data_source": "CoStar API",
                        "is_verified": True,  # CoStar data is verified
                        "is_active": True,
                        "created_at": datetime.now(),
                        "updated_at": datetime.now()
                    }
                    
                    # Clean None values and add to normalized data
                    normalized_tenant = {k: v for k, v in normalized_tenant.items() if v is not None}
                    self.normalized_data["extracted_tenant_roster"].append(normalized_tenant)
                    self.stats["tenants_normalized"] += 1
                    
            except Exception as e:
                self.logger.error(f"Error normalizing tenant roster for property {property_id}: {str(e)}")
                self.stats["errors_encountered"] += 1
    
    def _normalize_contacts(self, workflow_data: Dict, created_by_user_id: str, extraction_date: str):
        """
        Normalize contact data to extracted_contacts table format
        """
        property_contacts = workflow_data.get("property_contacts", [])
        
        for contact_record in property_contacts:
            try:
                property_id = contact_record.get("property_id")
                contacts_data = contact_record.get("contacts", {})
                
                # Extract different types of contacts
                contact_types = [
                    ("trueOwner", "Owner"),
                    ("recordedOwner", "Owner"), 
                    ("propertyManager", "Property Manager"),
                    ("primaryLeasing", "Leasing Agent"),
                    ("leasingCompany", "Leasing Company"),
                    ("saleBroker", "Broker")
                ]
                
                for contact_field, contact_type in contact_types:
                    contact_info = contacts_data.get(contact_field)
                    if contact_info and isinstance(contact_info, dict):
                        
                        # Build normalized contact record
                        normalized_contact = {
                            "id": str(uuid.uuid4()),
                            "costar_contact_id": contact_info.get("contactId") or contact_info.get("id"),
                            "extraction_date": datetime.fromisoformat(extraction_date.replace('Z', '+00:00')).date(),
                            "created_by": created_by_user_id,
                            
                            # Contact information
                            "first_name": contact_info.get("firstName"),
                            "last_name": contact_info.get("lastName"),
                            "full_name": contact_info.get("name") or contact_info.get("fullName"),
                            "title": contact_info.get("title"),
                            "contact_type": contact_type,
                            "email_address": contact_info.get("email"),
                            "phone_number": contact_info.get("phone"),
                            
                            # Company information
                            "brokerage_company": contact_info.get("company"),
                            
                            # System fields
                            "is_active": True,
                            "created_at": datetime.now(),
                            "updated_at": datetime.now()
                        }
                        
                        # Only add if we have meaningful contact data
                        if any([normalized_contact.get("full_name"), normalized_contact.get("email_address"), normalized_contact.get("phone_number")]):
                            # Clean None values and add to normalized data
                            normalized_contact = {k: v for k, v in normalized_contact.items() if v is not None}
                            self.normalized_data["extracted_contacts"].append(normalized_contact)
                            self.stats["contacts_normalized"] += 1
                
            except Exception as e:
                self.logger.error(f"Error normalizing contacts for property {property_id}: {str(e)}")
                self.stats["errors_encountered"] += 1
    
    def _normalize_companies(self, workflow_data: Dict, created_by_user_id: str, extraction_date: str):
        """
        Normalize company data to extracted_companies table format
        """
        # Extract companies from tenant data
        tenant_rosters = workflow_data.get("tenant_rosters", [])
        
        processed_companies = set()  # Avoid duplicates
        
        for roster_record in tenant_rosters:
            try:
                qualified_tenants = roster_record.get("qualified_tenants", [])
                
                for tenant in qualified_tenants:
                    company_name = tenant.get("tenantName")
                    if company_name and company_name not in processed_companies:
                        
                        # Build normalized company record
                        normalized_company = {
                            "id": str(uuid.uuid4()),
                            "costar_company_id": tenant.get("tenantId"),  # Use tenant ID as company ID
                            "extraction_date": datetime.fromisoformat(extraction_date.replace('Z', '+00:00')).date(),
                            "created_by": created_by_user_id,
                            
                            # Company information
                            "company_name": company_name,
                            "company_type": "Tenant",  # These are all tenants from lease expiration workflow
                            
                            # Space information
                            "space_portfolio": [{
                                "property_id": roster_record.get("property_id"),
                                "area_occupied": self._extract_area_occupied(tenant),
                                "lease_expiration": self._extract_lease_expiration_date(tenant),
                                "is_anchor": tenant.get("isAnchor", False)
                            }],
                            
                            # System fields
                            "is_active": True,
                            "created_at": datetime.now(),
                            "updated_at": datetime.now()
                        }
                        
                        # Clean None values and add to normalized data
                        normalized_company = {k: v for k, v in normalized_company.items() if v is not None}
                        self.normalized_data["extracted_companies"].append(normalized_company)
                        self.stats["companies_normalized"] += 1
                        processed_companies.add(company_name)
                
            except Exception as e:
                self.logger.error(f"Error normalizing companies from tenant roster: {str(e)}")
                self.stats["errors_encountered"] += 1
    
    # Helper methods for data extraction and formatting
    
    def _format_address(self, address_data) -> Optional[str]:
        """Format address data into a single string"""
        if isinstance(address_data, dict):
            parts = []
            for field in ["street", "address1", "address"]:
                if address_data.get(field):
                    parts.append(str(address_data[field]))
            return ", ".join(parts) if parts else None
        elif isinstance(address_data, str):
            return address_data
        return None
    
    def _safe_decimal(self, value, precision=8) -> Optional[float]:
        """Safely convert value to decimal with specified precision"""
        if value is None:
            return None
        try:
            return round(float(value), precision)
        except (ValueError, TypeError):
            return None
    
    def _extract_building_class(self, details: Dict) -> Optional[str]:
        """Extract building class from property details"""
        building_info = details.get("building", {})
        return building_info.get("buildingClass")
    
    def _extract_building_area(self, details: Dict) -> Optional[int]:
        """Extract building area from property details"""
        building_info = details.get("building", {})
        area = building_info.get("buildingArea")
        return int(area) if area else None
    
    def _extract_year_built(self, details: Dict) -> Optional[int]:
        """Extract year built from property details"""
        building_info = details.get("building", {})
        year = building_info.get("year_built") or building_info.get("yearBuilt")
        return int(year) if year else None
    
    def _extract_year_renovated(self, details: Dict) -> Optional[int]:
        """Extract year renovated from property details"""
        building_info = details.get("building", {})
        year = building_info.get("year_renovated") or building_info.get("yearRenovated")
        return int(year) if year else None
    
    def _extract_stories(self, details: Dict) -> Optional[int]:
        """Extract number of stories from property details"""
        building_info = details.get("building", {})
        stories = building_info.get("stories")
        return int(stories) if stories else None
    
    def _extract_elevators(self, details: Dict) -> Optional[int]:
        """Extract number of elevators from property details"""
        building_info = details.get("building", {})
        elevators = building_info.get("elevators")
        return int(elevators) if elevators else None
    
    def _extract_ceiling_height(self, details: Dict) -> Optional[str]:
        """Extract ceiling height from property details"""
        building_info = details.get("building", {})
        return building_info.get("ceilingHeight")
    
    def _extract_parking_ratio(self, details: Dict) -> Optional[float]:
        """Extract parking ratio from property details"""
        building_info = details.get("building", {})
        parking_desc = building_info.get("parkingDescription", {})
        return self._safe_decimal(parking_desc.get("parkingRatio"))
    
    def _extract_parking_spaces(self, details: Dict) -> Optional[int]:
        """Extract total parking spaces from property details"""
        building_info = details.get("building", {})
        parking_desc = building_info.get("parkingDescription", {})
        parking_types = parking_desc.get("parkingType", [])
        
        if isinstance(parking_types, list):
            total_spaces = sum(pt.get("spaces", 0) for pt in parking_types if isinstance(pt, dict))
            return total_spaces if total_spaces > 0 else None
        return None
    
    def _extract_area_occupied(self, tenant: Dict) -> Optional[int]:
        """Extract area occupied from tenant data"""
        area_info = tenant.get("areaOccupied", {})
        raw_area = area_info.get("raw")
        return int(raw_area) if raw_area else None
    
    def _extract_lease_expiration_date(self, tenant: Dict) -> Optional[str]:
        """Extract lease expiration date from tenant data"""
        expiration_info = tenant.get("leaseExpirationDate", {})
        raw_date = expiration_info.get("raw")
        if raw_date:
            try:
                # Validate date format and return as date
                datetime.strptime(raw_date, "%Y-%m-%d")
                return raw_date
            except ValueError:
                self.logger.warning(f"Invalid date format: {raw_date}")
        return None
    
    def _log_normalization_summary(self):
        """Log summary of normalization process"""
        duration = self.stats["end_time"] - self.stats["start_time"]
        
        self.logger.info("=== Data Normalization Summary ===")
        self.logger.info(f"Properties normalized: {self.stats['properties_normalized']}")
        self.logger.info(f"Tenants normalized: {self.stats['tenants_normalized']}")
        self.logger.info(f"Contacts normalized: {self.stats['contacts_normalized']}")
        self.logger.info(f"Companies normalized: {self.stats['companies_normalized']}")
        self.logger.info(f"Errors encountered: {self.stats['errors_encountered']}")
        self.logger.info(f"Duration: {duration}")
    
    def get_normalization_stats(self) -> Dict[str, Any]:
        """Get normalization statistics"""
        return self.stats.copy()
    
    def get_normalized_data(self) -> Dict[str, List[Dict]]:
        """Get all normalized data"""
        return self.normalized_data.copy()


# JSONL Normalizer Functions for v0 Workflow
# Pure functions for simple JSONL output (no IO, no network)

def normalize_property(property_info: Dict, as_of: str) -> Optional[Dict]:
    """
    Normalize property info to properties.jsonl format
    
    Args:
        property_info: Raw property data from getPropertyInfo
        as_of: Timestamp string
        
    Returns:
        Normalized property record or None if invalid
    """
    if not property_info or not property_info.get('propertyId'):
        return None
    
    try:
        record = {
            'property_id': property_info.get('propertyId'),
            'property_type': property_info.get('propertyType'),
            'property_subtype': property_info.get('propertySubtype'),
            'building_area_total': property_info.get('buildingAreaTotal'),
            'year_built': property_info.get('yearBuilt'),
            'percent_leased': property_info.get('percentLeased'),
            'as_of': as_of
        }
        
        # Address fields
        address = property_info.get('address', {})
        if address:
            record['city'] = address.get('city')
            record['state'] = address.get('state')
            record['postal_code'] = address.get('postalCode')
            record['country_code'] = address.get('countryCode')
        
        # Location
        record['latitude'] = property_info.get('latitude')
        record['longitude'] = property_info.get('longitude')
        
        # Photo
        primary_photo = property_info.get('primaryPhoto')
        if primary_photo:
            record['primary_photo_url'] = primary_photo.get('url')
        
        # For lease data
        for_lease = property_info.get('forLease', {})
        if for_lease:
            record['for_lease'] = {
                'space_count': for_lease.get('spaceCount'),
                'area_total': for_lease.get('areaTotal'),
                'contig_area': for_lease.get('contigArea'),
                'rent_act_min': for_lease.get('rentActMin'),
                'rent_act_max': for_lease.get('rentActMax'),
                'rent_basis': for_lease.get('rentBasis'),
                'tmi': for_lease.get('tmi')
            }
        
        # For sale data
        for_sale = property_info.get('forSale', {})
        if for_sale:
            record['for_sale'] = {
                'sale_price': for_sale.get('salePrice'),
                'cap_rate_min': for_sale.get('capRateMin'),
                'cap_rate_max': for_sale.get('capRateMax'),
                'date_on_market': for_sale.get('dateOnMarket'),
                'status_id': for_sale.get('statusId'),
                'listing_company_id': for_sale.get('companyId')
            }
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_space(space: Dict, property_id: int, as_of: str) -> Optional[Dict]:
    """
    Normalize space data to spaces.jsonl format
    
    Args:
        space: Raw space data from Lease_Info
        property_id: Property ID
        as_of: Timestamp string
        
    Returns:
        Normalized space record or None if invalid
    """
    if not space or not space.get('spaceId'):
        return None
    
    try:
        record = {
            'space_id': space.get('spaceId'),
            'property_id': property_id,
            'suite': space.get('suite'),
            'floor': space.get('floor'),
            'space_use': space.get('spaceUse'),
            'space_type': space.get('spaceType'),
            'available_area': space.get('availableArea'),
            'contiguous_floor_area': space.get('contiguousFloorArea'),
            'building_contiguous': space.get('buildingContiguous'),
            'rent_range': space.get('rentRange'),
            'lease_term': space.get('leaseTerm'),
            'status': space.get('status'),
            'has_photo': space.get('hasPhoto'),
            'has_floor_plan': space.get('hasFloorPlan'),
            'as_of': as_of
        }
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_tenant(tenant: Dict, as_of: str) -> Optional[Dict]:
    """
    Normalize tenant data to tenants.jsonl format
    
    Args:
        tenant: Raw tenant data from Tenants_Info
        as_of: Timestamp string
        
    Returns:
        Normalized tenant record or None if invalid
    """
    if not tenant or not tenant.get('tenantId'):
        return None
    
    try:
        record = {
            'tenant_id': tenant.get('tenantId'),
            'tenant_name': tenant.get('tenantName'),
            'as_of': as_of
        }
        
        # Add optional fields if present
        if tenant.get('industry'):
            record['industry'] = tenant.get('industry')
        if tenant.get('website'):
            record['website'] = tenant.get('website')
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_lease(tenant_record: Dict, property_id: int, space_id: Optional[int], as_of: str) -> Optional[Dict]:
    """
    Normalize lease data to leases.jsonl format
    
    Args:
        tenant_record: Raw tenant data from Tenants_Info
        property_id: Property ID
        space_id: Space ID (nullable)
        as_of: Timestamp string
        
    Returns:
        Normalized lease record or None if invalid
    """
    if not tenant_record or not tenant_record.get('tenantId'):
        return None
    
    try:
        # Create synthetic lease ID
        lease_key = f"{property_id}_{tenant_record.get('tenantId')}"
        lease_id = hashlib.md5(lease_key.encode()).hexdigest()[:16]
        
        record = {
            'lease_id': lease_id,
            'property_id': property_id,
            'tenant_id': tenant_record.get('tenantId'),
            'space_id': space_id,
            'is_anchor': tenant_record.get('isAnchor', False),
            'as_of': as_of
        }
        
        # Expiration date
        expiration_data = tenant_record.get('leaseExpirationDate', {})
        if expiration_data and expiration_data.get('raw'):
            record['expiration_date'] = expiration_data.get('raw')
        
        # Area occupied
        area_data = tenant_record.get('areaOccupied', {})
        if area_data and area_data.get('raw'):
            record['area_occupied_raw'] = area_data.get('raw')
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_company(company: Dict, as_of: str) -> Optional[Dict]:
    """
    Normalize company data to companies.jsonl format
    
    Args:
        company: Raw company data from CompaniesSearchWithData
        as_of: Timestamp string
        
    Returns:
        Normalized company record or None if invalid
    """
    if not company or not company.get('id'):
        return None
    
    try:
        record = {
            'company_id': company.get('id'),
            'company_key': company.get('companyKey'),
            'name': company.get('name'),
            'number_of_properties': company.get('numberOfProperties'),
            'primary_property_type': company.get('primaryPropertyType'),
            'territory': company.get('territory'),
            'as_of': as_of
        }
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_contact(contact: Dict, company_id: Optional[int], as_of: str) -> Optional[Dict]:
    """
    Normalize contact data to contacts.jsonl format
    
    Args:
        contact: Raw contact data from CompanyContactsListResults
        company_id: Company ID (nullable)
        as_of: Timestamp string
        
    Returns:
        Normalized contact record or None if invalid
    """
    if not contact or not contact.get('fullName'):
        return None
    
    try:
        # Create synthetic contact ID
        contact_key = f"{contact.get('fullName')}_{contact.get('companyName', '')}"
        contact_id = hashlib.md5(contact_key.encode()).hexdigest()[:16]
        
        record = {
            'contact_id': contact_id,
            'company_id': company_id,
            'full_name': contact.get('fullName'),
            'title': contact.get('title'),
            'role': contact.get('role'),
            'email': contact.get('email'),
            'address': contact.get('address'),
            'city': contact.get('city'),
            'state': contact.get('state'),
            'country': contact.get('country'),
            'website': contact.get('website'),
            'linkedin': contact.get('linkedIn'),
            'as_of': as_of
        }
        
        # Phone numbers
        phone_numbers = contact.get('phoneNumbers', {})
        if phone_numbers:
            if phone_numbers.get('office'):
                record['phone_office'] = phone_numbers.get('office')
            if phone_numbers.get('mobile'):
                record['phone_mobile'] = phone_numbers.get('mobile')
        
        # Remove None values
        return {k: v for k, v in record.items() if v is not None}
        
    except Exception:
        return None


def normalize_property_company(property_id: int, company_id: int, relationship_type: str, as_of: str) -> Optional[Dict]:
    """
    Normalize property-company relationship to property_company_relationships.jsonl format
    
    Args:
        property_id: Property ID
        company_id: Company ID  
        relationship_type: Relationship type ('trueOwner' or 'recordedOwner')
        as_of: Timestamp string
        
    Returns:
        Normalized relationship record or None if invalid
    """
    if not property_id or not company_id or not relationship_type:
        return None
    
    try:
        record = {
            'property_id': property_id,
            'company_id': company_id,
            'relationship_type': relationship_type,
            'source': 'property_info',
            'as_of': as_of
        }
        
        return record
        
    except Exception:
        return None