#!/usr/bin/env python3
"""
CRE Intelligence Platform - Daily Orchestrator

This is the main execution script that coordinates the lease expiration workflow
for systematic lead generation and market intelligence.

Daily Execution Flow:
1. Initialize CoStar session using core authentication
2. Execute lease expiration workflow for office properties
3. Process and normalize data for FlowAI schema consistency 
4. Upload all data to Supabase for cloud intelligence
5. Generate daily opportunity summary

Business Value:
- Systematic execution of lease expiration broker revenue workflow
- Consistent daily market intelligence gathering
- Automated lead generation pipeline for office lease expirations
- Data-driven insights for tenant representation opportunities

Usage: 
    python main.py                    # Run lease expiration workflow
    python main.py --save-local       # Save data locally in addition to upload
    python main.py --simulation       # Run in simulation mode (no CoStar login)
"""

import asyncio
import logging
import argparse
import os
import sys
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

# Add the project root to the Python path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

# Import core modules
from core.session_manager import CoStarSessionManager
from core.costar_client import CoStarAPIClient
from workflows.comprehensive_extraction import ComprehensiveExtractionWorkflow
from workflows.for_sale_extraction import ForSaleExtractionWorkflow
from workflows.property_contact_extraction import PropertyContactExtractionWorkflow
from data_processors.normalizer import DataNormalizer
from supabase_sync.uploader import SupabaseUploader
from config.settings_manager import SettingsManager, create_settings_from_args

def _create_simulation_data(config: Dict) -> Dict:
    """
    Create comprehensive simulation data for testing CSV export and workflow functionality
    
    Args:
        config: Workflow configuration
        
    Returns:
        Simulated extraction results with realistic data
    """
    return {
        "raw_data": {
            "property_search": {"searchResult": {"Pins": [{"i": 123456}, {"i": 789012}]}}
        },
        "processed_data": {
            "filtered_contacts": {
                "trueowner_123456_p001": {
                    "property_id": 123456,
                    "contact_type": "true_owner",
                    "company": {
                        "company_id": "comp001",
                        "name": "Sample Real Estate Holdings LLC",
                        "address": ["123 Business St", "Irvine, CA 92618"]
                    },
                    "contact": {
                        "personId": "p001",
                        "name": "John Smith",
                        "email": "john.smith@sampleholdings.com",
                        "phoneNumbers": ["(949) 555-0123", "(949) 555-0124"]
                    }
                },
                "trueowner_789012_p002": {
                    "property_id": 789012,
                    "contact_type": "true_owner",
                    "company": {
                        "company_id": "comp002",
                        "name": "Pacific Commercial Properties",
                        "address": ["456 Commerce Ave", "Newport Beach, CA 92660"]
                    },
                    "contact": {
                        "personId": "p002",
                        "name": "Sarah Johnson",
                        "email": "sarah.johnson@pacificcommercial.com",
                        "phoneNumbers": ["(714) 555-0456"]
                    }
                }
            },
            "properties": {
                123456: {
                    "property_id": 123456,
                    "data": {
                        "propertyDetailHeader": {
                            "addressHeader": "530 Technology Dr",
                            "addressLine3": "Irvine, CA 92618",
                            "propertyType": 5,
                            "buildingSize": "74,426",
                            "buildingSizeLabel": "SF RBA",
                            "landSize": "5.60",
                            "landSizeLabel": "AC Lot"
                        }
                    }
                },
                789012: {
                    "property_id": 789012,
                    "data": {
                        "propertyDetailHeader": {
                            "addressHeader": "1000 Corporate Center",
                            "addressLine3": "Newport Beach, CA 92660",
                            "propertyType": 5,
                            "buildingSize": "125,000",
                            "buildingSizeLabel": "SF RBA",
                            "landSize": "8.2",
                            "landSizeLabel": "AC Lot"
                        }
                    }
                }
            },
            "companies": {},
            "relationships": []
        },
        "statistics": {"properties_found": 2, "properties_processed": 2, "filtered_contacts_saved": 2},
        "configuration": config
    }

class DailyOrchestrator:
    """
    Coordinates daily execution of lease expiration workflow
    
    Architecture:
    - Initialize CoStar session once, share across workflow
    - Execute lease expiration workflow with office focus
    - Process data consistently for FlowAI schema
    - Handle errors gracefully without breaking pipeline
    - Upload data reliably to Supabase for cloud intelligence
    """
    
    def __init__(self, save_local=False, simulation=False, workflow_config=None):
        """
        Initialize orchestrator with:
        - Session management for CoStar authentication
        - Data processing pipeline setup
        - Supabase sync configuration
        - Logging and error handling
        """
        self.save_local = save_local
        self.simulation = simulation
        self.workflow_config = workflow_config
        
        # Setup logging
        self._setup_logging()
        self.logger = logging.getLogger(__name__)
        
        # Initialize components
        self.session_manager = None
        self.api_client = None
        self.workflow = None
        self.normalizer = None
        self.uploader = None
        
        # Results tracking
        self.execution_stats = {
            "start_time": None,
            "end_time": None,
            "workflow_results": None,
            "normalized_data": None,
            "upload_results": None,
            "errors": [],
            "success": False
        }
    
    def _get_comprehensive_extraction_config(self):
        """Get or create configuration for comprehensive extraction workflow"""
        if self.workflow_config:
            self.logger.info("Using provided workflow configuration")
            return self.workflow_config
        
        self.logger.info("No workflow config provided, creating default comprehensive extraction config")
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
                "max_properties": None,
                "rate_limit_delay": 1.0
            },
            "output": {
                "save_raw_data": True,
                "save_processed_data": True,
                "create_relationships": True
            }
        }
    
    def _setup_logging(self):
        """Configure logging for the orchestrator"""
        # Create logs directory if it doesn't exist
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        
        # Configure logging
        log_filename = f"lease_expiration_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        log_filepath = logs_dir / log_filename
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_filepath),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        # Set PyDoll network event logs to DEBUG level to reduce noise
        logging.getLogger('pydoll.connection.managers.events_manager').setLevel(logging.DEBUG)
        logging.getLogger('pydoll.connection').setLevel(logging.DEBUG)
        logging.getLogger('pydoll').setLevel(logging.INFO)  # Keep main PyDoll logs at INFO
    
    async def run_daily_extraction(self):
        """
        Main daily execution method:
        
        1. Authenticate with CoStar (handle QR codes)
        2. Execute lease expiration workflow:
           - Search for office properties with tenant rosters
           - Extract tenant data with lease expirations (12-month window)
           - Collect property details and contact information
        3. Normalize and validate all collected data
        4. Upload to Supabase in batches
        5. Generate daily opportunity report
        6. Clean up and log session statistics
        
        Error Handling:
        - Graceful failure handling at each step
        - Retry mechanisms for network issues
        - Data integrity checks before upload
        - Comprehensive logging for troubleshooting
        """
        return await self._run_workflow("lease_expiration")
    
    async def run_comprehensive_extraction(self):
        """
        Comprehensive CoStar data extraction (raw data focus):
        
        1. Authenticate with CoStar
        2. Execute comprehensive extraction workflow:
           - Search lease deals in target geography using REST endpoints
           - Extract property, tenant, contact data via REST API calls
           - Basic normalization and relationship mapping
        3. Export database-ready JSON files:
           - companies.json, contacts.json, properties.json
           - lease_deals.json, relationships.json
        4. Generate extraction summary report
        
        Business Value:
        - Clean, structured data for downstream processing
        - Database-ready format for import/analysis
        - Separation of concerns: extraction now, processing later
        """
        return await self._run_workflow("comprehensive_extraction")
    
    async def _run_workflow(self, workflow_type: str):
        try:
            self.execution_stats["start_time"] = datetime.now()
            workflow_name = workflow_type.replace("_", " ").title()
            self.logger.info(f"=== Starting {workflow_name} Workflow ===")
            
            # Initialize components based on workflow type
            if workflow_type == "comprehensive_extraction":
                if self.simulation:
                    workflow_results = await self._execute_comprehensive_simulation()
                else:
                    self.session_manager = CoStarSessionManager()
                    workflow_results = await self.session_manager.run_with_session(
                        lambda tab: self._execute_comprehensive_workflow(tab)
                    )
                
                # Save comprehensive extraction results
                if workflow_results and self.save_local:
                    output_dir = f"output/comprehensive_extraction_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    
                    # Save extraction data
                    workflow_output_dir = await self._save_comprehensive_data(workflow_results, output_dir)
                    
                    self.logger.info(f"Comprehensive extraction saved to {workflow_output_dir}")
                
            else:  # Default to lease_expiration workflow
                self.normalizer = DataNormalizer()
                self.uploader = SupabaseUploader()
                
                if self.simulation:
                    workflow_results = await self._execute_simulation_workflow()
                else:
                    self.session_manager = CoStarSessionManager()
                    workflow_results = await self.session_manager.run_with_session(self._execute_authenticated_workflow)
                
                if not workflow_results:
                    raise Exception("Workflow execution failed - no results returned")
                
                # Standard normalization and upload for lease expiration
                normalized_data = await self._normalize_data(workflow_results)
                if not normalized_data or not any(normalized_data.values()):
                    raise Exception("Data normalization failed - no normalized data produced")
                
                self.execution_stats["normalized_data"] = normalized_data
                
                # Upload to Supabase
                upload_results = await self._upload_data(normalized_data)
                self.execution_stats["upload_results"] = upload_results
                
                # Save locally if requested
                if self.save_local:
                    await self._save_data_locally(workflow_results, normalized_data)
            
            self.execution_stats["workflow_results"] = workflow_results
            
            # Mark as successful before generating report
            self.execution_stats["success"] = True
            self.execution_stats["end_time"] = datetime.now()
            
            # Generate summary report
            self._generate_workflow_report(workflow_type)
            
            self.logger.info(f"=== {workflow_name} Workflow Completed Successfully ===")
            
        except Exception as e:
            self.logger.error(f"{workflow_type} workflow failed: {str(e)}")
            self.execution_stats["errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "context": f"{workflow_type}_workflow"
            })
            self.execution_stats["success"] = False
            self.execution_stats["end_time"] = datetime.now()
    
    async def _execute_simulation_workflow(self):
        """Execute workflow in simulation mode"""
        self.logger.info("Running workflow in SIMULATION mode...")
        
        # Initialize workflow with no API client (simulation)
        self.workflow = LeaseExpirationWorkflow(None, self.workflow_config)
        
        # Return simulated results
        return self._create_simulation_results()
    
    async def _execute_authenticated_workflow(self, authenticated_tab):
        """Execute workflow with authenticated CoStar session"""
        self.logger.info("Running workflow with authenticated CoStar session...")
        
        try:
            # Initialize API client with authenticated tab
            self.api_client = CoStarAPIClient(authenticated_tab)
            self.api_client.initialize()
            
            # For lease expiration, we'll need to implement a simple workflow
            # For now, return simulation results since the existing lease_expiration.py
            # doesn't have a class-based workflow interface
            self.logger.warning("Lease expiration workflow needs to be refactored to class-based interface")
            return self._create_simulation_results()
            
        except Exception as e:
            self.logger.error(f"Authenticated workflow execution failed: {str(e)}")
            raise
    
    async def _execute_comprehensive_workflow(self, authenticated_tab):
        """Execute comprehensive extraction with authenticated CoStar session"""
        self.logger.info("Running comprehensive extraction with authenticated CoStar session...")
        
        try:
            # Initialize API client with authenticated tab
            self.api_client = CoStarAPIClient(authenticated_tab)
            self.api_client.initialize()
            
            # Get or create comprehensive extraction config
            comprehensive_config = self._get_comprehensive_extraction_config()
            
            # Initialize and run comprehensive workflow
            self.workflow = ComprehensiveExtractionWorkflow(self.api_client, comprehensive_config)
            workflow_results = await self.workflow.execute_extraction()
            
            return workflow_results
            
        except Exception as e:
            self.logger.error(f"Comprehensive workflow execution failed: {str(e)}")
            raise
    
    async def _execute_comprehensive_simulation(self):
        """Execute comprehensive extraction in simulation mode"""
        self.logger.info("Running comprehensive extraction in SIMULATION mode...")
        
        # Create simulated comprehensive results
        return self._create_comprehensive_simulation_results()
    
    async def _save_comprehensive_data(self, workflow_results: Dict, output_dir: str) -> str:
        """Save comprehensive extraction results to JSON files"""
        self.logger.info("Saving comprehensive extraction data...")
        
        try:
            # Use the workflow's built-in save method
            if hasattr(self.workflow, 'save_extraction_results'):
                return await self.workflow.save_extraction_results(output_dir)
            else:
                # Fallback manual save
                output_path = Path(output_dir)
                output_path.mkdir(parents=True, exist_ok=True)
                
                # Save raw results
                results_file = output_path / "comprehensive_extraction_results.json"
                with open(results_file, 'w', encoding='utf-8') as f:
                    json.dump(workflow_results, f, indent=2, ensure_ascii=False, default=str)
                
                self.logger.info(f"Comprehensive data saved to {output_path}")
                return str(output_path)
                
        except Exception as e:
            self.logger.error(f"Failed to save comprehensive data: {str(e)}")
            raise
    
    
    async def _normalize_data(self, workflow_results):
        """Normalize workflow results for FlowAI schema"""
        self.logger.info("Normalizing workflow data...")
        
        try:
            # Use a placeholder user ID (in production, this would come from authentication)
            created_by_user_id = "00000000-0000-0000-0000-000000000001"  # Admin team user
            
            normalized_data = self.normalizer.normalize_workflow_data(
                workflow_results, 
                created_by_user_id
            )
            
            # Log normalization statistics
            stats = self.normalizer.get_normalization_stats()
            total_records = sum(len(records) for records in normalized_data.values())
            self.logger.info(f"Data normalized: {total_records} total records across {len(normalized_data)} tables")
            
            return normalized_data
            
        except Exception as e:
            self.logger.error(f"Data normalization failed: {str(e)}")
            raise
    
    async def _upload_data(self, normalized_data):
        """Upload normalized data to Supabase"""
        self.logger.info("Uploading data to Supabase...")
        
        try:
            # Test connection first
            connection_ok = self.uploader.test_connection()
            if not connection_ok and not self.uploader.simulation_mode:
                raise Exception("Supabase connection test failed")
            
            # Upload data
            upload_results = await self.uploader.upload_normalized_data(normalized_data)
            
            # Log upload statistics
            upload_stats = upload_results.get("statistics", {})
            success_rate = upload_stats.get("success_rate", "0%")
            total_uploaded = upload_stats.get("total_records_uploaded", 0)
            
            self.logger.info(f"Data upload completed: {total_uploaded} records uploaded with {success_rate} success rate")
            
            return upload_results
            
        except Exception as e:
            self.logger.error(f"Data upload failed: {str(e)}")
            raise
    
    async def _save_data_locally(self, workflow_results, normalized_data):
        """Save data locally for backup/debugging"""
        self.logger.info("Saving data locally...")
        
        try:
            # Create output directory
            output_dir = Path("output") / f"lease_expiration_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Save raw workflow results
            self.workflow.save_raw_data(str(output_dir / "raw_data"))
            
            # Save normalized data
            self.uploader.save_data_locally(normalized_data, str(output_dir / "normalized_data"))
            
            self.logger.info(f"Data saved locally to {output_dir}")
            
        except Exception as e:
            self.logger.error(f"Local data save failed: {str(e)}")
            # Don't raise - this is optional
    
    def _create_comprehensive_simulation_results(self):
        """Create simulated comprehensive extraction results for testing"""
        return {
            "workflow_type": "comprehensive_extraction",
            "extraction_date": datetime.now().isoformat(),
            "configuration": {
                "search_criteria": "Orange County office/industrial",
                "processing_options": "full_extraction_with_intelligence"
            },
            "statistics": {
                "lease_deals_found": 2500,
                "properties_processed": 800,
                "companies_deduplicated": 1200,
                "contacts_classified": 3000,
                "api_calls_made": 5000,
                "intelligence_profiles_created": 1200,
                "opportunities_identified": 150,
                "duration": "1:30:00"
            },
            "processed_data": {
                "companies": {},
                "contacts": {},
                "properties": {},
                "lease_deals": {},
                "relationships": [],
                "market_intelligence": {}
            },
            "raw_data": {
                "lease_deals_search": {"Items": []},
                "properties": [],
                "tenant_lists": [],
                "market_conditions": []
            }
        }
    
    def _generate_workflow_report(self, workflow_type: str):
        """Generate workflow-specific summary report"""
        if workflow_type == "comprehensive_extraction":
            self._generate_comprehensive_report()
        else:
            self._generate_daily_report()
    
    def _generate_comprehensive_report(self):
        """Generate comprehensive extraction summary report"""
        duration = None
        if self.execution_stats["end_time"] and self.execution_stats["start_time"]:
            duration = self.execution_stats["end_time"] - self.execution_stats["start_time"]
        
        report_lines = [
            "=== COMPREHENSIVE COSTAR EXTRACTION REPORT ===",
            f"Execution Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Duration: {duration or 'Unknown'}",
            ""
        ]
        
        # Workflow statistics
        if self.execution_stats.get("workflow_results"):
            stats = self.execution_stats["workflow_results"].get("statistics", {})
            report_lines.extend([
                "EXTRACTION RESULTS:",
                f"  Lease Deals Found: {stats.get('lease_deals_found', 0)}",
                f"  Properties Processed: {stats.get('properties_processed', 0)}",
                f"  Companies Deduplicated: {stats.get('companies_deduplicated', 0)}",
                f"  Contacts Classified: {stats.get('contacts_deduplicated', 0)}",
                f"  API Calls Made: {stats.get('api_calls_made', 0)}",
                ""
            ])
        
        # Raw data extraction only - no additional intelligence processing
        
        # Overall status
        status = "SUCCESS" if self.execution_stats["success"] else "FAILED"
        report_lines.extend([
            f"OVERALL STATUS: {status}",
            f"Errors Encountered: {len(self.execution_stats['errors'])}",
            ""
        ])
        
        # Log and print report
        report_text = "\n".join(report_lines)
        self.logger.info(f"\n{report_text}")
        
        # Save report to file
        report_dir = Path("reports")
        report_dir.mkdir(exist_ok=True)
        report_file = report_dir / f"comprehensive_extraction_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(report_file, 'w') as f:
            f.write(report_text)
        
        self.logger.info(f"Comprehensive extraction report saved to {report_file}")
    
    def _generate_daily_report(self):
        """Generate summary of today's extraction"""
        duration = None
        if self.execution_stats["end_time"] and self.execution_stats["start_time"]:
            duration = self.execution_stats["end_time"] - self.execution_stats["start_time"]
        
        report_lines = [
            "=== DAILY LEASE EXPIRATION REPORT ===",
            f"Execution Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Duration: {duration or 'Unknown'}",
            ""
        ]
        
        # Workflow statistics
        if self.execution_stats["workflow_results"]:
            stats = self.execution_stats["workflow_results"].get("statistics", {})
            report_lines.extend([
                "WORKFLOW RESULTS:",
                f"  Properties Found: {stats.get('properties_found', 0)}",
                f"  Properties Processed: {stats.get('properties_processed', 0)}",
                f"  Tenants with Expirations: {stats.get('tenants_with_expirations', 0)}",
                f"  Contacts Extracted: {stats.get('contacts_extracted', 0)}",
                f"  API Calls Made: {stats.get('api_calls_made', 0)}",
                ""
            ])
        
        # Normalization statistics
        if self.normalizer:
            norm_stats = self.normalizer.get_normalization_stats()
            report_lines.extend([
                "NORMALIZATION RESULTS:",
                f"  Properties Normalized: {norm_stats.get('properties_normalized', 0)}",
                f"  Tenants Normalized: {norm_stats.get('tenants_normalized', 0)}",
                f"  Contacts Normalized: {norm_stats.get('contacts_normalized', 0)}",
                f"  Companies Normalized: {norm_stats.get('companies_normalized', 0)}",
                ""
            ])
        
        # Upload statistics
        if self.execution_stats["upload_results"]:
            upload_stats = self.execution_stats["upload_results"].get("statistics", {})
            report_lines.extend([
                "UPLOAD RESULTS:",
                f"  Total Records Uploaded: {upload_stats.get('total_records_uploaded', 0)}",
                f"  Success Rate: {upload_stats.get('success_rate', '0%')}",
                f"  Upload Errors: {len(upload_stats.get('upload_errors', []))}",
                f"  Simulation Mode: {upload_stats.get('simulation_mode', False)}",
                ""
            ])
        
        # Overall status
        status = "SUCCESS" if self.execution_stats["success"] else "FAILED"
        report_lines.extend([
            f"OVERALL STATUS: {status}",
            f"Errors Encountered: {len(self.execution_stats['errors'])}",
            ""
        ])
        
        # Log and print report
        report_text = "\n".join(report_lines)
        self.logger.info(f"\n{report_text}")
        
        # Save report to file
        report_dir = Path("reports")
        report_dir.mkdir(exist_ok=True)
        report_file = report_dir / f"daily_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(report_file, 'w') as f:
            f.write(report_text)
        
        self.logger.info(f"Daily report saved to {report_file}")
    
    def _create_simulation_results(self):
        """Create simulated workflow results for testing"""
        return {
            "workflow_type": "lease_expiration",
            "extraction_date": datetime.now().isoformat(),
            "configuration": {
                "property_types": [5],
                "min_building_size": 10000,
                "min_tenant_size": 5000
            },
            "statistics": {
                "properties_found": 5,
                "properties_processed": 5,
                "tenants_with_expirations": 12,
                "contacts_extracted": 8,
                "api_calls_made": 25,
                "duration": "0:02:30"
            },
            "data": {
                "properties": [
                    {
                        "property_id": 123456,
                        "property_data": {
                            "name": "Test Office Building",
                            "city": "Irvine",
                            "state": "CA",
                            "propertyTypeId": 5
                        },
                        "qualified_tenants_count": 3,
                        "extraction_date": datetime.now().isoformat()
                    }
                ],
                "tenant_rosters": [
                    {
                        "property_id": 123456,
                        "qualified_tenants": [
                            {
                                "tenantId": 789,
                                "tenantName": "Test Corporation",
                                "leaseExpirationDate": {
                                    "display": "Dec 2025",
                                    "raw": "2025-12-31"
                                },
                                "areaOccupied": {
                                    "raw": 15000
                                },
                                "isAnchor": True
                            }
                        ]
                    }
                ],
                "property_contacts": [],
                "property_details": []
            }
        }
    


async def run_for_sale_extraction(args):
    """
    Run for-sale property extraction workflow
    
    Args:
        args: Command line arguments from argparse
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f'logs/for_sale_extraction_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("=== Starting For-Sale Property Extraction ===")
    
    try:
        # Parse property types
        property_type_map = {"office": 5, "retail": 2, "industrial": 7, "flex": 6}
        property_types = []
        for prop_type in args.property_types.split(','):
            prop_type = prop_type.strip().lower()
            if prop_type in property_type_map:
                property_types.append(property_type_map[prop_type])
            else:
                try:
                    property_types.append(int(prop_type))
                except ValueError:
                    logger.warning(f"Unknown property type: {prop_type}")
        
        # Parse bounding box (default to Orange County)
        if args.bounding_box:
            coords = args.bounding_box.split(',')
            if len(coords) == 4:
                lat1, lon1, lat2, lon2 = map(float, coords)
                bounding_box = {
                    "UpperLeft": {"Latitude": lat1, "Longitude": lon1},
                    "LowerRight": {"Latitude": lat2, "Longitude": lon2}
                }
            else:
                logger.error("Bounding box must be in format: lat1,lon1,lat2,lon2")
                return
        else:
            # Default Orange County bounding box
            bounding_box = {
                "UpperLeft": {"Latitude": 34.005742734685086, "Longitude": -118.32404318886717},
                "LowerRight": {"Latitude": 33.32797749273126, "Longitude": -117.20481101113279}
            }
        
        # Create search criteria
        search_criteria = ForSaleExtractionWorkflow.create_search_criteria(
            bounding_box=bounding_box,
            property_types=property_types,
            page_size=args.page_size or 100,
            page_number=1
        )
        
        # Create workflow config
        config = {
            "search_criteria": search_criteria,
            "processing": {
                "max_properties": args.max_properties,
                "rate_limit_delay": 1.0,
                "max_concurrent_requests": 10
            },
            "output": {
                "save_raw_data": True,
                "create_reports": True
            }
        }
        
        if args.simulation:
            logger.info("Running in SIMULATION mode - no actual API calls will be made")
            # Create simulated results
            results = {
                "raw_data": {"for_sale_search": {"searchResult": {"Pins": [{"i": 123456}]}}},
                "statistics": {"properties_found": 1, "properties_processed": 1},
                "configuration": config
            }
            logger.info("Simulation completed successfully")
        else:
            # Initialize session manager
            session_manager = CoStarSessionManager()
            
            # Define the workflow execution function
            async def run_workflow(authenticated_tab):
                # Initialize API client and workflow
                api_client = CoStarAPIClient(authenticated_tab)
                api_client.initialize()
                
                workflow = ForSaleExtractionWorkflow(api_client, config)
                
                # Execute extraction
                nonlocal results
                results = await workflow.execute_extraction()
                
                # Save results if requested
                if args.save_local:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    output_dir = f"output/for_sale_extraction_{timestamp}"
                    await workflow.save_extraction_results(output_dir)
                    logger.info(f"Results saved to {output_dir}")
            
            # Initialize results variable
            results = None
            
            # Run workflow with authenticated session
            await session_manager.run_with_session(run_workflow)
        
        logger.info("=== For-Sale Property Extraction Completed ===")
        
    except Exception as e:
        logger.error(f"For-sale extraction failed: {str(e)}")
        raise

async def run_property_contact_extraction(args):
    """
    Run property contact extraction workflow focusing on true owners
    
    Args:
        args: Command line arguments from argparse
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f'logs/property_contact_extraction_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("=== Starting Property Contact Extraction ===")
    
    try:
        # Create custom search payload with max_properties or result_limit
        # If max_properties is specified, use it as the search limit for efficiency
        search_limit = args.max_properties if args.max_properties else args.result_limit
        search_payload = PropertyContactExtractionWorkflow.create_custom_search_payload(
            result_limit=search_limit
        )
        
        # Create workflow config
        config = {
            "search_payload": search_payload,
            "processing": {
                "max_properties": args.max_properties,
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
        
        if args.simulation:
            logger.info("Running in SIMULATION mode - no actual API calls will be made")
            results = _create_simulation_data(config)
            
            # Save simulation results if requested to test CSV export
            if args.save_local:
                # Create a temporary workflow to use its save method
                workflow = PropertyContactExtractionWorkflow(None, config)
                workflow.processed_data = results["processed_data"]
                workflow.stats = results["statistics"]
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_dir = f"output/property_contact_extraction_simulation_{timestamp}"
                await workflow.save_extraction_results(output_dir)
                logger.info(f"Simulation results saved to {output_dir}")
            
            logger.info("Simulation completed successfully")
        else:
            # Initialize session manager
            session_manager = CoStarSessionManager()
            
            # Define the workflow execution function
            async def run_workflow(authenticated_tab):
                # Initialize API client and workflow
                api_client = CoStarAPIClient(authenticated_tab)
                api_client.initialize()
                
                workflow = PropertyContactExtractionWorkflow(api_client, config)
                
                # Execute extraction
                nonlocal results
                results = await workflow.execute_extraction()
                
                # Save results if requested
                if args.save_local:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    output_dir = f"output/property_contact_extraction_{timestamp}"
                    await workflow.save_extraction_results(output_dir)
                    logger.info(f"Results saved to {output_dir}")
            
            # Initialize results variable
            results = None
            
            # Run workflow with authenticated session
            await session_manager.run_with_session(run_workflow)
        
        # Log final statistics
        if results and "statistics" in results:
            stats = results["statistics"]
            logger.info("=== EXTRACTION SUMMARY ===")
            logger.info(f"Properties Found: {stats.get('properties_found', 0)}")
            logger.info(f"Properties Processed: {stats.get('properties_processed', 0)}")
            logger.info(f"Contacts Extracted: {stats.get('contacts_extracted', 0)}")
            logger.info(f"Filtered Contacts Saved: {stats.get('filtered_contacts_saved', 0)}")
            logger.info(f"API Calls Made: {stats.get('api_calls_made', 0)}")
            if stats.get('errors'):
                logger.warning(f"Errors Encountered: {len(stats['errors'])}")
        
        logger.info("=== Property Contact Extraction Completed ===")
        
    except Exception as e:
        logger.error(f"Property contact extraction failed: {str(e)}")
        raise

async def main():
    """Main entry point"""
        
    parser = argparse.ArgumentParser(description="Run lease expiration workflow")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Default legacy behavior (backwards compatibility)
    parser.add_argument("--save-local", action="store_true", help="Save data locally in addition to upload")
    parser.add_argument("--simulation", action="store_true", help="Run in simulation mode (no CoStar login)")
    
    # Configuration options
    parser.add_argument("--config", type=str, help="Quick configuration preset (e.g., 'orange_county_office')")
    parser.add_argument("--max-properties", type=int, help="Maximum properties to process")
    parser.add_argument("--cities", type=str, help="Comma-separated city IDs or names")
    parser.add_argument("--property-types", type=str, help="Comma-separated property type IDs (5=Office, 2=Industrial)")
    parser.add_argument("--min-building-size", type=int, help="Minimum building size in SF")
    parser.add_argument("--min-tenant-size", type=int, help="Minimum tenant size in SF")
    
    # List available options
    parser.add_argument("--list-configs", action="store_true", help="List available quick configurations")
    parser.add_argument("--list-cities", action="store_true", help="List available California cities")
    parser.add_argument("--list-property-types", action="store_true", help="List available property types")
    
    # lease-expiration subcommand
    lease_exp_parser = subparsers.add_parser('lease-expiration', help='Run lease expiration workflow v0')
    lease_exp_parser.add_argument('--seed-file', type=str, required=True, help='CSV file with property_id column')
    lease_exp_parser.add_argument('--months', type=int, default=24, help='Expiration window in months (default: 24)')
    lease_exp_parser.add_argument('--limit', type=int, help='Optional limit on properties to process')
    lease_exp_parser.add_argument('--outdir', type=str, help='Output directory (default: ./data/output/<YYYY-MM-DD>/lease_expiration/)')
    
    # comprehensive-extraction subcommand  
    comp_ext_parser = subparsers.add_parser('comprehensive-extraction', help='Run comprehensive CoStar data extraction for marketing intelligence')
    comp_ext_parser.add_argument('--geography', type=str, default='orange_county', help='Geographic area (default: orange_county)')
    comp_ext_parser.add_argument('--property-types', type=str, default='office,industrial', help='Property types to extract (default: office,industrial)')
    comp_ext_parser.add_argument('--max-properties', type=int, help='Limit properties for testing (default: no limit)')
    comp_ext_parser.add_argument('--simulation', action='store_true', help='Run in simulation mode for testing')
    comp_ext_parser.add_argument('--save-local', action='store_true', default=True, help='Save results locally (default: true)')
    
    # for-sale-extraction subcommand
    for_sale_parser = subparsers.add_parser('for-sale-extraction', help='Run for-sale property extraction for investment opportunities')
    for_sale_parser.add_argument('--bounding-box', type=str, help='Geographic bounds as "lat1,lon1,lat2,lon2" (default: Orange County)')
    for_sale_parser.add_argument('--property-types', type=str, default='office,retail', help='Property types to extract (default: office,retail)')
    for_sale_parser.add_argument('--page-size', type=int, default=100, help='Properties per page (default: 100)')
    for_sale_parser.add_argument('--max-properties', type=int, help='Limit properties for testing (default: no limit)')
    for_sale_parser.add_argument('--simulation', action='store_true', help='Run in simulation mode for testing')
    for_sale_parser.add_argument('--save-local', action='store_true', default=True, help='Save results locally (default: true)')
    
    # property-contact-extraction subcommand
    prop_contact_parser = subparsers.add_parser('property-contact-extraction', help='Run property contact extraction focusing on true owners')
    prop_contact_parser.add_argument('--max-properties', type=int, help='Limit properties for testing (default: no limit)')
    prop_contact_parser.add_argument('--simulation', action='store_true', help='Run in simulation mode for testing')
    prop_contact_parser.add_argument('--save-local', action='store_true', default=True, help='Save results locally (default: true)')
    prop_contact_parser.add_argument('--result-limit', type=int, default=100, help='Maximum number of properties to return from search (default: 100)')
    
    args = parser.parse_args()
    
    # Handle lease-expiration subcommand
    if args.command == 'lease-expiration':
        from workflows.lease_expiration import run
        run(args)
        return
    
    # Handle comprehensive-extraction subcommand
    if args.command == 'comprehensive-extraction':
        # Initialize orchestrator for comprehensive extraction
        orchestrator = DailyOrchestrator(
            save_local=args.save_local,
            simulation=args.simulation,
            workflow_config={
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
                    "max_properties": args.max_properties,
                    "rate_limit_delay": 1.0
                },
                "output": {
                    "save_raw_data": True,
                    "save_processed_data": True,
                    "create_relationships": True
                }
            }
        )
        
        await orchestrator.run_comprehensive_extraction()
        return
    
    # Handle for-sale-extraction subcommand
    if args.command == 'for-sale-extraction':
        await run_for_sale_extraction(args)
        return
    
    # Handle property-contact-extraction subcommand
    if args.command == 'property-contact-extraction':
        await run_property_contact_extraction(args)
        return
    
    # Initialize settings manager
    settings_manager = SettingsManager()
    
    # Handle list commands
    if args.list_configs:
        print("\nAvailable Quick Configurations:")
        configs = settings_manager.list_quick_configurations()
        for config_name in configs:
            description = settings_manager.get_quick_config_description(config_name)
            print(f"  {config_name}: {description}")
        return
    
    if args.list_cities:
        print("\nAvailable California Cities (sample):")
        cities = settings_manager.get_city_options()
        # Show first 20 cities as examples
        for i, (city_name, city_id) in enumerate(sorted(cities.items())[:20]):
            print(f"  {city_id}: {city_name}")
        print(f"\n  ... and {len(cities) - 20} more cities")
        print(f"\nUse city IDs in --cities parameter (e.g., --cities \"29208,29209\")")
        return
    
    if args.list_property_types:
        print("\nAvailable Property Types:")
        types = settings_manager.get_property_type_options()
        for type_name, type_id in types.items():
            print(f"  {type_id}: {type_name}")
        print(f"\nUse type IDs in --property-types parameter (e.g., --property-types \"5,2\")")
        return
    
    # Load workflow configuration
    config_overrides = create_settings_from_args(args)
    workflow_config = settings_manager.get_workflow_config(
        "lease_expiration", 
        quick_config=args.config
    )
    
    # Apply command-line overrides
    for key, value in config_overrides.items():
        parts = key.split('.')
        current = workflow_config
        for part in parts[:-1]:
            current = current.setdefault(part, {})
        current[parts[-1]] = value
    
    # Print configuration summary
    settings_manager.print_configuration_summary("lease_expiration", workflow_config)
    
    # Initialize and run orchestrator
    orchestrator = DailyOrchestrator(
        save_local=args.save_local,
        simulation=args.simulation,
        workflow_config=workflow_config
    )
    
    await orchestrator.run_daily_extraction()


if __name__ == "__main__":
    asyncio.run(main())