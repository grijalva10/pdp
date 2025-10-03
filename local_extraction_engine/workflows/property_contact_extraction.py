#!/usr/bin/env python3
"""
Property Contact Extraction Workflow

A specialized CoStar data extraction workflow that focuses on finding property true owners
with complete contact information. Designed for lead generation and business development.

Key Features:
- Searches Southern California office properties (max 3 stories, 4+ acres)
- Extracts true owner companies and contact persons
- Filters for complete contact info (company, name, phone, email)
- Creates relationship mappings between properties, companies, and contacts
- Exports to both JSON and CSV formats for easy use

Workflow Process:
1. Property Search: Uses CoStar's list-properties endpoint with custom criteria
2. Property Details: GraphQL extraction of building specifications
3. Contact Extraction: GraphQL extraction focusing on trueOwner relationships
4. Data Filtering: Only saves contacts with complete information
5. Relationship Mapping: Creates normalized entity relationships
6. Multi-format Export: JSON (detailed) + CSV (flat structure for CRM)

Output Files:
- property_contacts_{timestamp}.csv - Flat CSV for spreadsheets/CRM
- property_contacts_{timestamp}.json - Detailed filtered contact data
- companies_{timestamp}.json - True owner company records
- properties_{timestamp}.json - Property details and specifications
- relationships_{timestamp}.json - Entity relationship mappings
- extraction_metadata_{timestamp}.json - Statistics and configuration

Usage:
    workflow = PropertyContactExtractionWorkflow(api_client, config)
    results = await workflow.execute_extraction()
    await workflow.save_extraction_results("output/")
"""

import asyncio
import csv
import json
import logging
import re
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

class PropertyContactExtractionWorkflow:
    """
    Orchestrates property search and contact extraction focusing on true owners.
    
    This workflow is optimized for lead generation by finding property true owners
    with complete contact information. It handles the full extraction pipeline from
    property search through contact filtering and multi-format export.
    
    Architecture:
    - REST API: Uses /bff2/property/search/list-properties for efficient property search
    - GraphQL: Extracts detailed property and contact data in parallel
    - Filtering: Strict validation ensures only complete contact records are saved
    - Relationships: Creates normalized entity mappings for database integration
    - Export: Dual format output (JSON detailed + CSV flat) for different use cases
    
    Performance:
    - Concurrent processing with configurable rate limiting
    - Search-level result limiting for API efficiency
    - Automatic relationship mapping and data normalization
    
    Quality Controls:
    - True owner focus (highest quality ownership data)
    - Complete contact validation (company, name, phone, email required)
    - Error tracking and recovery throughout the pipeline
    """
    
    def __init__(self, api_client, config: Dict = None):
        """
        Initialize property contact extraction workflow
        
        Args:
            api_client: CoStarAPIClient instance with active session
            config: Workflow configuration options
        """
        self.api_client = api_client
        self.logger = logging.getLogger(__name__)
        
        # Initialize config with validation
        self.config = self._initialize_config(config)
        
        # Validate required configuration
        self._validate_config()
        
        # Data storage
        self.raw_data = {
            "property_search": None,
            "properties": [],
            "property_contacts": []
        }
        
        self.processed_data = {
            "filtered_contacts": {},
            "companies": {},
            "properties": {},
            "relationships": [],
            "extraction_stats": {}
        }
        
        # Processing statistics
        self.stats = {
            "start_time": None,
            "end_time": None,
            "properties_found": 0,
            "properties_processed": 0,
            "contacts_extracted": 0,
            "filtered_contacts_saved": 0,
            "api_calls_made": 0,
            "errors": []
        }
        
        # Thread-safe statistics updates
        self._stats_lock = threading.Lock()
    
    def _get_default_config(self) -> Dict:
        """Get default configuration for Southern California office property search"""
        return {
            "search_payload": {
                "0": {
                    "BoundingBox": {
                        "UpperLeft": {
                            "Latitude": 35.809236,
                            "Longitude": -118.944864
                        },
                        "LowerRight": {
                            "Latitude": 32.534157,
                            "Longitude": -114.1312111
                        }
                    },
                    "Geography": {
                        "Filter": {
                            "FilterType": 18,
                            "Ids": [31084, 11244, 41740, 40140]
                        }
                    },
                    "Property": {
                        "PropertyTypes": [5],  # Office properties
                        "Building": {
                            "ConstructionStatuses": [1],  # Existing
                            "Stories": {
                                "Maximum": "3"
                            }
                        },
                        "Land": {
                            "LandArea": {
                                "Minimum": {
                                    "Value": 4,
                                    "Code": "[acr_us]"
                                }
                            }
                        }
                    },
                    "ListingType": 0
                },
                "1": 100,   # Reasonable default to avoid timeout
                "2": 1,     # Page number
                "3": {
                    "RateBasis": "month",
                    "CurrencyCode": "USD",
                    "BuildingAreaUnit": "SF",
                    "secondaryAreaUnit": "SF",
                    "AreaUom": "AC",
                    "lengthUnit": "FT"
                },
                "4": False,
                "5": []
            },
            "processing": {
                "max_properties": None,
                "rate_limit_delay": 1.0,
                "max_concurrent_requests": 10
            },
            "filtering": {
                "require_true_owner": True,
                "require_company_name": True,
                "require_contact_name": True,
                "require_phone": True,
                "require_email": True
            },
            "output": {
                "save_raw_data": True,
                "save_processed_data": True
            }
        }
    
    def _initialize_config(self, user_config: Dict = None) -> Dict:
        """Initialize configuration by merging user config with defaults"""
        default_config = self._get_default_config()
        
        if not user_config:
            self.logger.info("No user config provided, using default configuration")
            return default_config
        
        # Deep merge user config with defaults
        merged_config = default_config.copy()
        
        for key, value in user_config.items():
            if key in merged_config and isinstance(merged_config[key], dict) and isinstance(value, dict):
                merged_config[key].update(value)
            else:
                merged_config[key] = value
        
        self.logger.info(f"Merged user config with defaults. Config keys: {list(merged_config.keys())}")
        return merged_config
    
    def _validate_config(self):
        """Validate that required configuration keys are present and properly structured"""
        required_keys = ['search_payload', 'processing', 'filtering', 'output']
        
        # Check for required top-level keys
        missing_keys = []
        for key in required_keys:
            if key not in self.config:
                missing_keys.append(key)
        
        if missing_keys:
            self.logger.error(f"Missing required config keys: {missing_keys}")
            raise ValueError(f"Missing required configuration keys: {missing_keys}")
        
        # Validate search payload structure
        search_payload = self.config["search_payload"]
        if not isinstance(search_payload, dict):
            raise ValueError("search_payload must be a dictionary")
        
        required_payload_keys = ["0", "1", "2", "3", "4", "5"]
        for key in required_payload_keys:
            if key not in search_payload:
                raise ValueError(f"Missing required search payload key: {key}")
        
        # Validate processing configuration
        processing = self.config["processing"]
        if not isinstance(processing, dict):
            raise ValueError("processing configuration must be a dictionary")
        
        # Validate numeric values
        rate_limit = processing.get("rate_limit_delay", 1.0)
        if not isinstance(rate_limit, (int, float)) or rate_limit < 0:
            raise ValueError("rate_limit_delay must be a non-negative number")
        
        max_concurrent = processing.get("max_concurrent_requests", 10)
        if not isinstance(max_concurrent, int) or max_concurrent < 1:
            raise ValueError("max_concurrent_requests must be a positive integer")
        
        # Validate filtering configuration
        filtering = self.config["filtering"]
        if not isinstance(filtering, dict):
            raise ValueError("filtering configuration must be a dictionary")
        
        # All filtering options should be boolean
        for key, value in filtering.items():
            if not isinstance(value, bool):
                raise ValueError(f"filtering.{key} must be a boolean value")
        
        self.logger.info("Configuration validation passed")
    
    async def execute_extraction(self) -> Dict[str, Any]:
        """
        Main extraction method - orchestrates property and contact collection
        
        Returns:
            Extraction results with data and statistics
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("=== Starting Property Contact Extraction ===")
            
            # Phase 1: Search properties
            await self._phase_1_search_properties()
            
            # User confirmation before proceeding
            if not self._confirm_extraction_proceed():
                self.logger.info("Extraction cancelled by user")
                return {"status": "cancelled", "message": "User cancelled extraction after search phase"}
            
            # Phase 2: Extract property details
            await self._phase_2_extract_properties()
            
            # Phase 3: Extract contacts
            await self._phase_3_extract_contacts()
            
            # Phase 4: Filter and process data
            await self._phase_4_filter_data()
            
            # Save raw data checkpoint
            if self.config["output"]["save_raw_data"]:
                await self._save_raw_data_checkpoint()
            
            self.stats["end_time"] = datetime.now()
            
            self.logger.info("=== Property Contact Extraction Completed Successfully ===")
            
            return {
                "raw_data": self.raw_data,
                "processed_data": self.processed_data,
                "statistics": self.stats,
                "configuration": self.config
            }
            
        except Exception as e:
            self.logger.error(f"Property contact extraction failed: {str(e)}")
            self.stats["errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "phase": "main_execution"
            })
            raise
    
    async def _phase_1_search_properties(self):
        """Phase 1: Search for properties using list-properties endpoint"""
        self.logger.info("Phase 1: Searching for properties...")
        
        search_payload = self.config["search_payload"]
        page_size = search_payload["1"]
        self.logger.info(f"Using search payload for Southern CA office properties (API limit: {page_size})")
        
        search_results = await self.api_client.search_properties_list(search_payload)
        
        if not search_results:
            raise Exception("Property search failed - no results returned")
        
        self.raw_data["property_search"] = search_results
        
        # Handle different response structures  
        pins = []
        if "searchResult" in search_results and "Pins" in search_results["searchResult"]:
            pins = search_results["searchResult"]["Pins"]
        elif "Pins" in search_results:
            pins = search_results["Pins"]
        elif "properties" in search_results:
            # Handle alternative response format
            props = search_results["properties"]
            pins = [{"i": prop.get("PropertyId") or prop.get("propertyId") or prop.get("id")} for prop in props if prop.get("PropertyId") or prop.get("propertyId") or prop.get("id")]
        
        self.stats["properties_found"] = len(pins)
        if pins:
            self.logger.info(f"Found {len(pins)} properties from search")
            # Note: The API appears to return all matching properties regardless of the limit parameter
            # The "1" parameter in the payload doesn't seem to limit results as expected
        else:
            self.logger.warning("No properties found in search results")
            self.logger.debug(f"Response structure: {list(search_results.keys()) if isinstance(search_results, dict) else type(search_results)}")
    
    def _confirm_extraction_proceed(self) -> bool:
        """Ask user to confirm proceeding with data extraction after search results"""
        max_props = self.config["processing"].get("max_properties")
        actual_props = min(max_props, self.stats['properties_found']) if max_props else self.stats['properties_found']
        
        print(f"\n{'='*60}")
        print("PROPERTY SEARCH RESULTS SUMMARY")
        print(f"{'='*60}")
        print(f"Found {self.stats['properties_found']} properties")
        print(f"Location: Southern California (Office, max 3 stories, 4+ acres)")
        print(f"{'='*60}")
        
        if max_props and max_props < self.stats['properties_found']:
            print(f"LIMITED: Will process {max_props} properties (of {self.stats['properties_found']} found)")
        
        print("\nThis will extract:")
        print(f"  * Property details for each property")
        print(f"  * Contact information focusing on True Owners")
        print(f"  * Filter contacts with complete info (company, name, phone, email)")
        print(f"\nEstimated API calls: ~{actual_props * 2} requests")
        
        while True:
            response = input(f"\nContinue with extraction? (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                print("Proceeding with extraction...")
                return True
            elif response in ['n', 'no']:
                print("Extraction cancelled.")
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")
    
    async def _extract_single_property(self, semaphore, property_id, index, total):
        """
        Extract single property details with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            property_id: CoStar property ID
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                self.logger.info(f"Processing property {index}/{total}: {property_id}")
                
                # GraphQL query for property details
                query = """
                query Property_Detail_Header($propertyId: Int!) {
                  propertyDetail {
                    propertyDetailHeader(propertyId: $propertyId) {
                      id
                      propertyType
                      propertyId
                      addressHeader
                      addressLine1
                      addressLine2
                      addressLine3
                      starRating
                      breeamRating
                      addressLine1Hospitality
                      buildingName
                      leedRating
                      leedType
                      energyStarRating
                      constructionStatus {
                        constructionStatusId
                        constructionStatus1
                        constructionStatus2
                        __typename
                      }
                      buildingSize
                      buildingSizeLabel
                      landSize
                      landSizeLabel
                      lotSize
                      lotSizeLabel
                      yearBuilt
                      yearBuiltLabel
                      tenancy
                      availableSize
                      availableSizeLabel
                      availableLandSize
                      availableLandSizeLabel
                      contigSize
                      contigSizeLabel
                      primaryRentData
                      secondaryRentData
                      primaryRentService
                      secondaryRentService
                      rentLabel {
                        primaryRentLabel
                        secondaryRentLabel
                        __typename
                      }
                      priceArea
                      priceAreaLabel
                      zoning
                      hotelClass
                      hotelClassLabel
                      hotelOperationType
                      hotelOperationTypeLabel
                      hotelLogo
                      isForLease
                      isForSale
                      saleStatus
                      website
                      priceLand
                      priceLandLabel
                      units
                      unitsLabel
                      rentUnit
                      rentBldg
                      rentBldgLabel
                      salePrice
                      averageRoomSize
                      averageRoomSizeLabel
                      locationDesc
                      preLeasing
                      numOfBeds
                      avgRentPerBed
                      __typename
                    }
                    undisclosedAvailability(propertyId: $propertyId) {
                      postCode
                      __typename
                    }
                    __typename
                  }
                }
                """
                
                variables = {"propertyId": property_id}
                
                property_data = await self.api_client.execute_graphql(query, variables)
                if property_data and "propertyDetail" in property_data:
                    property_info = {
                        "property_id": property_id,
                        "extraction_timestamp": datetime.now().isoformat(),
                        "data": property_data["propertyDetail"]
                    }
                    self.raw_data["properties"].append(property_info)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                with self._stats_lock:
                    self.stats["api_calls_made"] += 1
                    self.stats["properties_processed"] += 1
                
            except Exception as e:
                self.logger.error(f"Failed to extract property {property_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "property_id": property_id,
                    "phase": "phase_2_properties"
                })

    async def _phase_2_extract_properties(self):
        """Phase 2: Extract property details for all found properties"""
        self.logger.info("Phase 2: Extracting property details...")
        
        # Get property IDs from search results
        search_result = self.raw_data["property_search"]["searchResult"]
        property_ids = []
        
        if "Pins" in search_result:
            for pin in search_result["Pins"]:
                if "i" in pin:  # 'i' contains the property ID
                    property_ids.append(pin["i"])
        
        # Apply max_properties limiting since API doesn't respect the limit parameter
        max_properties = self.config["processing"].get("max_properties")
        if max_properties:
            property_ids = property_ids[:max_properties]
            self.logger.info(f"Limited to {max_properties} properties for processing")
        
        # Extract property details concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_property(semaphore, property_id, i, len(property_ids))
            for i, property_id in enumerate(property_ids, 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    async def _extract_single_contact(self, semaphore, property_id, index, total):
        """
        Extract single property contacts with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            property_id: CoStar property ID
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                self.logger.info(f"Processing contacts {index}/{total}: {property_id}")
                
                # GraphQL query for contacts focusing on trueOwner
                query = """
                query ContactsDetail($propertyId: Int!, $fundKey: String) {
                  propertyDetail {
                    propertyContactDetails_info(propertyId: $propertyId) {
                      coStarResearchContact {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      primaryLeasingCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      leasingCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      subletCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      salesCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      recordedOwner {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      trueOwner {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      hotelOperator {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      assetManager {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      propertyManager {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      parentCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      developer {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      architect {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      coWorkingCompany {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      freeHolder {
                        companyId
                        companyKey
                        name
                        address
                        suite
                        website {
                          uri
                          hostName
                          __typename
                        }
                        phoneNumbers
                        logoImage
                        availableInProfessionalDirectory
                        dateAssumedRole
                        bio
                        __typename
                        contacts {
                          personId
                          personKey
                          title
                          name
                          email
                          phoneNumbers
                          thumbnail
                          availableInProfessionalDirectory
                          withCompanyId
                          withCompanyName
                          withCompanyAddress
                          managerEmailAddress
                          __typename
                        }
                      }
                      deliveryAddress
                      emailSubject
                      __typename
                    }
                    propertyDetailHeader(propertyId: $propertyId) {
                      id
                      addressHeader
                      __typename
                    }
                    propertyFund(fundKey: $fundKey, propertyId: $propertyId) {
                      fundKey
                      fundAcquisitionDate
                      fundDetail {
                        fundName
                        desc
                        __typename
                      }
                      fundManagerLocations {
                        website
                        logo
                        __typename
                      }
                      __typename
                    }
                    __typename
                  }
                }
                """
                
                variables = {"propertyId": property_id, "fundKey": None}
                
                contact_data = await self.api_client.execute_graphql(query, variables)
                if contact_data and "propertyDetail" in contact_data:
                    contact_info = {
                        "property_id": property_id,
                        "extraction_timestamp": datetime.now().isoformat(),
                        "data": contact_data["propertyDetail"]
                    }
                    self.raw_data["property_contacts"].append(contact_info)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                with self._stats_lock:
                    self.stats["api_calls_made"] += 1
                    self.stats["contacts_extracted"] += 1
                
            except Exception as e:
                self.logger.error(f"Failed to extract contacts for property {property_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "property_id": property_id,
                    "phase": "phase_3_contacts"
                })

    async def _phase_3_extract_contacts(self):
        """Phase 3: Extract contact information for each property"""
        self.logger.info("Phase 3: Extracting contact information...")
        
        # Get property IDs from already processed properties
        property_ids = [prop["property_id"] for prop in self.raw_data["properties"]]
        
        # Extract contact information concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_contact(semaphore, property_id, i, len(property_ids))
            for i, property_id in enumerate(property_ids, 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    def _has_complete_contact_info(self, contact: Dict) -> bool:
        """
        Check if a contact has all required information
        
        Args:
            contact: Contact data dictionary
            
        Returns:
            True if contact has complete info, False otherwise
        """
        if not isinstance(contact, dict):
            self.logger.warning(f"Invalid contact data type: {type(contact)}")
            return False
            
        # Check for name
        name = contact.get("name")
        if not name or not isinstance(name, str) or not name.strip():
            return False
        
        # Check for email
        email = contact.get("email")
        if not email or not isinstance(email, str) or not email.strip():
            return False
        
        # Basic email format validation
        if "@" not in email or "." not in email:
            self.logger.debug(f"Invalid email format: {email}")
            return False
        
        # Check for phone numbers (should be a non-empty list)
        phone_numbers = contact.get("phoneNumbers", [])
        if not phone_numbers or not isinstance(phone_numbers, list) or len(phone_numbers) == 0:
            return False
        
        # Validate phone numbers are strings and not empty
        valid_phones = [p for p in phone_numbers if isinstance(p, str) and p.strip()]
        if not valid_phones:
            return False
        
        return True
    
    def _has_complete_company_info(self, company: Dict) -> bool:
        """
        Check if a company has all required information
        
        Args:
            company: Company data dictionary
            
        Returns:
            True if company has complete info, False otherwise
        """
        if not isinstance(company, dict):
            self.logger.warning(f"Invalid company data type: {type(company)}")
            return False
            
        # Check for company name
        company_name = company.get("name")
        if not company_name or not isinstance(company_name, str) or not company_name.strip():
            return False
        
        # Check if company has any contacts with complete info
        contacts = company.get("contacts", [])
        if not isinstance(contacts, list):
            self.logger.warning(f"Invalid contacts data type for company {company_name}: {type(contacts)}")
            return False
            
        # Must have at least one valid contact
        for contact in contacts:
            if self._has_complete_contact_info(contact):
                return True
        
        return False
    
    async def _phase_4_filter_data(self):
        """Phase 4: Filter contacts for complete information"""
        self.logger.info("Phase 4: Filtering data for complete contact information...")
        
        filtered_contacts = {}
        properties_with_contacts = {}
        
        for contact_data in self.raw_data["property_contacts"]:
            property_id = contact_data["property_id"]
            contact_details = contact_data["data"].get("propertyContactDetails_info", {})
            
            # Focus on trueOwner first (highest priority)
            if self.config["filtering"]["require_true_owner"]:
                true_owners = contact_details.get("trueOwner", [])
                if isinstance(true_owners, list):
                    for true_owner in true_owners:
                        if self._has_complete_company_info(true_owner):
                            # Extract complete contacts from this true owner
                            for contact in true_owner.get("contacts", []):
                                if self._has_complete_contact_info(contact):
                                    contact_id = f"trueowner_{property_id}_{contact.get('personId', 'unknown')}"
                                    filtered_contacts[contact_id] = {
                                        "property_id": property_id,
                                        "contact_type": "true_owner",
                                        "company": {
                                            "company_id": true_owner.get("companyId"),
                                            "company_key": true_owner.get("companyKey"),
                                            "name": true_owner.get("name"),
                                            "address": true_owner.get("address"),
                                            "phone_numbers": true_owner.get("phoneNumbers", []),
                                            "website": true_owner.get("website", {}).get("uri") if true_owner.get("website") else None
                                        },
                                        "contact": contact,
                                        "extraction_timestamp": contact_data["extraction_timestamp"]
                                    }
                                    
                                    # Track property with valid contacts
                                    if property_id not in properties_with_contacts:
                                        properties_with_contacts[property_id] = []
                                    properties_with_contacts[property_id].append(contact_id)
        
        # Store filtered results
        self.processed_data["filtered_contacts"] = filtered_contacts
        self.processed_data["properties_with_contacts"] = properties_with_contacts
        
        # Process properties data
        properties_dict = {}
        for property_data in self.raw_data["properties"]:
            property_id = property_data["property_id"]
            properties_dict[property_id] = property_data
        
        self.processed_data["properties"] = properties_dict
        
        # Create companies and relationships
        self._create_companies_and_relationships(filtered_contacts)
        
        # Update statistics
        self.stats["filtered_contacts_saved"] = len(filtered_contacts)
        self.logger.info(f"Filtered to {len(filtered_contacts)} contacts with complete information")
        self.logger.info(f"Found contacts for {len(properties_with_contacts)} properties")
        self.logger.info(f"Created {len(self.processed_data['companies'])} companies and {len(self.processed_data['relationships'])} relationships")
    
    def _create_companies_and_relationships(self, filtered_contacts: Dict):
        """
        Create companies and relationships from filtered contacts
        
        Args:
            filtered_contacts: Dictionary of filtered contact data
        """
        companies = {}
        relationships = []
        
        for contact_id, contact_data in filtered_contacts.items():
            property_id = contact_data["property_id"]
            company_info = contact_data["company"]
            contact_info = contact_data["contact"]
            
            company_id = company_info.get("company_id")
            person_id = contact_info.get("personId")
            
            if company_id:
                # Create/update company record
                companies[company_id] = {
                    "company_id": company_id,
                    "company_key": company_info.get("company_key"),
                    "name": company_info.get("name"),
                    "address": company_info.get("address"),
                    "phone_numbers": company_info.get("phone_numbers", []),
                    "website": company_info.get("website"),
                    "company_type": "true_owner",
                    "source": "property_contact_extraction",
                    "extraction_timestamp": contact_data["extraction_timestamp"]
                }
                
                # Create relationships
                
                # 1. Company → Property relationship
                relationships.append({
                    "relationship_type": "company_property",
                    "company_id": company_id,
                    "property_id": property_id,
                    "role": "true_owner",
                    "created_timestamp": datetime.now().isoformat()
                })
                
                # 2. Contact → Company relationship
                if person_id:
                    relationships.append({
                        "relationship_type": "contact_company",
                        "contact_id": person_id,
                        "company_id": company_id,
                        "role": "company_contact",
                        "created_timestamp": datetime.now().isoformat()
                    })
                    
                    # 3. Contact → Property relationship (through company)
                    relationships.append({
                        "relationship_type": "contact_property",
                        "contact_id": person_id,
                        "property_id": property_id,
                        "role": "true_owner_contact",
                        "via_company_id": company_id,
                        "created_timestamp": datetime.now().isoformat()
                    })
        
        # Store results
        self.processed_data["companies"] = companies
        self.processed_data["relationships"] = relationships
        
        self.logger.info(f"Created {len(companies)} unique companies")
        self.logger.info(f"Created {len(relationships)} relationships")
    
    async def _save_raw_data_checkpoint(self):
        """Save raw extracted data immediately after collection"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        checkpoint_dir = Path("output") / f"property_contact_checkpoint_{timestamp}"
        checkpoint_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger.info(f"Saving raw data checkpoint to {checkpoint_dir}")
        
        # Save all raw data components
        raw_data_files = {
            "property_search.json": self.raw_data.get("property_search"),
            "properties.json": self.raw_data.get("properties", []),
            "property_contacts.json": self.raw_data.get("property_contacts", [])
        }
        
        for filename, data in raw_data_files.items():
            if data:  # Only save if data exists
                file_path = checkpoint_dir / filename
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False, default=str)
                self.logger.info(f"Saved raw {filename} with {len(data) if isinstance(data, (list, dict)) else 1} records")
        
        # Save extraction statistics
        checkpoint_stats = {
            "checkpoint_timestamp": timestamp,
            "properties_found": self.stats["properties_found"],
            "properties_processed": self.stats["properties_processed"],
            "contacts_extracted": self.stats["contacts_extracted"],
            "filtered_contacts_saved": self.stats["filtered_contacts_saved"],
            "api_calls_made": self.stats["api_calls_made"],
            "errors_so_far": len(self.stats["errors"])
        }
        
        stats_file = checkpoint_dir / "extraction_stats.json"
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(checkpoint_stats, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Raw data checkpoint saved successfully")
    
    async def _export_to_csv(self, output_path: Path, timestamp: str) -> Optional[str]:
        """
        Export extraction results to CSV format with one row per contact
        
        Args:
            output_path: Output directory path
            timestamp: Timestamp string for filename
            
        Returns:
            Path to created CSV file or None if failed
        """
        try:
            csv_filename = f"property_contacts_{timestamp}.csv"
            csv_file_path = output_path / csv_filename
            
            # CSV headers matching the requested structure
            headers = [
                "property_address",
                "property_type", 
                "building_size_sqft",
                "lot_size_acres",
                "company_name",
                "contact_name",
                "phone_number",
                "email"
            ]
            
            # Create CSV rows from filtered contacts
            rows = [
                self._create_csv_row(contact_data)
                for contact_data in self.processed_data["filtered_contacts"].values()
            ]
            
            # Write CSV file
            with open(csv_file_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            
            self.logger.info(f"CSV export completed with {len(rows)} rows")
            return str(csv_file_path)
            
        except Exception as e:
            self.logger.error(f"Failed to export CSV: {str(e)}")
            return None
    
    def _create_csv_row(self, contact_data: Dict) -> Dict[str, str]:
        """
        Create a single CSV row from contact data
        
        Args:
            contact_data: Filtered contact data dictionary
            
        Returns:
            Dictionary with CSV column names and values
        """
        property_id = contact_data["property_id"]
        company_info = contact_data["company"]
        contact_info = contact_data["contact"]
        
        # Get property details
        property_details = self.processed_data["properties"].get(property_id, {})
        property_header = property_details.get("data", {}).get("propertyDetailHeader", {})
        
        # Extract and format property information
        property_address = self._format_property_address(property_header)
        property_type = self._get_property_type_name(property_header.get("propertyType"))
        building_size_clean = self._extract_number_from_string(property_header.get("buildingSize", ""))
        lot_size_acres = self._extract_lot_size_acres(
            property_header.get("landSize", ""),
            property_header.get("landSizeLabel", "")
        )
        
        # Extract contact information
        phone_numbers = contact_info.get("phoneNumbers", [])
        phone_number = "; ".join(phone_numbers) if phone_numbers else ""
        
        return {
            "property_address": property_address,
            "property_type": property_type,
            "building_size_sqft": building_size_clean,
            "lot_size_acres": lot_size_acres,
            "company_name": company_info.get("name", ""),
            "contact_name": contact_info.get("name", ""),
            "phone_number": phone_number,
            "email": contact_info.get("email", "")
        }
    
    def _format_property_address(self, property_header: Dict) -> str:
        """Format property address from header data"""
        property_address = property_header.get("addressHeader", "")
        if property_header.get("addressLine3"):
            property_address += f", {property_header.get('addressLine3')}"
        return property_address
    
    def _get_property_type_name(self, property_type_id: int) -> str:
        """Convert property type ID to readable name"""
        property_types = {
            1: "Office",
            2: "Retail", 
            3: "Medical",
            4: "Industrial",
            5: "Office", 
            6: "Flex",
            7: "Industrial"
        }
        return property_types.get(property_type_id, f"Type_{property_type_id}")
    
    def _extract_number_from_string(self, value_str: str) -> str:
        """
        Extract numeric value from a string like '18,000' -> '18000'
        
        Args:
            value_str: String containing numeric value
            
        Returns:
            Clean numeric string or empty string if invalid
        """
        if not value_str:
            return ""
        
        try:
            # Convert to string and remove commas, extract digits
            numbers = re.findall(r'[\d,]+', str(value_str))
            if numbers:
                # Remove commas and return the number
                clean_number = numbers[0].replace(',', '')
                # Validate it's actually numeric
                int(clean_number)  # This will raise ValueError if not numeric
                return clean_number
        except (ValueError, TypeError) as e:
            self.logger.debug(f"Failed to extract number from '{value_str}': {e}")
        
        return ""
    
    def _extract_lot_size_acres(self, lot_size_raw: str, lot_size_label: str) -> str:
        """Extract lot size in acres"""
        if not lot_size_raw:
            return ""
        
        # Extract number
        number = self._extract_number_from_string(lot_size_raw)
        
        # If the label indicates it's already in acres, return as-is
        if "AC" in str(lot_size_label).upper() or "ACRE" in str(lot_size_label).upper():
            return number
        
        # For other units, we'd need conversion logic, but for now return the raw number
        # with a note about the original unit
        if number and lot_size_label:
            return f"{number} ({lot_size_label})"
        
        return number
    
    async def save_extraction_results(self, output_dir: str):
        """Save extraction results to JSON files"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save processed data files
        files_to_save = {
            f"property_contacts_{timestamp}.json": self.processed_data["filtered_contacts"],
            f"companies_{timestamp}.json": self.processed_data["companies"],
            f"properties_{timestamp}.json": self.processed_data["properties"],
            f"relationships_{timestamp}.json": self.processed_data["relationships"]
        }
        
        for filename, data in files_to_save.items():
            file_path = output_path / filename
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False, default=str)
            self.logger.info(f"Saved {filename} with {len(data)} records")
        
        # Save raw data if configured
        if self.config["output"]["save_raw_data"]:
            raw_dir = output_path / "raw_data"
            raw_dir.mkdir(exist_ok=True)
            
            for data_type, data in self.raw_data.items():
                if data:
                    file_path = raw_dir / f"{data_type}_{timestamp}.json"
                    with open(file_path, 'w', encoding='utf-8') as f:
                        json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        
        # Save extraction metadata
        metadata = {
            "extraction_timestamp": timestamp,
            "configuration": self.config,
            "statistics": self.stats,
            "files_created": list(files_to_save.keys()),
            "total_filtered_contacts": len(self.processed_data["filtered_contacts"]),
            "total_properties": len(self.processed_data["properties"])
        }
        
        metadata_path = output_path / f"extraction_metadata_{timestamp}.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False, default=str)
        
        # Create CSV export with flat structure
        csv_path = await self._export_to_csv(output_path, timestamp)
        if csv_path:
            self.logger.info(f"CSV export saved to {csv_path}")
        
        self.logger.info(f"Property contact extraction saved to {output_path}")
        return str(output_path)
    
    @staticmethod
    def create_custom_search_payload(
        bounding_box: Dict[str, Dict[str, float]] = None,
        geography_ids: List[int] = None,
        property_types: List[int] = None,
        max_stories: str = None,
        min_land_acres: int = None,
        result_limit: int = 100
    ) -> Dict:
        """
        Create custom search payload for different criteria
        
        Args:
            bounding_box: Custom geographic bounding box
            geography_ids: List of CoStar geography IDs
            property_types: List of property type IDs (5=Office, 4=Industrial, etc)
            max_stories: Maximum number of stories as string
            min_land_acres: Minimum land area in acres
            result_limit: Maximum number of results to return
            
        Returns:
            Complete search payload dictionary
        """
        # Default to Southern California if no custom values provided
        default_bbox = {
            "UpperLeft": {"Latitude": 35.809236, "Longitude": -118.944864},
            "LowerRight": {"Latitude": 32.534157, "Longitude": -114.1312111}
        }
        
        return {
            "0": {
                "BoundingBox": bounding_box or default_bbox,
                "Geography": {
                    "Filter": {
                        "FilterType": 18,
                        "Ids": geography_ids or [31084, 11244, 41740, 40140]
                    }
                },
                "Property": {
                    "PropertyTypes": property_types or [5],  # Office
                    "Building": {
                        "ConstructionStatuses": [1],  # Existing
                        "Stories": {
                            "Maximum": max_stories or "3"
                        }
                    },
                    "Land": {
                        "LandArea": {
                            "Minimum": {
                                "Value": min_land_acres or 4,
                                "Code": "[acr_us]"
                            }
                        }
                    }
                },
                "ListingType": 0
            },
            "1": result_limit,
            "2": 1,
            "3": {
                "RateBasis": "month",
                "CurrencyCode": "USD", 
                "BuildingAreaUnit": "SF",
                "secondaryAreaUnit": "SF",
                "AreaUom": "AC",
                "lengthUnit": "FT"
            },
            "4": False,
            "5": []
        }