#!/usr/bin/env python3
"""
CoStar For-Sale Properties Extraction Workflow

Extracts comprehensive data for for-sale properties using the same proven
architecture as the comprehensive extraction workflow. Focuses on raw data
collection for investment opportunities, market intelligence, and broker insights.

Data Flow:
1. Search for-sale properties in target geography using property search endpoint
2. Extract property IDs from search results (Pins array -> 'i' key)
3. Extract comprehensive property details for each property concurrently
4. Extract for-sale listings, sale comparables, and market intelligence
5. Save raw data in organized JSON format for future processing

Endpoints Used:
- POST /bff2/property/search/placards (for-sale property search)
- GET /properties/{propertyId} (property details)  
- GET /properties/{propertyId}/forSaleList (for-sale listings)
- GET /properties/{propertyId}/saleComparables (comparable sales)
- GET /properties/{propertyId}/saleCompList (sale comp list)
- GET /properties/{propertyId}/tenants (tenant information)
- GET /properties/{propertyId}/contacts (property contacts)
- GET /properties/{propertyId}/spaces (space details)
- GET /properties/{propertyId}/UnitMix (unit mix data)
- GET /properties/{propertyId}/stackingPlan (stacking plan)

Output Files:
- Raw data JSON files with complete property intelligence
- Extraction metadata and statistics
- Error logs and processing reports
"""

import asyncio
import logging
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
import threading

class ForSaleExtractionWorkflow:
    """
    Orchestrates CoStar for-sale property data extraction using concurrent processing
    
    Architecture:
    - Extends proven comprehensive extraction workflow patterns
    - REST-only API calls for clean data extraction  
    - Concurrent processing with semaphore control
    - Raw data focus with comprehensive property intelligence
    - Database-ready output format
    """
    
    def __init__(self, api_client, config: Dict = None):
        """
        Initialize for-sale extraction workflow
        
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
        
        # Data storage for raw data
        self.raw_data = {
            "for_sale_search": None,
            "properties": [],
            "for_sale_listings": [],
            "sale_comparables": [],
            "sale_comp_lists": [],
            "property_tenants": [],
            "property_contacts": [],
            "property_spaces": [],
            "property_unit_mix": [],
            "property_stacking_plans": []
        }
        
        # Processing statistics
        self.stats = {
            "start_time": None,
            "end_time": None,
            "properties_found": 0,
            "properties_processed": 0,
            "for_sale_listings_extracted": 0,
            "sale_comparables_extracted": 0,
            "api_calls_made": 0,
            "errors": []
        }
        
        # Thread-safe statistics updates
        self._stats_lock = threading.Lock()
    
    def _get_default_config(self) -> Dict:
        """Get default configuration for for-sale property extraction"""
        return {
            "search_criteria": {
                "0": {
                    "BoundingBox": {
                        "UpperLeft": {
                            "Latitude": 34.005742734685086,
                            "Longitude": -118.32404318886717
                        },
                        "LowerRight": {
                            "Latitude": 33.32797749273126,
                            "Longitude": -117.20481101113279
                        }
                    },
                    "Property": {
                        "PropertyTypes": [5, 2]  
                    },
                    "Sale": {
                        "ForSale": {
                            "SearchOnForSaleAttributes": True
                        }
                    },
                    "ListingType": 2
                },
                "1": 10,  # Properties per page
                "2": 1,   # Page number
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
            "output": {
                "save_raw_data": True,
                "create_reports": True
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
        Main extraction method - orchestrates for-sale data collection process
        
        Returns:
            Extraction results with raw data and statistics
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("=== Starting CoStar For-Sale Property Extraction ===")
            
            # Phase 1: Search for-sale properties to get PropertyIds
            await self._phase_1_search_for_sale_properties()
            
            # User confirmation before proceeding with data extraction
            if not self._confirm_extraction_proceed():
                self.logger.info("Extraction cancelled by user")
                return {"status": "cancelled", "message": "User cancelled extraction after search phase"}
            
            # Phase 2: Extract comprehensive property data concurrently
            await self._phase_2_extract_property_data()
            
            # Save raw data checkpoint
            if self.config["output"]["save_raw_data"]:
                await self._save_raw_data_checkpoint()
            
            self.stats["end_time"] = datetime.now()
            
            self.logger.info("=== For-Sale Property Extraction Completed Successfully ===")
            
            return {
                "raw_data": self.raw_data,
                "statistics": self.stats,
                "configuration": self.config
            }
            
        except Exception as e:
            self.logger.error(f"For-sale property extraction failed: {str(e)}")
            self.stats["errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "phase": "main_execution"
            })
            raise
    
    async def _phase_1_search_for_sale_properties(self):
        """Phase 1: Search for for-sale properties in target geography"""
        self.logger.info("Phase 1: Searching for for-sale properties...")
        
        # Validate search criteria before using
        if "search_criteria" not in self.config:
            self.logger.error(f"search_criteria not found in config. Available keys: {list(self.config.keys())}")
            raise KeyError("search_criteria key missing from workflow configuration")
        
        search_criteria = self.config["search_criteria"]
        self.logger.info(f"Using search criteria with keys: {list(search_criteria.keys())}")
        
        search_results = await self.api_client.search_for_sale_properties(search_criteria)
        
        if not search_results or "searchResult" not in search_results or "Pins" not in search_results["searchResult"]:
            raise Exception("For-sale property search failed - no results returned")
        
        self.raw_data["for_sale_search"] = search_results
        pins = search_results["searchResult"]["Pins"]
        
        self.stats["properties_found"] = len(pins)
        
        self.logger.info(f"Found {self.stats['properties_found']} for-sale properties")
    
    def _confirm_extraction_proceed(self) -> bool:
        """Ask user to confirm proceeding with data extraction after search results"""
        max_props = self.config["processing"].get("max_properties")
        actual_props = min(max_props, self.stats['properties_found']) if max_props else self.stats['properties_found']
        
        print(f"\n{'='*60}")
        print("FOR-SALE SEARCH RESULTS SUMMARY")
        print(f"{'='*60}")
        print(f"🏢 Found {self.stats['properties_found']} for-sale properties")
        print(f"{'='*60}")
        
        if max_props and max_props < self.stats['properties_found']:
            print(f"⚠️  LIMITED: Processing {max_props} properties (of {self.stats['properties_found']} found)")
        
        print("\nThis will extract:")
        print(f"  • Property details and specifications")
        print(f"  • For-sale listing information")
        print(f"  • Sale comparables and market data")
        print(f"  • Tenant and contact information")
        print(f"  • Space details and unit mix")
        print(f"\n⏱️  Estimated API calls: ~{actual_props * 8} requests")
        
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
    
    async def _phase_2_extract_property_data(self):
        """Phase 2: Extract comprehensive property data for all for-sale properties"""
        self.logger.info("Phase 2: Extracting comprehensive property data...")
        
        pins = self.raw_data["for_sale_search"]["searchResult"]["Pins"]
        max_properties = self.config["processing"].get("max_properties")
        
        if max_properties:
            pins = pins[:max_properties]
            self.logger.info(f"Limited to {max_properties} properties")
        
        # Extract property IDs from pins (using 'i' key as specified)
        property_ids = []
        for pin in pins:
            property_id = pin.get('i')  # Property ID is in 'i' key
            if property_id:
                property_ids.append(property_id)
        
        self.logger.info(f"Extracted {len(property_ids)} property IDs for processing")
        
        # Extract comprehensive property data concurrently
        semaphore = asyncio.Semaphore(self.config["processing"]["max_concurrent_requests"])
        tasks = [
            self._extract_single_property_comprehensive(semaphore, property_id, i, len(property_ids))
            for i, property_id in enumerate(property_ids, 1)
        ]
        await asyncio.gather(*tasks, return_exceptions=True)
    
    async def _extract_single_property_comprehensive(self, semaphore, property_id, index, total):
        """
        Extract comprehensive data for a single property with semaphore control
        
        Args:
            semaphore: Asyncio semaphore for concurrency control
            property_id: CoStar property ID
            index: Current item index (for logging)
            total: Total number of items (for logging)
        """
        async with semaphore:
            try:
                self.logger.info(f"Processing property {index}/{total}: {property_id}")
                
                # Extract all property data endpoints concurrently for this property
                property_tasks = [
                    self._extract_property_details(property_id),
                    self._extract_for_sale_list(property_id),
                    self._extract_sale_comparables(property_id),
                    self._extract_sale_comp_list(property_id),
                    self._extract_property_tenants(property_id),
                    self._extract_property_contacts(property_id),
                    self._extract_property_spaces(property_id),
                    self._extract_property_unit_mix(property_id),
                    self._extract_property_stacking_plan(property_id)
                ]
                
                # Execute all endpoints for this property concurrently
                results = await asyncio.gather(*property_tasks, return_exceptions=True)
                
                # Rate limiting after processing all endpoints for this property
                await asyncio.sleep(self.config["processing"]["rate_limit_delay"])
                
                with self._stats_lock:
                    self.stats["api_calls_made"] += len(property_tasks)
                    self.stats["properties_processed"] += 1
                
            except Exception as e:
                self.logger.error(f"Failed to extract comprehensive data for property {property_id}: {str(e)}")
                self.stats["errors"].append({
                    "error": str(e),
                    "property_id": property_id,
                    "phase": "phase_2_comprehensive_extraction"
                })
    
    async def _extract_property_details(self, property_id):
        """Extract basic property details"""
        try:
            property_data = await self.api_client.get_property_details(property_id)
            if property_data:
                property_data["property_id"] = property_id
                property_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["properties"].append(property_data)
        except Exception as e:
            self.logger.error(f"Failed to extract property details for {property_id}: {str(e)}")
    
    async def _extract_for_sale_list(self, property_id):
        """Extract for-sale listing information"""
        try:
            for_sale_data = await self.api_client.get_property_for_sale_list(property_id)
            if for_sale_data:
                for_sale_data["property_id"] = property_id
                for_sale_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["for_sale_listings"].append(for_sale_data)
                with self._stats_lock:
                    self.stats["for_sale_listings_extracted"] += 1
        except Exception as e:
            self.logger.error(f"Failed to extract for-sale list for {property_id}: {str(e)}")
    
    async def _extract_sale_comparables(self, property_id):
        """Extract sale comparables data"""
        try:
            sale_comp_data = await self.api_client.get_property_sale_comparables(property_id)
            if sale_comp_data:
                sale_comp_data["property_id"] = property_id
                sale_comp_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["sale_comparables"].append(sale_comp_data)
                with self._stats_lock:
                    self.stats["sale_comparables_extracted"] += 1
        except Exception as e:
            self.logger.error(f"Failed to extract sale comparables for {property_id}: {str(e)}")
    
    async def _extract_sale_comp_list(self, property_id):
        """Extract sale comp list data"""
        try:
            sale_comp_list_data = await self.api_client.get_property_sale_comp_list(property_id)
            if sale_comp_list_data:
                sale_comp_list_data["property_id"] = property_id
                sale_comp_list_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["sale_comp_lists"].append(sale_comp_list_data)
        except Exception as e:
            self.logger.error(f"Failed to extract sale comp list for {property_id}: {str(e)}")
    
    async def _extract_property_tenants(self, property_id):
        """Extract property tenant information"""
        try:
            tenant_data = await self.api_client.get_property_tenants(property_id)
            if tenant_data:
                tenant_data["property_id"] = property_id
                tenant_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_tenants"].append(tenant_data)
        except Exception as e:
            self.logger.error(f"Failed to extract tenants for {property_id}: {str(e)}")
    
    async def _extract_property_contacts(self, property_id):
        """Extract property contact information"""
        try:
            contact_data = await self.api_client.get_property_contacts(property_id)
            if contact_data:
                contact_data["property_id"] = property_id
                contact_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_contacts"].append(contact_data)
        except Exception as e:
            self.logger.error(f"Failed to extract contacts for {property_id}: {str(e)}")
    
    async def _extract_property_spaces(self, property_id):
        """Extract property space information"""
        try:
            space_data = await self.api_client.get_property_spaces(property_id)
            if space_data:
                space_data["property_id"] = property_id
                space_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_spaces"].append(space_data)
        except Exception as e:
            self.logger.error(f"Failed to extract spaces for {property_id}: {str(e)}")
    
    async def _extract_property_unit_mix(self, property_id):
        """Extract property unit mix information"""
        try:
            unit_mix_data = await self.api_client.get_property_unit_mix(property_id)
            if unit_mix_data:
                unit_mix_data["property_id"] = property_id
                unit_mix_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_unit_mix"].append(unit_mix_data)
        except Exception as e:
            self.logger.error(f"Failed to extract unit mix for {property_id}: {str(e)}")
    
    async def _extract_property_stacking_plan(self, property_id):
        """Extract property stacking plan information"""
        try:
            stacking_data = await self.api_client.get_property_stacking_plan(property_id)
            if stacking_data:
                stacking_data["property_id"] = property_id
                stacking_data["extraction_timestamp"] = datetime.now().isoformat()
                self.raw_data["property_stacking_plans"].append(stacking_data)
        except Exception as e:
            self.logger.error(f"Failed to extract stacking plan for {property_id}: {str(e)}")
    
    async def _save_raw_data_checkpoint(self):
        """Save raw extracted data immediately after collection"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        checkpoint_dir = Path("output") / f"for_sale_extraction_checkpoint_{timestamp}"
        checkpoint_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger.info(f"Saving raw for-sale data checkpoint to {checkpoint_dir}")
        
        # Save all raw data components
        raw_data_files = {
            "for_sale_search.json": self.raw_data.get("for_sale_search"),
            "properties.json": self.raw_data.get("properties", []),
            "for_sale_listings.json": self.raw_data.get("for_sale_listings", []),
            "sale_comparables.json": self.raw_data.get("sale_comparables", []),
            "sale_comp_lists.json": self.raw_data.get("sale_comp_lists", []),
            "property_tenants.json": self.raw_data.get("property_tenants", []),
            "property_contacts.json": self.raw_data.get("property_contacts", []),
            "property_spaces.json": self.raw_data.get("property_spaces", []),
            "property_unit_mix.json": self.raw_data.get("property_unit_mix", []),
            "property_stacking_plans.json": self.raw_data.get("property_stacking_plans", [])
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
            "properties_found": self.stats["properties_found"],
            "properties_processed": self.stats["properties_processed"],
            "for_sale_listings_extracted": self.stats["for_sale_listings_extracted"],
            "sale_comparables_extracted": self.stats["sale_comparables_extracted"],
            "api_calls_made": self.stats["api_calls_made"],
            "errors_count": len(self.stats["errors"])
        }
        
        stats_file = checkpoint_dir / "extraction_stats.json" 
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(checkpoint_stats, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Raw for-sale data checkpoint saved successfully: {len(self.raw_data.get('properties', []))} properties processed")
    
    async def save_extraction_results(self, output_dir: str):
        """Save extraction results to JSON files"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save all raw data files
        for data_type, data in self.raw_data.items():
            if data:
                file_path = output_path / f"{data_type}_{timestamp}.json"
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False, default=str)
                self.logger.info(f"Saved {data_type}_{timestamp}.json with {len(data) if isinstance(data, (list, dict)) else 1} records")
        
        # Save extraction metadata
        metadata = {
            "extraction_timestamp": timestamp,
            "configuration": self.config,
            "statistics": self.stats,
            "total_records": sum(len(data) if isinstance(data, (list, dict)) else 1 for data in self.raw_data.values() if data)
        }
        
        metadata_path = output_path / f"for_sale_extraction_metadata_{timestamp}.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"For-sale extraction saved to {output_path}")
        return str(output_path)
    
    @staticmethod
    def create_search_criteria(bounding_box: Dict, property_types: List[int], 
                             page_size: int = 100, page_number: int = 1) -> Dict:
        """
        Create search criteria for for-sale properties
        
        Args:
            bounding_box: Geographic bounds with UpperLeft and LowerRight coordinates
            property_types: List of property type IDs (e.g., [5, 2] for Office and Retail)
            page_size: Number of properties per page (default: 100)
            page_number: Page number to retrieve (default: 1)
            
        Returns:
            Complete search criteria dictionary
        """
        return {
            "0": {
                "BoundingBox": bounding_box,
                "Property": {
                    "PropertyTypes": property_types
                },
                "Sale": {
                    "ForSale": {
                        "SearchOnForSaleAttributes": True
                    }
                },
                "ListingType": 2
            },
            "1": page_size,
            "2": page_number,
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
    
    @staticmethod
    def print_usage_example():
        """Print usage example for the for-sale extraction workflow"""
        print("\n" + "="*70)
        print("FOR-SALE EXTRACTION WORKFLOW USAGE")
        print("="*70)
        
        print("\n💡 EXAMPLE USAGE:")
        print("   from workflows.for_sale_extraction import ForSaleExtractionWorkflow")
        print("   from core.costar_client import CoStarAPIClient")
        print("   ")
        print("   # Create search criteria")
        print("   bounding_box = {")
        print('       "UpperLeft": {"Latitude": 34.0057, "Longitude": -118.3240},')
        print('       "LowerRight": {"Latitude": 33.3280, "Longitude": -117.2048}')
        print("   }")
        print("   ")
        print("   search_criteria = ForSaleExtractionWorkflow.create_search_criteria(")
        print("       bounding_box=bounding_box,")
        print("       property_types=[5, 2],  # Office and Retail")
        print("       page_size=100")
        print("   )")
        print("   ")
        print("   # Initialize and run workflow")
        print("   config = {'search_criteria': search_criteria}")
        print("   workflow = ForSaleExtractionWorkflow(api_client, config)")
        print("   results = await workflow.execute_extraction()")
        print("="*70)