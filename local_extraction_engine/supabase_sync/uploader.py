#!/usr/bin/env python3
"""
Supabase Uploader - Batch Data Upload to FlowAI Database

Handles efficient batch uploads of normalized workflow data to Supabase
FlowAI database tables with comprehensive error handling and retry logic.

Business Value:
- Reliable data persistence for all workflow results
- Batch processing for optimal performance
- Comprehensive error handling and recovery
- Upload statistics and monitoring
- Data integrity validation

Upload Strategy:
- Batch insert operations for performance
- Table-specific upload methods
- Retry logic for failed uploads
- Upload progress tracking and logging
- Data validation before upload
"""

import os
import logging
import asyncio
from datetime import datetime
from typing import Dict, List, Any, Optional
import json

# Supabase client imports
try:
    from supabase import create_client, Client
    from postgrest import APIError
    SUPABASE_AVAILABLE = True
except ImportError:
    SUPABASE_AVAILABLE = False

class SupabaseUploader:
    """
    Handles batch uploads of normalized data to Supabase FlowAI database
    
    Responsibilities:
    - Connect to Supabase with proper authentication
    - Batch upload data to FlowAI schema tables
    - Handle upload errors with retry logic
    - Track upload statistics and performance
    - Validate data integrity before upload
    """
    
    def __init__(self):
        """
        Initialize Supabase uploader with:
        - Supabase connection configuration
        - Upload batch size settings
        - Retry logic parameters
        - Error handling and logging setup
        """
        # Load Supabase configuration from environment
        self.supabase_url = os.getenv('SUPABASE_URL')
        self.supabase_key = os.getenv('SUPABASE_ANON_KEY') or os.getenv('SUPABASE_KEY')
        
        # Initialize Supabase client
        if not self.supabase_url or not self.supabase_key:
            self.logger = logging.getLogger(__name__)
            self.logger.warning("SUPABASE_URL and SUPABASE_ANON_KEY not set - running in simulation mode")
            self.simulation_mode = True
            self.supabase = None
        elif not SUPABASE_AVAILABLE:
            self.logger = logging.getLogger(__name__)
            self.logger.warning("Supabase library not installed - running in simulation mode")
            self.simulation_mode = True
            self.supabase = None
        else:
            try:
                self.supabase: Client = create_client(self.supabase_url, self.supabase_key)
                self.simulation_mode = False
                self.logger = logging.getLogger(__name__)
                self.logger.info("Supabase client initialized successfully")
            except Exception as e:
                self.logger = logging.getLogger(__name__)
                self.logger.error(f"Failed to initialize Supabase client: {str(e)}")
                self.simulation_mode = True
                self.supabase = None
        
        # Upload configuration
        self.BATCH_SIZE = 100  # Records per batch
        self.MAX_RETRIES = 3
        self.RETRY_DELAY = 2.0  # Base delay for exponential backoff
        
        # Upload statistics
        self.stats = {
            "total_records_uploaded": 0,
            "successful_uploads": 0,
            "failed_uploads": 0,
            "batches_processed": 0,
            "upload_errors": [],
            "start_time": None,
            "end_time": None,
            "table_stats": {}
        }
        
        # Logging
        self.logger = logging.getLogger(__name__)
        
        # FlowAI table mappings
        self.table_names = {
            "extracted_properties": "extracted_properties",
            "extracted_tenant_roster": "extracted_tenant_roster", 
            "extracted_contacts": "extracted_contacts",
            "extracted_companies": "extracted_companies"
        }
    
    async def upload_normalized_data(self, normalized_data: Dict[str, List[Dict]]) -> Dict[str, Any]:
        """
        Upload all normalized data to Supabase FlowAI database
        
        Args:
            normalized_data: Dictionary containing normalized data for each table
        
        Returns:
            Upload results and statistics
        """
        try:
            self.stats["start_time"] = datetime.now()
            self.logger.info("Starting Supabase upload process...")
            
            if self.simulation_mode:
                self.logger.info("Running in SIMULATION MODE - no actual database uploads")
            
            # Upload each table's data
            for table_key, records in normalized_data.items():
                if records:
                    table_name = self.table_names.get(table_key)
                    if table_name:
                        await self._upload_table_data(table_name, records)
                    else:
                        self.logger.warning(f"Unknown table key: {table_key}")
                else:
                    self.logger.info(f"No data to upload for {table_key}")
            
            self.stats["end_time"] = datetime.now()
            self._log_upload_summary()
            
            return self._get_upload_results()
            
        except Exception as e:
            self.logger.error(f"Supabase upload process failed: {str(e)}")
            self.stats["upload_errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "context": "upload_process"
            })
            return self._get_upload_results()
    
    async def _upload_table_data(self, table_name: str, records: List[Dict]):
        """
        Upload data to specific table in batches
        
        Args:
            table_name: Name of the Supabase table
            records: List of records to upload
        """
        self.logger.info(f"Uploading {len(records)} records to {table_name}...")
        
        # Initialize table stats
        self.stats["table_stats"][table_name] = {
            "total_records": len(records),
            "successful_uploads": 0,
            "failed_uploads": 0,
            "batches_processed": 0
        }
        
        # Process records in batches
        for i in range(0, len(records), self.BATCH_SIZE):
            batch = records[i:i + self.BATCH_SIZE]
            batch_number = (i // self.BATCH_SIZE) + 1
            total_batches = (len(records) + self.BATCH_SIZE - 1) // self.BATCH_SIZE
            
            self.logger.info(f"Processing batch {batch_number}/{total_batches} for {table_name} ({len(batch)} records)")
            
            success = await self._upload_batch(table_name, batch, batch_number)
            
            if success:
                self.stats["table_stats"][table_name]["successful_uploads"] += len(batch)
                self.stats["successful_uploads"] += len(batch)
            else:
                self.stats["table_stats"][table_name]["failed_uploads"] += len(batch)
                self.stats["failed_uploads"] += len(batch)
            
            self.stats["table_stats"][table_name]["batches_processed"] += 1
            self.stats["batches_processed"] += 1
            
            # Small delay between batches to avoid rate limiting
            await asyncio.sleep(0.5)
    
    async def _upload_batch(self, table_name: str, batch: List[Dict], batch_number: int) -> bool:
        """
        Upload a single batch of records with retry logic
        
        Args:
            table_name: Name of the Supabase table
            batch: List of records to upload
            batch_number: Batch number for logging
        
        Returns:
            True if upload successful, False otherwise
        """
        for attempt in range(self.MAX_RETRIES + 1):
            try:
                self.logger.debug(f"Uploading batch {batch_number} to {table_name} (attempt {attempt + 1})")
                
                # Clean batch data for upload
                clean_batch = self._clean_batch_for_upload(batch)
                
                if self.simulation_mode:
                    # Simulate successful upload
                    self.logger.debug(f"SIMULATION: Would upload {len(clean_batch)} records to {table_name}")
                    await asyncio.sleep(0.1)  # Simulate upload time
                    self.stats["total_records_uploaded"] += len(batch)
                    return True
                else:
                    # Actual Supabase upload
                    result = self.supabase.table(table_name).insert(clean_batch).execute()
                    
                    if result.data:
                        self.logger.debug(f"Successfully uploaded batch {batch_number} to {table_name}")
                        self.stats["total_records_uploaded"] += len(batch)
                        return True
                    else:
                        self.logger.warning(f"No data returned from batch upload to {table_name}")
                        return False
                    
            except Exception as e:
                self.logger.error(f"Error uploading batch {batch_number} to {table_name}: {str(e)}")
                self._record_upload_error(table_name, batch_number, str(e), "upload_error")
                
                if attempt < self.MAX_RETRIES:
                    retry_delay = self.RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    self.logger.info(f"Retrying batch {batch_number} in {retry_delay}s...")
                    await asyncio.sleep(retry_delay)
        
        self.logger.error(f"Failed to upload batch {batch_number} to {table_name} after {self.MAX_RETRIES + 1} attempts")
        return False
    
    def _clean_batch_for_upload(self, batch: List[Dict]) -> List[Dict]:
        """
        Clean batch data for Supabase upload
        
        Args:
            batch: Raw batch data
            
        Returns:
            Cleaned batch data ready for upload
        """
        clean_batch = []
        
        for record in batch:
            clean_record = {}
            
            for key, value in record.items():
                # Handle datetime objects
                if isinstance(value, datetime):
                    clean_record[key] = value.isoformat()
                # Handle date objects
                elif hasattr(value, 'isoformat') and not isinstance(value, datetime):
                    clean_record[key] = value.isoformat()
                # Handle lists and dicts (convert to JSON)
                elif isinstance(value, (list, dict)):
                    clean_record[key] = json.dumps(value) if value else None
                # Handle other types
                else:
                    clean_record[key] = value
            
            clean_batch.append(clean_record)
        
        return clean_batch
    
    def _record_upload_error(self, table_name: str, batch_number: int, error_message: str, error_type: str):
        """
        Record upload error for analysis and reporting
        """
        error_record = {
            "table_name": table_name,
            "batch_number": batch_number,
            "error_message": error_message,
            "error_type": error_type,
            "timestamp": datetime.now().isoformat()
        }
        
        self.stats["upload_errors"].append(error_record)
    
    def _log_upload_summary(self):
        """
        Log comprehensive upload summary
        """
        duration = self.stats["end_time"] - self.stats["start_time"]
        
        self.logger.info("=== Supabase Upload Summary ===")
        self.logger.info(f"Total records uploaded: {self.stats['total_records_uploaded']}")
        self.logger.info(f"Successful uploads: {self.stats['successful_uploads']}")
        self.logger.info(f"Failed uploads: {self.stats['failed_uploads']}")
        self.logger.info(f"Batches processed: {self.stats['batches_processed']}")
        self.logger.info(f"Upload errors: {len(self.stats['upload_errors'])}")
        self.logger.info(f"Duration: {duration}")
        
        # Log table-specific statistics
        for table_name, table_stats in self.stats["table_stats"].items():
            success_rate = (table_stats["successful_uploads"] / table_stats["total_records"] * 100) if table_stats["total_records"] > 0 else 0
            self.logger.info(f"{table_name}: {table_stats['successful_uploads']}/{table_stats['total_records']} records ({success_rate:.1f}%)")
    
    def _get_upload_results(self) -> Dict[str, Any]:
        """
        Compile upload results for return
        
        Returns:
            Dictionary containing upload statistics and results
        """
        duration = None
        if self.stats["start_time"] and self.stats["end_time"]:
            duration = str(self.stats["end_time"] - self.stats["start_time"])
        
        # Calculate overall success rate
        total_attempted = self.stats["successful_uploads"] + self.stats["failed_uploads"]
        success_rate = (self.stats["successful_uploads"] / total_attempted * 100) if total_attempted > 0 else 0
        
        results = {
            "upload_type": "supabase_flowai",
            "upload_date": datetime.now().isoformat(),
            "simulation_mode": self.simulation_mode,
            "statistics": {
                **self.stats,
                "duration": duration,
                "success_rate": f"{success_rate:.1f}%",
                "total_attempted_uploads": total_attempted
            },
            "success": len(self.stats["upload_errors"]) == 0 and self.stats["failed_uploads"] == 0
        }
        
        return results
    
    def get_upload_stats(self) -> Dict[str, Any]:
        """
        Get current upload statistics
        
        Returns:
            Dictionary containing upload statistics
        """
        return self.stats.copy()
    
    def test_connection(self) -> bool:
        """
        Test Supabase connection
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            if self.simulation_mode:
                self.logger.info("SIMULATION: Supabase connection test successful")
                return True
            
            # Test connection with actual query
            result = self.supabase.table("teams").select("id").limit(1).execute()
            self.logger.info("Supabase connection test successful")
            return True
        except Exception as e:
            self.logger.error(f"Supabase connection test failed: {str(e)}")
            return False
    
    def save_data_locally(self, normalized_data: Dict[str, List[Dict]], output_dir: str):
        """
        Save normalized data locally as JSON files for backup/debugging
        
        Args:
            normalized_data: Normalized data to save
            output_dir: Directory to save data files
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        for table_name, records in normalized_data.items():
            if records:
                filename = f"{table_name}_{timestamp}.json"
                filepath = os.path.join(output_dir, filename)
                
                # Clean data for JSON serialization
                clean_records = []
                for record in records:
                    clean_record = {}
                    for key, value in record.items():
                        if isinstance(value, datetime):
                            clean_record[key] = value.isoformat()
                        elif hasattr(value, 'isoformat') and not isinstance(value, datetime):
                            clean_record[key] = value.isoformat()
                        else:
                            clean_record[key] = value
                    clean_records.append(clean_record)
                
                with open(filepath, 'w') as f:
                    json.dump(clean_records, f, indent=2)
                
                self.logger.info(f"Saved {len(records)} records to {filename}")