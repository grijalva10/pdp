#!/usr/bin/env python3
"""
CoStar Data Extraction Workflow

Extracts data from CoStar using REST endpoints:
- Lease Deals (transaction details and tenant information)
- Properties (building details)
- Contacts (landlord and broker information)
- Companies (landlords and tenants)

Data Flow:
1. Search lease deals in target geography
2. Extract lease deal details via REST endpoints
3. Extract tenant and contact data for each lease deal
4. Extract property details for each property
5. Normalize and create basic relationships
6. Export database-ready JSON files

Output Files:
- companies.json (landlords and tenants)
- contacts.json (decision makers with relationships)
- properties.json (property details)
- lease_deals.json (transaction details)
- relationships.json (entity mappings)
"""

import asyncio
import logging
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional
import hashlib
import threading

class ComprehensiveExtractionWorkflow:
    """
    Orchestrates CoStar data extraction using REST endpoints only
    
    Architecture:
    - REST-only API calls for clean data extraction
    - Basic normalization and relationship mapping
    - Database-ready output format
    """
    
    def __init__(self, api_client, config: Dict = None):
        """
        Initialize comprehensive extraction workflow
        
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
            "lease_deals_search": None,
            "lease_deals": [],
            "lease_deal_tenants": [],
            "lease_deal_contacts": [],
            "properties": []
        }
        
        self.processed_data = {
            "companies": {},
            "contacts": {},
            "properties": {},
            "lease_deals": {},
            "relationships": []
        }
        
        # Processing statistics
        self.stats = {
            "start_time": None,
            "end_time": None,
            "lease_deals_found": 0,
            "properties_processed": 0,
            "companies_extracted": 0,
            "contacts_extracted": 0,
            "api_calls_made": 0,
            "errors": []
        }
        
        # Thread-safe statistics updates
        self._stats_lock = threading.Lock()
    
    def _get_default_config(self) -> Dict:
        """Get default configuration with dynamic lease expiration (from today onwards)"""
        # Calculate lease expiration dates - minimum today, maximum 2 years from today
        today = datetime.now()
        min_expiration = today  # Today's date
        max_expiration = today + timedelta(days=730)  # 2 years from today
        
        return {
            "search_criteria": {
                "Lease": {
                    "LeaseDeal": {
                        "ExcludeSuppressedLeaseComp": True,
                        "LeaseExpirationDate": {
                            "Minimum": min_expiration.strftime("%Y/%m/%d"),
                            "Maximum": max_expiration.strftime("%Y/%m/%d")
                        }
                        # SpaceUses and BoundingBox should be set by user via helper methods
                    }
                }
            },
            "processing": {
                "max_properties": None,
                "rate_limit_delay": 1.0,
                "max_concurrent_requests": 10
            },
            "output": {
                "save_raw_data": True,
                "save_processed_data": True,
                "create_relationships": True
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
        """Validate that required configuration keys are present"""
        required_keys = ['search_criteria']
        
        missing_keys = []
        for key in required_keys:
            if key not in self.config:
                missing_keys.append(key)
        
        if missing_keys:
            self.logger.error(f"Missing required config keys: {missing_keys}")
            raise ValueError(f"Missing required configuration keys: {missing_keys}")
        
        self.logger.info("Configuration validation passed")
    
    async def execute_extraction(self) -> Dict[str, Any]:
        """
        Main extraction method - orchestrates data collection process
        
        Returns:
            Extraction results with data and statistics
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("=== Starting CoStar Data Extraction ===")
            
            # Phase 1: Search lease deals to get PropertyIds and LeaseDealIds
            await self._phase_1_search_lease_deals()
            
            # User confirmation before proceeding with data extraction
            if not self._confirm_extraction_proceed():
                self.logger.info("Extraction cancelled by user")
                return {"status": "cancelled", "message": "User cancelled extraction after search phase"}
            
            # Phase 2: Extract lease deal details
            await self._phase_2_extract_lease_deals()
            
            # Phase 3: Extract tenant data
            await self._phase_3_extract_tenants()
            
            # Phase 4: Extract contact data
            await self._phase_4_extract_contacts()
            
            # Phase 5: Extract property details
            await self._phase_5_extract_properties()
            
            # Save raw data checkpoint
            if self.config["output"]["save_raw_data"]:
                await self._save_raw_data_checkpoint()
            
            # Phase 6: Process and normalize data
            await self._phase_6_process_data()
            
            self.stats["end_time"] = datetime.now()
            
            self.logger.info("=== Data Extraction Completed Successfully ===")
            
            return {
                "raw_data": self.raw_data,
                "processed_data": self.processed_data,
                "statistics": self.stats,
                "configuration": self.config
            }
            
        except Exception as e:
            self.logger.error(f"Data extraction failed: {str(e)}")
            self.stats["errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "phase": "main_execution"
            })
            raise
    
    async def _phase_1_search_lease_deals(self):
        """Phase 1: Search for lease deals in target geography"""
        self.logger.info("Phase 1: Searching for lease deals...")
        
        # Validate search criteria before using
        if "search_criteria" not in self.config:
            self.logger.error(f"search_criteria not found in config. Available keys: {list(self.config.keys())}")
            raise KeyError("search_criteria key missing from workflow configuration")
        
        search_criteria = self.config["search_criteria"]
        self.logger.info(f"Using search criteria with keys: {list(search_criteria.keys())}")
        
        search_results = await self.api_client.search_lease_deals(search_criteria)
        
        if not search_results or "Items" not in search_results:
            raise Exception("Lease deal search failed - no results returned")
        
        self.raw_data["lease_deals_search"] = search_results
        items = search_results["Items"]
        
        self.stats["lease_deals_found"] = sum(len(item.get("LeaseDealIds", [])) for item in items)
        self.stats["properties_found"] = len(items)
        
        self.logger.info(f"Found {self.stats['lease_deals_found']} lease deals across {self.stats['properties_found']} properties")
    
    def _confirm_extraction_proceed(self) -> bool:
        """Ask user to confirm proceeding with data extraction after search results"""
        max_props = self.config["processing"].get("max_properties")
        actual_props = min(max_props, self.stats['properties_found']) if max_props else self.stats['properties_found']
        
        print(f"\n{'='*60}")
        print("SEARCH RESULTS SUMMARY")
        print(f"{'='*60}")
        print(f"📊 Found {self.stats['lease_deals_found']} lease deals")
        print(f"🏢 Across {self.stats['properties_found']} properties")
        print(f"{'='*60}")
        
        if max_props and max_props < self.stats['properties_found']:
            print(f"⚠️  LIMITED: Processing {max_props} properties (of {self.stats['properties_found']} found)")
        
        print("\nThis will extract:")
        print(f"  • Lease deal details and tenant information")
        print(f"  • Contact information for each lease deal")
        print(f"  • Property details for each property")
        print(f"\n⏱️  Estimated API calls: ~{actual_props * 4} requests")
        
        while True:
            response = input(f"\n💾 Continue with extraction? (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                print("✅ Proceeding with extraction...")
                return True
            elif response in ['n', 'no']:
                print("❌ Extraction cancelled.")
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")
    
    async def _extract_single_lease_deal(self, semaphore, lease_deal_id, property_id, index, total):
        """
        Extract single lease deal with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            lease_deal_id: CoStar lease deal ID
            property_id: Associated property ID
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                self.logger.info(f"Processing lease deal {index}/{total}: {lease_deal_id}")
                
                lease_deal_data = await self.api_client.get_lease_deal_info(lease_deal_id)
                if lease_deal_data:
                    lease_deal_data["lease_deal_id"] = lease_deal_id
                    lease_deal_data["property_id"] = property_id
                    lease_deal_data["extraction_timestamp"] = datetime.now().isoformat()
                    self.raw_data["lease_deals"].append(lease_deal_data)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                with self._stats_lock:
                    self.stats["api_calls_made"] += 1
                
            except Exception as e:
                self.logger.error(f"Failed to extract lease deal {lease_deal_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "lease_deal_id": lease_deal_id,
                    "phase": "phase_2_lease_deals"
                })

    async def _phase_2_extract_lease_deals(self):
        """Phase 2: Extract lease deal details"""
        self.logger.info("Phase 2: Extracting lease deal details...")
        
        items = self.raw_data["lease_deals_search"]["Items"]
        max_properties = self.config["processing"].get("max_properties")
        
        if max_properties:
            items = items[:max_properties]
            self.logger.info(f"Limited to {max_properties} properties")
        
        # Collect all lease deal IDs
        all_lease_deal_ids = []
        for item in items:
            lease_deal_ids = item.get("LeaseDealIds", [])
            for lease_deal_id in lease_deal_ids:
                all_lease_deal_ids.append((lease_deal_id, item["PropertyId"]))
        
        # Extract lease deal details concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_lease_deal(semaphore, lease_deal_id, property_id, i, len(all_lease_deal_ids))
            for i, (lease_deal_id, property_id) in enumerate(all_lease_deal_ids, 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    async def _extract_single_tenant(self, semaphore, lease_deal, index, total):
        """
        Extract single tenant information with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            lease_deal: Lease deal data dictionary
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                lease_deal_id = lease_deal.get("lease_deal_id")
                self.logger.info(f"Processing tenant data {index}/{total}: {lease_deal_id}")
                
                tenant_info = await self.api_client.get_lease_deal_tenant(lease_deal_id)
                if tenant_info:
                    tenant_info["lease_deal_id"] = lease_deal_id
                    tenant_info["property_id"] = lease_deal.get("property_id")
                    tenant_info["extraction_timestamp"] = datetime.now().isoformat()
                    self.raw_data["lease_deal_tenants"].append(tenant_info)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                with self._stats_lock:
                    self.stats["api_calls_made"] += 1
                
            except Exception as e:
                lease_deal_id = lease_deal.get("lease_deal_id")
                self.logger.error(f"Failed to extract tenant data for lease deal {lease_deal_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "lease_deal_id": lease_deal_id,
                    "phase": "phase_3_tenants"
                })

    async def _phase_3_extract_tenants(self):
        """Phase 3: Extract tenant information for each lease deal"""
        self.logger.info("Phase 3: Extracting tenant information...")
        
        # Extract tenant information concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_tenant(semaphore, lease_deal, i, len(self.raw_data["lease_deals"]))
            for i, lease_deal in enumerate(self.raw_data["lease_deals"], 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    async def _extract_single_contact(self, semaphore, lease_deal, index, total):
        """
        Extract single contact information with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            lease_deal: Lease deal data dictionary
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                lease_deal_id = lease_deal.get("lease_deal_id")
                self.logger.info(f"Processing contact data {index}/{total}: {lease_deal_id}")
                
                contact_info = await self.api_client.get_lease_deal_contacts(lease_deal_id)
                if contact_info:
                    contact_info["lease_deal_id"] = lease_deal_id
                    contact_info["property_id"] = lease_deal.get("property_id")
                    contact_info["extraction_timestamp"] = datetime.now().isoformat()
                    self.raw_data["lease_deal_contacts"].append(contact_info)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                with self._stats_lock:
                    self.stats["api_calls_made"] += 1
                
            except Exception as e:
                lease_deal_id = lease_deal.get("lease_deal_id")
                self.logger.error(f"Failed to extract contact data for lease deal {lease_deal_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "lease_deal_id": lease_deal_id,
                    "phase": "phase_4_contacts"
                })

    async def _phase_4_extract_contacts(self):
        """Phase 4: Extract contact information for each lease deal"""
        self.logger.info("Phase 4: Extracting contact information...")
        
        # Extract contact information concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_contact(semaphore, lease_deal, i, len(self.raw_data["lease_deals"]))
            for i, lease_deal in enumerate(self.raw_data["lease_deals"], 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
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
                
                property_data = await self.api_client.get_property_details(property_id)
                if property_data:
                    property_data["property_id"] = property_id
                    property_data["extraction_timestamp"] = datetime.now().isoformat()
                    self.raw_data["properties"].append(property_data)
                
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
                    "phase": "phase_5_properties"
                })

    async def _phase_5_extract_properties(self):
        """Phase 5: Extract property details"""
        self.logger.info("Phase 5: Extracting property details...")
        
        # Get unique property IDs from lease deals
        property_ids = set()
        for lease_deal in self.raw_data["lease_deals"]:
            property_id = lease_deal.get("property_id")
            if property_id:
                property_ids.add(property_id)
        
        # Extract property details concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_property(semaphore, property_id, i, len(property_ids))
            for i, property_id in enumerate(property_ids, 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    async def _phase_6_process_data(self):
        """Phase 6: Normalize data and create basic relationships"""
        self.logger.info("Phase 6: Processing and normalizing data...")
        
        # Process companies
        self._process_companies()
        
        # Process contacts
        self._process_contacts()
        
        # Process properties
        self._process_properties()
        
        # Process lease deals
        self._process_lease_deals()
        
        # Create relationships
        if self.config["output"]["create_relationships"]:
            self._create_relationships()
        
        self.logger.info(f"Processed {len(self.processed_data['companies'])} companies, {len(self.processed_data['contacts'])} contacts")
    
    def _process_companies(self):
        """Extract companies from lease deal contacts and tenants"""
        companies = {}
        
        # Extract companies from lease deal contacts
        for contact_data in self.raw_data["lease_deal_contacts"]:
            # Process landlords
            for landlord in contact_data.get("Landlord", []):
                company_id = landlord.get("CompanyId")
                if company_id:
                    # Preserve all key/values from the landlord data
                    company_info = landlord.copy()
                    company_info.update({
                        "company_id": company_id,
                        "company_type": "landlord",
                        "source": "lease_deal_contact",
                        "extraction_timestamp": datetime.now().isoformat()
                    })
                    companies[company_id] = company_info
        
        # Extract companies from tenant information
        for tenant_data in self.raw_data["lease_deal_tenants"]:
            if tenant_data.get("Name"):
                # Generate company ID from tenant name
                company_name = tenant_data.get("Name", "")
                company_id = f"tenant_{hashlib.md5(company_name.encode()).hexdigest()[:8]}"
                
                # Preserve all key/values from tenant data
                company_info = tenant_data.copy()
                company_info.update({
                    "company_id": company_id,
                    "company_type": "tenant",
                    "source": "lease_deal_tenant",
                    "extraction_timestamp": datetime.now().isoformat()
                })
                companies[company_id] = company_info
        
        self.processed_data["companies"] = companies
        self.stats["companies_extracted"] = len(companies)
    
    def _process_contacts(self):
        """Extract contacts from lease deal data"""
        contacts = {}
        
        # Extract contacts from lease deal contact data
        for contact_data in self.raw_data["lease_deal_contacts"]:
            for landlord in contact_data.get("Landlord", []):
                for contact in landlord.get("Contacts", []):
                    person_id = contact.get("PersonId")
                    if person_id:
                        # Preserve all key/values from contact data
                        contact_info = contact.copy()
                        contact_info.update({
                            "person_id": person_id,
                            "company_id": landlord.get("CompanyId"),
                            "role": "landlord_contact",
                            "source": "lease_deal_contact",
                            "extraction_timestamp": datetime.now().isoformat()
                        })
                        contacts[person_id] = contact_info
        
        # Extract tenant contacts
        for tenant_data in self.raw_data["lease_deal_tenants"]:
            if tenant_data.get("ContactName"):
                # Generate contact ID from name
                contact_name = tenant_data.get("ContactName", "")
                contact_id = f"tenant_contact_{hashlib.md5(contact_name.encode()).hexdigest()[:8]}"
                
                # Preserve all key/values from tenant data for contact info
                contact_info = tenant_data.copy()
                contact_info.update({
                    "person_id": contact_id,
                    "name": contact_name,
                    "role": "tenant_contact",
                    "source": "lease_deal_tenant",
                    "extraction_timestamp": datetime.now().isoformat()
                })
                contacts[contact_id] = contact_info
        
        self.processed_data["contacts"] = contacts
        self.stats["contacts_extracted"] = len(contacts)
    
    def _process_properties(self):
        """Process property data maintaining all key/values"""
        properties = {}
        
        for property_data in self.raw_data["properties"]:
            property_id = property_data.get("property_id")
            if property_id:
                # Preserve all key/values from property data
                properties[property_id] = property_data.copy()
        
        self.processed_data["properties"] = properties
    
    def _process_lease_deals(self):
        """Process lease deal data maintaining all key/values"""
        lease_deals = {}
        
        for lease_deal in self.raw_data["lease_deals"]:
            lease_deal_id = lease_deal.get("lease_deal_id")
            if lease_deal_id:
                # Preserve all key/values from lease deal data
                lease_deals[lease_deal_id] = lease_deal.copy()
        
        self.processed_data["lease_deals"] = lease_deals
    
    def _create_relationships(self):
        """Create basic relationship mappings between entities"""
        relationships = []
        
        # Create lease deal -> property relationships
        for lease_deal_id, lease_deal in self.processed_data["lease_deals"].items():
            property_id = lease_deal.get("property_id")
            if property_id:
                relationships.append({
                    "relationship_type": "lease_deal_property",
                    "lease_deal_id": lease_deal_id,
                    "property_id": property_id,
                    "created_timestamp": datetime.now().isoformat()
                })
        
        # Create company -> lease deal relationships from contact data (landlords)
        for contact_data in self.raw_data["lease_deal_contacts"]:
            lease_deal_id = contact_data.get("lease_deal_id")
            for landlord in contact_data.get("Landlord", []):
                company_id = landlord.get("CompanyId")
                if company_id and lease_deal_id:
                    relationships.append({
                        "relationship_type": "company_lease_deal",
                        "company_id": company_id,
                        "lease_deal_id": lease_deal_id,
                        "role": "landlord",
                        "created_timestamp": datetime.now().isoformat()
                    })
        
        # Create company -> lease deal relationships from tenant data (tenants)
        for tenant_data in self.raw_data["lease_deal_tenants"]:
            lease_deal_id = tenant_data.get("lease_deal_id")
            if tenant_data.get("Name") and lease_deal_id:
                # Generate same company ID as used in _process_companies
                company_name = tenant_data.get("Name", "")
                company_id = f"tenant_{hashlib.md5(company_name.encode()).hexdigest()[:8]}"
                
                relationships.append({
                    "relationship_type": "company_lease_deal",
                    "company_id": company_id,
                    "lease_deal_id": lease_deal_id,
                    "role": "tenant",
                    "created_timestamp": datetime.now().isoformat()
                })
        
        # Create contact -> company relationships
        for contact_id, contact in self.processed_data["contacts"].items():
            company_id = contact.get("company_id")
            if company_id:
                relationships.append({
                    "relationship_type": "contact_company",
                    "contact_id": contact_id,
                    "company_id": company_id,
                    "role": contact.get("role", "unknown"),
                    "created_timestamp": datetime.now().isoformat()
                })
        
        # Create contact -> lease deal relationships (via contact data)
        for contact_data in self.raw_data["lease_deal_contacts"]:
            lease_deal_id = contact_data.get("lease_deal_id")
            for landlord in contact_data.get("Landlord", []):
                for contact in landlord.get("Contacts", []):
                    person_id = contact.get("PersonId")
                    if person_id and lease_deal_id:
                        relationships.append({
                            "relationship_type": "contact_lease_deal",
                            "contact_id": person_id,
                            "lease_deal_id": lease_deal_id,
                            "role": "landlord_contact",
                            "created_timestamp": datetime.now().isoformat()
                        })
        
        # Create contact -> lease deal relationships (tenant contacts)
        for tenant_data in self.raw_data["lease_deal_tenants"]:
            lease_deal_id = tenant_data.get("lease_deal_id")
            if tenant_data.get("ContactName") and lease_deal_id:
                # Generate same contact ID as used in _process_contacts
                contact_name = tenant_data.get("ContactName", "")
                contact_id = f"tenant_contact_{hashlib.md5(contact_name.encode()).hexdigest()[:8]}"
                
                relationships.append({
                    "relationship_type": "contact_lease_deal",
                    "contact_id": contact_id,
                    "lease_deal_id": lease_deal_id,
                    "role": "tenant_contact",
                    "created_timestamp": datetime.now().isoformat()
                })
        
        # Create contact -> property relationships (via lease deals)
        for lease_deal_id, lease_deal in self.processed_data["lease_deals"].items():
            property_id = lease_deal.get("property_id")
            if property_id:
                # Link all contacts associated with this lease deal to the property
                for relationship in relationships:
                    if (relationship.get("relationship_type") == "contact_lease_deal" and 
                        relationship.get("lease_deal_id") == lease_deal_id):
                        contact_id = relationship.get("contact_id")
                        relationships.append({
                            "relationship_type": "contact_property",
                            "contact_id": contact_id,
                            "property_id": property_id,
                            "role": relationship.get("role"),
                            "created_timestamp": datetime.now().isoformat()
                        })
        
        # Create company -> property relationships (via lease deals)
        for relationship in relationships:
            if relationship.get("relationship_type") == "company_lease_deal":
                company_id = relationship.get("company_id")
                lease_deal_id = relationship.get("lease_deal_id")
                role = relationship.get("role")
                
                # Find the property for this lease deal
                for ld_id, lease_deal in self.processed_data["lease_deals"].items():
                    if ld_id == lease_deal_id:
                        property_id = lease_deal.get("property_id")
                        if property_id:
                            relationships.append({
                                "relationship_type": "company_property",
                                "company_id": company_id,
                                "property_id": property_id,
                                "role": f"{role}_at_property",
                                "created_timestamp": datetime.now().isoformat()
                            })
                        break
        
        self.processed_data["relationships"] = relationships
    
    
    
    
    async def _save_raw_data_checkpoint(self):
        """Save raw extracted data immediately after collection (before processing)"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        checkpoint_dir = Path("output") / f"raw_extraction_checkpoint_{timestamp}"
        checkpoint_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger.info(f"Saving raw data checkpoint to {checkpoint_dir}")
        
        # Save all raw data components
        raw_data_files = {
            "lease_deals_search.json": self.raw_data.get("lease_deals_search"),
            "lease_deals.json": self.raw_data.get("lease_deals", []),
            "lease_deal_tenants.json": self.raw_data.get("lease_deal_tenants", []),
            "lease_deal_contacts.json": self.raw_data.get("lease_deal_contacts", []),
            "properties.json": self.raw_data.get("properties", [])
        }
        
        for filename, data in raw_data_files.items():
            if data:  # Only save if data exists
                file_path = checkpoint_dir / filename
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False, default=str)
                self.logger.info(f"Saved raw {filename} with {len(data) if isinstance(data, (list, dict)) else 1} records")
        
        # Save extraction statistics at this checkpoint
        checkpoint_stats = {
            "checkpoint_timestamp": timestamp,
            "properties_processed": self.stats["properties_processed"],
            "api_calls_made": self.stats["api_calls_made"],
            "lease_deals_extracted": len(self.raw_data.get("lease_deals", [])),
            "tenants_extracted": len(self.raw_data.get("lease_deal_tenants", [])),
            "contacts_extracted": len(self.raw_data.get("lease_deal_contacts", [])),
            "properties_extracted": len(self.raw_data.get("properties", [])),
            "errors_so_far": len(self.stats["errors"])
        }
        
        stats_file = checkpoint_dir / "extraction_stats.json" 
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(checkpoint_stats, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Raw data checkpoint saved successfully: {len(self.raw_data.get('properties', []))} properties, {len(self.raw_data.get('lease_deals', []))} lease deals")
    
    @staticmethod
    def get_available_space_uses() -> Dict[int, str]:
        """
        Get available space use options for search criteria
        
        Returns:
            Dictionary mapping space use IDs to names
        """
        try:
            lookup_file = Path(__file__).parent.parent / "core" / "filters" / "lookup_values.json"
            with open(lookup_file, 'r') as f:
                data = json.load(f)
            
            # Access SpaceUses from Items structure
            space_uses_data = data["Items"]["SpaceUses"]
            
            # Convert string keys to integers
            space_uses = {}
            for key, value in space_uses_data.items():
                space_uses[int(key)] = value
            return space_uses
            
        except Exception as e:
            logging.getLogger(__name__).error(f"Failed to load space uses data: {str(e)}")
            # Fallback to hardcoded values (actual CoStar SpaceUses)
            return {
                1: "Office",
                2: "Office/Medical",
                3: "Office/Retail", 
                4: "Medical",
                5: "Retail",
                6: "Flex",
                7: "Industrial"
            }
    
    @staticmethod
    def get_available_markets() -> List[Dict[str, Any]]:
        """
        Get available market options with bounding boxes
        
        Returns:
            List of market dictionaries with MarketId, Name, and BoundingBox
        """
        try:
            markets_file = Path(__file__).parent.parent / "core" / "filters" / "markets.json"
            with open(markets_file, 'r') as f:
                data = json.load(f)
            return data["Items"]
        except Exception as e:
            logging.getLogger(__name__).error(f"Failed to load markets data: {str(e)}")
            return []
    
    @staticmethod
    def create_search_criteria(market_name: str, space_uses: List[int], 
                             min_years_out: int = 0, max_years_out: int = 2) -> Dict:
        """
        Create search criteria with user-selected market and space uses
        
        Args:
            market_name: Name of the market (e.g., "Orange County (California)")
            space_uses: List of space use IDs (e.g., [1, 7] for Office and Industrial)
            min_years_out: Minimum years from today for lease expiration (default: 0 = today)
            max_years_out: Maximum years from today for lease expiration (default: 2)
            
        Returns:
            Complete search criteria dictionary
        """
        # Find market by name
        markets = ComprehensiveExtractionWorkflow.get_available_markets()
        selected_market = None
        for market in markets:
            if market["Name"] == market_name:
                selected_market = market
                break
        
        if not selected_market:
            raise ValueError(f"Market '{market_name}' not found. Available markets: {[m['Name'] for m in markets[:5]]}...")
        
        # Calculate dynamic lease expiration dates
        today = datetime.now()
        min_expiration = today + timedelta(days=365 * min_years_out)  # 0 years = today
        max_expiration = today + timedelta(days=365 * max_years_out)
        
        return {
            "Lease": {
                "LeaseDeal": {
                    "ExcludeSuppressedLeaseComp": True,
                    "SpaceUses": space_uses,
                    "LeaseExpirationDate": {
                        "Minimum": min_expiration.strftime("%Y/%m/%d"),
                        "Maximum": max_expiration.strftime("%Y/%m/%d")
                    }
                }
            },
            "BoundingBox": selected_market["BoundingBox"]
        }
    
    @staticmethod
    def print_available_options():
        """
        Print available space uses and markets for user reference
        """
        print("\n" + "="*60)
        print("AVAILABLE SEARCH OPTIONS")
        print("="*60)
        
        # Print space uses
        print("\n📋 SPACE USES:")
        space_uses = ComprehensiveExtractionWorkflow.get_available_space_uses()
        for space_id, name in space_uses.items():
            print(f"   {space_id}: {name}")
        
        # Print sample markets
        print("\n🌎 MARKETS (sample - use get_available_markets() for full list):")
        markets = ComprehensiveExtractionWorkflow.get_available_markets()
        sample_markets = markets[:10]  # Show first 10 as examples
        for market in sample_markets:
            print(f"   {market['MarketId']}: {market['Name']}")
        
        print(f"\n   ... and {len(markets) - 10} more markets")
        print("\n💡 USAGE EXAMPLE:")
        print("   criteria = ComprehensiveExtractionWorkflow.create_search_criteria(")
        print("       market_name='Orange County (California)',")
        print("       space_uses=[1, 7],  # Office and Industrial")
        print("       min_years_out=0,    # Leases expiring from today onwards (default)")
        print("       max_years_out=2     # Leases expiring up to 2 years from today (default)")
        print("   )")
        print("="*60)
    
    @staticmethod
    def get_lookup_values() -> Dict[str, Any]:
        """
        Get all lookup values from the filters folder
        
        Returns:
            Dictionary containing all lookup/enum values from Items
        """
        try:
            lookup_file = Path(__file__).parent.parent / "core" / "filters" / "lookup_values.json"
            with open(lookup_file, 'r') as f:
                data = json.load(f)
                return data.get("Items", {})
        except Exception as e:
            logging.getLogger(__name__).error(f"Failed to load lookup values: {str(e)}")
            return {}
    
    @staticmethod
    def get_available_lease_types() -> Dict[int, str]:
        """Get available lease types (if available in lookup_values)"""
        lookup_data = ComprehensiveExtractionWorkflow.get_lookup_values()
        lease_types = {}
        # Check if LeaseTypes exists in the actual lookup_values structure
        if "LeaseTypes" in lookup_data:
            for key, value in lookup_data["LeaseTypes"].items():
                lease_types[int(key)] = value
        return lease_types
    
    @staticmethod
    def get_available_lookup_categories() -> List[str]:
        """Get all available lookup categories from lookup_values"""
        lookup_data = ComprehensiveExtractionWorkflow.get_lookup_values()
        return list(lookup_data.keys())
    
    @staticmethod
    def print_all_lookup_options():
        """
        Print comprehensive list of all available lookup options
        """
        print("\n" + "="*70)
        print("COMPREHENSIVE LOOKUP OPTIONS")
        print("="*70)
        
        lookup_data = ComprehensiveExtractionWorkflow.get_lookup_values()
        
        # Space Uses (always show this as it's most important)
        print("\n📋 SPACE USES:")
        space_uses = ComprehensiveExtractionWorkflow.get_available_space_uses()
        for key, value in space_uses.items():
            print(f"   {key}: {value}")
        
        # Show sample of other available categories
        categories_shown = 0
        for category, values in lookup_data.items():
            if category == "SpaceUses":  # Already shown above
                continue
            if categories_shown >= 3:  # Limit to avoid overwhelming output
                break
            if isinstance(values, dict) and len(values) > 0:
                print(f"\n📂 {category.upper()}:")
                # Show first 5 items from each category
                for i, (key, value) in enumerate(values.items()):
                    if i >= 5:
                        print(f"   ... and {len(values) - 5} more")
                        break
                    print(f"   {key}: {value}")
                categories_shown += 1
        
        # Show sample markets
        print("\n🌎 MARKETS (sample):")
        markets = ComprehensiveExtractionWorkflow.get_available_markets()
        for market in markets[:5]:
            print(f"   {market['MarketId']}: {market['Name']}")
        print(f"   ... and {len(markets) - 5} more markets")
        
        # Show all available categories
        all_categories = ComprehensiveExtractionWorkflow.get_available_lookup_categories()
        print(f"\n💡 AVAILABLE LOOKUP CATEGORIES ({len(all_categories)} total):")
        print(f"   {', '.join(all_categories[:10])}...")
        
        print("="*70)
    
    async def save_extraction_results(self, output_dir: str):
        """Save extraction results to JSON files for database import"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save processed data files (database-ready)
        files_to_save = {
            f"companies_{timestamp}.json": self.processed_data["companies"],
            f"contacts_{timestamp}.json": self.processed_data["contacts"], 
            f"properties_{timestamp}.json": self.processed_data["properties"],
            f"lease_deals_{timestamp}.json": self.processed_data["lease_deals"],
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
            "total_records": sum(len(data) if isinstance(data, (dict, list)) else 1 for data in files_to_save.values())
        }
        
        metadata_path = output_path / f"extraction_metadata_{timestamp}.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Comprehensive extraction saved to {output_path}")
        return str(output_path)