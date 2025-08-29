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
from datetime import datetime
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

# Import core modules
from core.session_manager import CoStarSessionManager
from core.costar_client import CoStarAPIClient
from workflows.lease_expiration import LeaseExpirationWorkflow
from data_processors.normalizer import DataNormalizer
from supabase_sync.uploader import SupabaseUploader
from config.settings_manager import SettingsManager, create_settings_from_args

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
        try:
            self.execution_stats["start_time"] = datetime.now()
            self.logger.info("=== Starting Daily Lease Expiration Workflow ===")
            
            # Initialize basic components
            self.normalizer = DataNormalizer()
            self.uploader = SupabaseUploader()
            
            if self.simulation:
                # Run in simulation mode
                workflow_results = await self._execute_simulation_workflow()
            else:
                # Run with real CoStar session
                self.session_manager = CoStarSessionManager()
                workflow_results = await self.session_manager.run_with_session(self._execute_authenticated_workflow)
            
            if not workflow_results:
                raise Exception("Workflow execution failed - no results returned")
            
            self.execution_stats["workflow_results"] = workflow_results
            
            # Step 3: Normalize data for FlowAI schema
            normalized_data = await self._normalize_data(workflow_results)
            if not normalized_data or not any(normalized_data.values()):
                raise Exception("Data normalization failed - no normalized data produced")
            
            self.execution_stats["normalized_data"] = normalized_data
            
            # Step 4: Upload to Supabase
            upload_results = await self._upload_data(normalized_data)
            self.execution_stats["upload_results"] = upload_results
            
            # Step 5: Save locally if requested
            if self.save_local:
                await self._save_data_locally(workflow_results, normalized_data)
            
            # Step 6: Generate summary report
            self._generate_daily_report()
            
            self.execution_stats["success"] = True
            self.execution_stats["end_time"] = datetime.now()
            
            self.logger.info("=== Daily Lease Expiration Workflow Completed Successfully ===")
            
        except Exception as e:
            self.logger.error(f"Daily workflow failed: {str(e)}")
            self.execution_stats["errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "context": "main_workflow"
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
            
            # Initialize and run workflow
            self.workflow = LeaseExpirationWorkflow(self.api_client, self.workflow_config)
            workflow_results = await self.workflow.execute_search()
            
            return workflow_results
            
        except Exception as e:
            self.logger.error(f"Authenticated workflow execution failed: {str(e)}")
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
    


async def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Run lease expiration workflow")
    
    # Basic execution options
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
    
    args = parser.parse_args()
    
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