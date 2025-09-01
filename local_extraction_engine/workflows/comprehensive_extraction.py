#!/usr/bin/env python3
"""
Comprehensive CoStar Data Extraction Workflow

Extracts complete market intelligence data from CoStar including:
- Companies (landlords, tenants, brokers, investment funds)
- Contacts (decision makers with detailed information)
- Properties (building details, market conditions, financials)
- Lease Deals (transaction history, terms, relationships)
- Market Intelligence (financial performance, investment activity)

Business Value:
- Complete marketing database for landlord and tenant targeting
- Investment fund tracking and relationship mapping
- Financial performance analysis and benchmarking
- Market timing and opportunity identification

Data Flow:
1. Search lease deals in target geography (Orange County office/industrial)
2. Extract property and lease deal details via REST endpoints
3. Enhance with financial and contact data via GraphQL
4. Normalize and deduplicate companies/contacts
5. Calculate marketing intelligence metrics
6. Export database-ready JSON files

Output Files:
- companies.json (deduplicated companies with intelligence)
- contacts.json (decision makers with roles and relationships)
- properties.json (property details with market conditions)
- lease_deals.json (transaction history and terms)
- market_intelligence.json (financial metrics and performance)
- relationships.json (company-property-contact mappings)
- extraction_metadata.json (processing stats and configuration)
"""

import asyncio
import logging
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Set, Tuple
import hashlib
from collections import defaultdict

class ComprehensiveExtractionWorkflow:
    """
    Orchestrates comprehensive CoStar data extraction for marketing intelligence
    
    Architecture:
    - Single-threaded processing to respect rate limits
    - Progressive data enhancement (REST → GraphQL → Intelligence)
    - Comprehensive deduplication and relationship mapping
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
            "properties": [],
            "tenant_lists": [],
            "property_contacts": [],
            "buyer_seller_data": [],
            "income_expenses": [],
            "market_conditions": []
        }
        
        self.processed_data = {
            "companies": {},
            "contacts": {},
            "properties": {},
            "lease_deals": {},
            "relationships": [],
            "market_intelligence": {}
        }
        
        # Processing statistics
        self.stats = {
            "start_time": None,
            "end_time": None,
            "lease_deals_found": 0,
            "properties_processed": 0,
            "companies_deduplicated": 0,
            "contacts_deduplicated": 0,
            "api_calls_made": 0,
            "errors": [],
            
            # Anti-detection analysis
            "detection_risk": {
                "api_call_times": [],  # Track response times for pattern analysis
                "request_intervals": [],  # Track time between requests  
                "success_rate": 0.0,  # % of successful API calls
                "failed_requests": 0,
                "rate_limit_hits": 0,
                "unusual_responses": [],  # Track any weird status codes
                "session_duration": 0,
                "avg_request_time": 0,
                "request_frequency": 0,  # requests per minute
                "endpoint_distribution": {},  # Which endpoints hit how often
                "error_patterns": []
            }
        }
    
    def _get_default_config(self) -> Dict:
        """Get default configuration for Orange County office/industrial extraction"""
        return {
            "search_criteria": {
                "Lease": {
                    "LeaseDeal": {
                        "ExcludeSuppressedLeaseComp": True,
                        "SpaceUses": [1, 7],  # Office and Industrial
                        "LeaseExpirationDate": {
                            "Minimum": "2025/08/30",
                            "Maximum": "2027/08/30"
                        }
                    }
                },
                "BoundingBox": {
                    "UpperLeft": {
                        "Latitude": 34.04671642735135,
                        "Longitude": -118.39270773964843
                    },
                    "LowerRight": {
                        "Latitude": 33.286659919197035,
                        "Longitude": -117.13614646035155
                    }
                },
                "Geography": {
                    "CountryCode": "US",
                    "Filter": {
                        "Ids": [187],
                        "FilterType": 10,
                        "AdditionalData": [
                            {
                                "countyId": 187,
                                "countyName": "Orange, CA",
                                "marketId": 11244,
                                "subdivisionId": None,
                                "boundingBox": {
                                    "upperLeftLatitude": 33.947512,
                                    "upperLeftLongitude": -118.1158672,
                                    "lowerRightLatitude": 33.386629,
                                    "lowerRightLongitude": -117.412987
                                }
                            }
                        ]
                    }
                }
            },
            "processing": {
                "max_properties": 50,  # Temporary limit for testing detection
                "include_financial_data": True,
                "include_market_conditions": True,
                "deduplicate_companies": True,
                "calculate_intelligence_metrics": True,
                "rate_limit_delay": 1.0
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
        required_keys = ['search_criteria', 'processing', 'output']
        
        missing_keys = []
        for key in required_keys:
            if key not in self.config:
                missing_keys.append(key)
        
        if missing_keys:
            self.logger.error(f"Missing required config keys: {missing_keys}")
            self.logger.error(f"Available config keys: {list(self.config.keys())}")
            raise ValueError(f"Missing required configuration keys: {missing_keys}")
        
        # Validate search_criteria structure
        if not isinstance(self.config['search_criteria'], dict):
            raise ValueError("search_criteria must be a dictionary")
        
        self.logger.info("Configuration validation passed")
    
    async def execute_extraction(self) -> Dict[str, Any]:
        """
        Main extraction method - orchestrates complete data collection process
        
        Returns:
            Extraction results with data and statistics
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("=== Starting Comprehensive CoStar Data Extraction ===")
            
            # Phase 1: Search lease deals to get PropertyIds and LeaseDealIds
            await self._phase_1_search_lease_deals()
            
            # User confirmation before proceeding with data extraction
            if not self._confirm_extraction_proceed():
                self.logger.info("Extraction cancelled by user")
                return {"status": "cancelled", "message": "User cancelled extraction after search phase"}
            
            # Phase 2: Extract property and lease deal details (REST)
            await self._phase_2_extract_core_data()
            
            # Save raw data immediately after extraction (before processing)
            if self.config["output"]["save_raw_data"]:
                await self._save_raw_data_checkpoint()
            
            # Phase 3: Enhance with financial and contact intelligence (GraphQL)
            await self._phase_3_enhance_intelligence()
            
            # Phase 4: Process and normalize data
            await self._phase_4_process_data()
            
            # Phase 5: Calculate marketing intelligence metrics
            await self._phase_5_calculate_intelligence()
            
            self.stats["end_time"] = datetime.now()
            
            # Generate anti-detection risk assessment
            risk_assessment = self._generate_detection_risk_report()
            
            self.logger.info("=== Comprehensive Extraction Completed Successfully ===")
            
            return {
                "raw_data": self.raw_data,
                "processed_data": self.processed_data,
                "statistics": self.stats,
                "configuration": self.config,
                "risk_assessment": risk_assessment
            }
            
        except Exception as e:
            self.logger.error(f"Comprehensive extraction failed: {str(e)}")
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
        print(f"📍 Location: Orange County, CA")
        print(f"🏗️  Property Types: Office & Industrial")
        print(f"📅 Lease Expirations: 2025-2027")
        print(f"{'='*60}")
        
        if max_props and max_props < self.stats['properties_found']:
            print(f"⚠️  TESTING MODE: Limited to {max_props} properties (of {self.stats['properties_found']} found)")
            print(f"🔬 This is for anti-detection testing")
        
        print("\nThis will extract detailed information for:")
        print(f"  • Property details, contacts, and tenant rosters")
        print(f"  • Lease deal information and tenant data") 
        print(f"  • Company and contact relationships")
        print(f"  • Market intelligence and financial data")
        print(f"\n⏱️  Estimated time: ~{actual_props * 2} minutes")
        print(f"🔗 API calls: ~{actual_props * 5} requests")
        print(f"🕵️  Detection Risk Assessment will be generated after extraction")
        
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
    
    async def _phase_2_extract_core_data(self):
        """Phase 2: Extract property and lease deal core data"""
        self.logger.info("Phase 2: Extracting core property and lease deal data...")
        
        items = self.raw_data["lease_deals_search"]["Items"]
        max_properties = self.config["processing"].get("max_properties")
        
        if max_properties:
            items = items[:max_properties]
            self.logger.info(f"Limited to {max_properties} properties for testing")
        
        for i, item in enumerate(items, 1):
            try:
                property_id = item["PropertyId"]
                lease_deal_ids = item.get("LeaseDealIds", [])
                
                self.logger.info(f"Processing property {i}/{len(items)}: {property_id}")
                
                # Get property details
                await self._extract_property_data(property_id)
                
                # Get lease deal details
                for lease_deal_id in lease_deal_ids:
                    await self._extract_lease_deal_data(lease_deal_id, property_id)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                
                self.stats["properties_processed"] += 1
                
            except Exception as e:
                self.logger.error(f"Failed to process property {property_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "property_id": property_id,
                    "phase": "phase_2_core_data"
                })
    
    async def _extract_property_data(self, property_id: int):
        """Extract comprehensive property data"""
        try:
            # Basic property details
            property_data = await self.api_client.get_property_details(
                property_id, None
            )
            
            if property_data:
                property_data["property_id"] = property_id
                property_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["properties"].append(property_data)
            
            # Tenant roster
            tenant_data = await self.api_client.get_property_tenant_list(property_id)
            if tenant_data:
                tenant_data["property_id"] = property_id
                tenant_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["tenant_lists"].append(tenant_data)
            
            # Property contacts
            contact_data = await self.api_client.get_property_contacts(
                property_id, None
            )
            if contact_data:
                contact_data["property_id"] = property_id
                contact_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_contacts"].append(contact_data)
            
            self.stats["api_calls_made"] += 3
            
        except Exception as e:
            self.logger.error(f"Property data extraction failed for {property_id}: {str(e)}")
            raise
    
    async def _extract_lease_deal_data(self, lease_deal_id: int, property_id: int):
        """Extract comprehensive lease deal data"""
        try:
            # Basic lease deal info
            lease_deal_data = await self.api_client.get_lease_deal_info(lease_deal_id)
            if lease_deal_data:
                lease_deal_data["lease_deal_id"] = lease_deal_id
                lease_deal_data["property_id"] = property_id
                lease_deal_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["lease_deals"].append(lease_deal_data)
            
            # Tenant information
            tenant_info = await self.api_client.get_lease_deal_tenant(lease_deal_id)
            if tenant_info:
                # Merge tenant info with lease deal data
                if lease_deal_data:
                    lease_deal_data["tenant_info"] = tenant_info
            
            # Contact information  
            contact_info = await self.api_client.get_lease_deal_contacts(lease_deal_id)
            if contact_info:
                # Merge contact info with lease deal data
                if lease_deal_data:
                    lease_deal_data["contact_info"] = contact_info
            
            self.stats["api_calls_made"] += 3
            
        except Exception as e:
            self.logger.error(f"Lease deal data extraction failed for {lease_deal_id}: {str(e)}")
            raise
    
    async def _phase_3_enhance_intelligence(self):
        """Phase 3: Enhance data with financial and market intelligence"""
        self.logger.info("Phase 3: Enhancing with financial and market intelligence...")
        
        if not self.config["processing"]["include_financial_data"]:
            self.logger.info("Skipping financial data enhancement (disabled in config)")
            return
        
        # Extract unique property IDs from actually processed properties (respects limits)
        property_ids = set()
        for property_data in self.raw_data["properties"]:
            property_id = property_data.get("property_id")
            if property_id:
                property_ids.add(property_id)
        
        for property_id in property_ids:
            try:
                # Market conditions
                if self.config["processing"]["include_market_conditions"]:
                    market_data = await self.api_client.get_market_conditions(property_id)
                    if market_data:
                        market_data["property_id"] = property_id
                        market_data["extraction_timestamp"] = datetime.now().isoformat()
                        self.raw_data["market_conditions"].append(market_data)
                
                # Rate limiting
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                self.stats["api_calls_made"] += 1
                
            except Exception as e:
                self.logger.error(f"Intelligence enhancement failed for property {property_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "property_id": property_id,
                    "phase": "phase_3_intelligence"
                })
    
    async def _phase_4_process_data(self):
        """Phase 4: Normalize and deduplicate data"""
        self.logger.info("Phase 4: Processing and normalizing data...")
        
        # Process companies (with deduplication)
        self._process_companies()
        
        # Process contacts (with deduplication)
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
        """Extract and deduplicate companies from all data sources"""
        companies = {}
        
        # Extract from lease deal contacts
        for lease_deal in self.raw_data["lease_deals"]:
            contact_info = lease_deal.get("contact_info", {})
            
            # Process landlords
            for landlord in contact_info.get("Landlord", []):
                company_id = landlord.get("CompanyId")
                if company_id:
                    companies[company_id] = {
                        "company_id": company_id,
                        "name": landlord.get("Name"),
                        "company_type": "landlord",
                        "address": landlord.get("DisplayAddress", {}),
                        "phone_numbers": landlord.get("PhoneNumbers", []),
                        "website": landlord.get("Website", {}),
                        "sic_id": landlord.get("SICId"),
                        "naic_id": landlord.get("NAICId"),
                        "industry_type_id": landlord.get("IndustryTypeId"),
                        "source": "lease_deal_contact",
                        "extraction_timestamp": datetime.now().isoformat()
                    }
        
        # Extract from tenant information
        for lease_deal in self.raw_data["lease_deals"]:
            tenant_info = lease_deal.get("tenant_info", {})
            
            if tenant_info.get("Company"):
                company_data = tenant_info["Company"]
                
                # Generate a company ID based on company name (if no ID available)
                company_name = tenant_info.get("Name", "")
                company_id = f"tenant_{hashlib.md5(company_name.encode()).hexdigest()[:8]}"
                
                companies[company_id] = {
                    "company_id": company_id,
                    "name": company_name,
                    "company_type": "tenant",
                    "industry": company_data.get("Industry"),
                    "company_type_detail": company_data.get("CompanyType"),
                    "stock_info": company_data.get("Stock"),
                    "territory": company_data.get("Territory"),
                    "structure": company_data.get("Structure"),
                    "headquarters": company_data.get("Headquartered"),
                    "year_established": company_data.get("YearEstablished"),
                    "location_count": company_data.get("LocationCount"),
                    "employee_count": company_data.get("EmployeeCount"),
                    "total_area_occupied": company_data.get("TotalAreaOccupied"),
                    "average_area_occupied": company_data.get("AverageAreaOccupied"),
                    "sic": tenant_info.get("SIC"),
                    "naics": tenant_info.get("NAICS"),
                    "source": "lease_deal_tenant",
                    "extraction_timestamp": datetime.now().isoformat()
                }
        
        self.processed_data["companies"] = companies
        self.stats["companies_deduplicated"] = len(companies)
    
    def _process_contacts(self):
        """Extract and deduplicate contacts from all data sources"""
        contacts = {}
        
        # Extract from lease deal contacts
        for lease_deal in self.raw_data["lease_deals"]:
            contact_info = lease_deal.get("contact_info", {})
            
            for landlord in contact_info.get("Landlord", []):
                for contact in landlord.get("Contacts", []):
                    person_id = contact.get("PersonId")
                    if person_id:
                        contacts[person_id] = {
                            "person_id": person_id,
                            "name": contact.get("Name"),
                            "title": contact.get("Title"),
                            "company_id": landlord.get("CompanyId"),
                            "phone_numbers": contact.get("PhoneNumbers", []),
                            "email_address": contact.get("EmailAddress"),
                            "contact_methods": contact.get("ContactMethods", []),
                            "role": "landlord_contact",
                            "source": "lease_deal_contact",
                            "extraction_timestamp": datetime.now().isoformat()
                        }
        
        # Extract tenant contacts
        for lease_deal in self.raw_data["lease_deals"]:
            tenant_info = lease_deal.get("tenant_info", {})
            
            if tenant_info.get("ContactName"):
                # Generate contact ID from name
                contact_name = tenant_info.get("ContactName", "")
                contact_id = f"tenant_contact_{hashlib.md5(contact_name.encode()).hexdigest()[:8]}"
                
                contacts[contact_id] = {
                    "person_id": contact_id,
                    "name": contact_name,
                    "phone_number": tenant_info.get("ContactPhoneNumber"),
                    "company_name": tenant_info.get("Name"),
                    "role": "tenant_contact",
                    "source": "lease_deal_tenant",
                    "extraction_timestamp": datetime.now().isoformat()
                }
        
        self.processed_data["contacts"] = contacts
        self.stats["contacts_deduplicated"] = len(contacts)
    
    def _process_properties(self):
        """Process and normalize property data"""
        properties = {}
        
        for property_data in self.raw_data["properties"]:
            property_id = property_data.get("property_id")
            if property_id:
                properties[property_id] = {
                    "property_id": property_id,
                    "property_type_id": property_data.get("propertyTypeId"),
                    "property_description": property_data.get("propertyDescription"),
                    "building_info": property_data.get("building"),
                    "walk_score": property_data.get("walkScore"),
                    "transit_score": property_data.get("transitScore"),
                    "extraction_timestamp": property_data.get("extraction_timestamp")
                }
        
        # Add market conditions
        for market_data in self.raw_data["market_conditions"]:
            property_id = market_data.get("property_id")
            if property_id and property_id in properties:
                properties[property_id]["market_conditions"] = market_data
        
        self.processed_data["properties"] = properties
    
    def _process_lease_deals(self):
        """Process and normalize lease deal data"""
        lease_deals = {}
        
        for lease_deal in self.raw_data["lease_deals"]:
            lease_deal_id = lease_deal.get("lease_deal_id")
            if lease_deal_id:
                lease_deals[lease_deal_id] = {
                    "lease_deal_id": lease_deal_id,
                    "property_id": lease_deal.get("property_id"),
                    "tenant_info": lease_deal.get("tenant_info"),
                    "contact_info": lease_deal.get("contact_info"),
                    "extraction_timestamp": lease_deal.get("extraction_timestamp")
                }
        
        self.processed_data["lease_deals"] = lease_deals
    
    def _create_relationships(self):
        """Create relationship mappings between entities"""
        relationships = []
        
        # Company-Property relationships (ownership, management, tenancy)
        for lease_deal_id, lease_deal in self.processed_data["lease_deals"].items():
            property_id = lease_deal.get("property_id")
            contact_info = lease_deal.get("contact_info", {})
            
            # Landlord relationships
            for landlord in contact_info.get("Landlord", []):
                company_id = landlord.get("CompanyId")
                if company_id and property_id:
                    relationships.append({
                        "relationship_type": "landlord_property",
                        "company_id": company_id,
                        "property_id": property_id,
                        "lease_deal_id": lease_deal_id,
                        "created_timestamp": datetime.now().isoformat()
                    })
        
        self.processed_data["relationships"] = relationships
    
    async def _phase_5_calculate_intelligence(self):
        """Phase 5: Calculate marketing intelligence metrics"""
        self.logger.info("Phase 5: Calculating marketing intelligence metrics...")
        
        if not self.config["processing"]["calculate_intelligence_metrics"]:
            self.logger.info("Skipping intelligence calculation (disabled in config)")
            return
        
        intelligence = {
            "company_portfolios": self._calculate_company_portfolios(),
            "market_metrics": self._calculate_market_metrics(),
            "opportunity_scores": self._calculate_opportunity_scores(),
            "calculation_timestamp": datetime.now().isoformat()
        }
        
        self.processed_data["market_intelligence"] = intelligence
    
    def _calculate_company_portfolios(self) -> Dict:
        """Calculate portfolio metrics for each company"""
        portfolios = {}
        
        # Group properties by company
        company_properties = defaultdict(list)
        
        for relationship in self.processed_data["relationships"]:
            if relationship["relationship_type"] == "landlord_property":
                company_id = relationship["company_id"]
                property_id = relationship["property_id"]
                company_properties[company_id].append(property_id)
        
        # Calculate portfolio metrics
        for company_id, property_ids in company_properties.items():
            portfolios[company_id] = {
                "company_id": company_id,
                "property_count": len(property_ids),
                "property_ids": property_ids,
                "portfolio_type": "landlord" if len(property_ids) > 1 else "single_property",
                "calculation_timestamp": datetime.now().isoformat()
            }
        
        return portfolios
    
    def _calculate_market_metrics(self) -> Dict:
        """Calculate overall market performance metrics"""
        metrics = {
            "total_properties": len(self.processed_data["properties"]),
            "total_companies": len(self.processed_data["companies"]),
            "total_contacts": len(self.processed_data["contacts"]),
            "total_lease_deals": len(self.processed_data["lease_deals"]),
            "landlord_count": len([c for c in self.processed_data["companies"].values() if c.get("company_type") == "landlord"]),
            "tenant_count": len([c for c in self.processed_data["companies"].values() if c.get("company_type") == "tenant"]),
            "calculation_timestamp": datetime.now().isoformat()
        }
        
        return metrics
    
    def _calculate_opportunity_scores(self) -> Dict:
        """Calculate opportunity scores for marketing targeting"""
        # This is a simplified example - can be expanded based on business logic
        opportunities = {}
        
        for company_id, company in self.processed_data["companies"].items():
            # Ensure company is not None
            if not company:
                continue
                
            score = 0
            
            # Score based on company type and size
            if company.get("company_type") == "landlord":
                score += 10
            
            # Safe access to employee count (only available for tenant companies)
            employee_count = company.get("employee_count") or {}
            if isinstance(employee_count, dict) and employee_count.get("Raw", 0) > 100:
                score += 5
            
            opportunities[company_id] = {
                "company_id": company_id,
                "opportunity_score": score,
                "opportunity_type": "landlord_targeting" if company.get("company_type") == "landlord" else "tenant_targeting",
                "calculation_timestamp": datetime.now().isoformat()
            }
        
        return opportunities
    
    def _generate_detection_risk_report(self):
        """Generate detailed anti-detection risk assessment report"""
        risk_data = self.stats["detection_risk"]
        
        # Calculate final metrics
        if self.stats["end_time"] and self.stats["start_time"]:
            duration = (self.stats["end_time"] - self.stats["start_time"]).total_seconds()
            risk_data["session_duration"] = duration
            risk_data["request_frequency"] = (self.stats["api_calls_made"] / duration) * 60 if duration > 0 else 0
        
        # Calculate success rate
        total_requests = self.stats["api_calls_made"]
        successful_requests = total_requests - risk_data["failed_requests"]
        risk_data["success_rate"] = (successful_requests / total_requests * 100) if total_requests > 0 else 0
        
        # Calculate average request time
        if risk_data["api_call_times"]:
            risk_data["avg_request_time"] = sum(risk_data["api_call_times"]) / len(risk_data["api_call_times"])
        
        # Generate risk assessment
        risk_level = "LOW"
        risk_factors = []
        
        # Check for automation patterns
        if risk_data["request_frequency"] > 30:  # More than 30 requests/minute
            risk_level = "HIGH"
            risk_factors.append(f"High request frequency: {risk_data['request_frequency']:.1f} req/min")
        
        if len(set(risk_data["request_intervals"])) < 3:  # Too consistent timing
            risk_level = "MEDIUM" if risk_level == "LOW" else risk_level
            risk_factors.append("Highly consistent request timing (automated pattern)")
        
        if risk_data["success_rate"] > 95:  # Too perfect success rate
            risk_level = "MEDIUM" if risk_level == "LOW" else risk_level  
            risk_factors.append(f"Unusually high success rate: {risk_data['success_rate']:.1f}%")
        
        if risk_data["failed_requests"] == 0 and total_requests > 20:
            risk_factors.append("Zero failed requests (unusual for manual usage)")
        
        # Print detailed report
        print(f"\n{'='*70}")
        print("🕵️  ANTI-DETECTION RISK ASSESSMENT")
        print(f"{'='*70}")
        print(f"🚨 Overall Risk Level: {risk_level}")
        
        if risk_factors:
            print(f"\n⚠️  Risk Factors Identified:")
            for factor in risk_factors:
                print(f"   • {factor}")
        
        print(f"\n📊 Session Statistics:")
        print(f"   • Total API Calls: {self.stats['api_calls_made']}")
        print(f"   • Success Rate: {risk_data['success_rate']:.1f}%")
        print(f"   • Failed Requests: {risk_data['failed_requests']}")
        print(f"   • Session Duration: {risk_data['session_duration']:.1f} seconds")
        print(f"   • Request Frequency: {risk_data['request_frequency']:.1f} requests/minute")
        print(f"   • Avg Response Time: {risk_data['avg_request_time']:.3f}s")
        
        print(f"\n🎯 Endpoint Usage:")
        for endpoint, count in risk_data["endpoint_distribution"].items():
            print(f"   • {endpoint}: {count} calls")
        
        print(f"\n💡 Recommendations:")
        if risk_level == "HIGH":
            print("   🔴 STOP - High detection risk! Consider:")
            print("      • Reduce request frequency (add longer delays)")
            print("      • Add random delays between requests") 
            print("      • Process smaller batches over multiple sessions")
            print("      • Wait 24-48 hours before next extraction")
        elif risk_level == "MEDIUM":
            print("   🟡 CAUTION - Some automation patterns detected:")
            print("      • Add more randomization to request timing")
            print("      • Consider smaller batch sizes")
            print("      • Monitor for any account restrictions")
        else:
            print("   🟢 LOW RISK - Extraction pattern appears natural")
            print("      • Current approach seems safe")
            print("      • Can likely scale up carefully")
        
        print(f"{'='*70}")
        
        return {"risk_level": risk_level, "risk_factors": risk_factors, "metrics": risk_data}
    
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
            "properties.json": self.raw_data.get("properties", []),
            "tenant_lists.json": self.raw_data.get("tenant_lists", []),
            "property_contacts.json": self.raw_data.get("property_contacts", []),
            "market_conditions.json": self.raw_data.get("market_conditions", [])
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
            "properties_extracted": len(self.raw_data.get("properties", [])),
            "contacts_extracted": len(self.raw_data.get("property_contacts", [])),
            "errors_so_far": len(self.stats["errors"])
        }
        
        stats_file = checkpoint_dir / "extraction_stats.json" 
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(checkpoint_stats, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Raw data checkpoint saved successfully: {len(self.raw_data.get('properties', []))} properties, {len(self.raw_data.get('lease_deals', []))} lease deals")
    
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
            f"relationships_{timestamp}.json": self.processed_data["relationships"],
            f"market_intelligence_{timestamp}.json": self.processed_data["market_intelligence"]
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