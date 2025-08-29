#!/usr/bin/env python3
"""
Settings Manager - Flexible Workflow Configuration

Provides centralized configuration management for all workflows with
easy-to-use settings files and command-line overrides.

Features:
- JSON-based configuration files
- Quick configuration presets
- Command-line parameter overrides
- Environment variable integration
- Validation and defaults
- Dynamic configuration reloading
"""

import json
import os
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from pathlib import Path

class SettingsManager:
    """
    Manages workflow configuration from multiple sources
    
    Configuration Priority (highest to lowest):
    1. Command-line arguments
    2. Environment variables
    3. Settings file (settings.json)
    4. Default values
    """
    
    def __init__(self, settings_file="settings.json"):
        """
        Initialize settings manager
        
        Args:
            settings_file: Path to JSON settings file
        """
        self.logger = logging.getLogger(__name__)
        self.settings_file = Path(settings_file)
        self.settings = {}
        
        # Load settings from file
        self._load_settings()
        
        # Apply environment overrides
        self._apply_environment_overrides()
    
    def _load_settings(self):
        """Load settings from JSON file"""
        try:
            if self.settings_file.exists():
                with open(self.settings_file, 'r') as f:
                    self.settings = json.load(f)
                self.logger.info(f"Settings loaded from {self.settings_file}")
            else:
                self.logger.warning(f"Settings file not found: {self.settings_file}")
                self.settings = self._get_default_settings()
        except Exception as e:
            self.logger.error(f"Failed to load settings: {str(e)}")
            self.settings = self._get_default_settings()
    
    def _get_default_settings(self):
        """Return default settings if file doesn't exist"""
        return {
            "workflow_settings": {
                "lease_expiration": {
                    "max_properties_to_process": 100,
                    "space_uses": [1]  # Office
                }
            }
        }
    
    def _apply_environment_overrides(self):
        """Apply environment variable overrides"""
        # Override max properties if set in environment
        max_properties = os.getenv('MAX_PROPERTIES')
        if max_properties:
            self.settings.setdefault("workflow_settings", {}).setdefault("lease_expiration", {})["max_properties_to_process"] = int(max_properties)
    
    def get_workflow_config(self, workflow_name: str, quick_config: Optional[str] = None) -> Dict[str, Any]:
        """
        Get configuration for specific workflow
        
        Args:
            workflow_name: Name of workflow (e.g., 'lease_expiration')
            quick_config: Quick configuration preset name
            
        Returns:
            Complete configuration dictionary for the workflow
        """
        # Start with base workflow settings
        base_config = self.settings.get("workflow_settings", {}).get(workflow_name, {})
        
        # Apply quick configuration if specified
        if quick_config:
            quick_configs = self.settings.get("quick_configurations", {})
            if quick_config in quick_configs:
                self.logger.info(f"Applying quick configuration: {quick_config}")
                quick_settings = quick_configs[quick_config]
                
                # Merge quick config into base config
                base_config = self._merge_configs(base_config, quick_settings)
            else:
                self.logger.warning(f"Quick configuration not found: {quick_config}")
                available = list(quick_configs.keys())
                self.logger.info(f"Available quick configurations: {available}")
        
        # Process date ranges
        config = self._process_date_ranges(base_config)
        
        # Validate configuration
        self._validate_config(config, workflow_name)
        
        return config
    
    def _merge_configs(self, base_config: Dict, override_config: Dict) -> Dict:
        """Merge override configuration into base configuration"""
        merged = base_config.copy()
        
        for key, value in override_config.items():
            if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
                # Recursively merge dictionaries
                merged[key] = self._merge_configs(merged[key], value)
            else:
                # Direct override
                merged[key] = value
        
        return merged
    
    def _process_date_ranges(self, config: Dict) -> Dict:
        """Process lease expiration window settings into actual dates"""
        lease_window = config.get("lease_expiration_window", {})
        
        if lease_window:
            start_months = lease_window.get("start_months_from_now", 0)
            end_months = lease_window.get("end_months_from_now", 12)
            
            start_date = datetime.now() + timedelta(days=start_months * 30)
            end_date = datetime.now() + timedelta(days=end_months * 30)
            
            config["expiration_start_date"] = start_date.strftime("%Y-%m-%d")
            config["expiration_end_date"] = end_date.strftime("%Y-%m-%d")
        
        return config
    
    def _validate_config(self, config: Dict, workflow_name: str):
        """Validate configuration parameters"""
        if workflow_name == "lease_expiration":
            # Validate property types
            property_types = config.get("property_filters", {}).get("property_types", [])
            valid_types = [1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 31]
            
            for pt in property_types:
                if pt not in valid_types:
                    self.logger.warning(f"Invalid property type: {pt}. Valid types: {valid_types}")
            
            # Validate building size
            min_size = config.get("property_filters", {}).get("min_building_size", 0)
            if min_size < 1000:
                self.logger.warning("Minimum building size is very small - may return too many results")
    
    def get_api_settings(self) -> Dict[str, Any]:
        """Get API-related settings"""
        return self.settings.get("api_settings", {})
    
    def get_database_settings(self) -> Dict[str, Any]:
        """Get database upload settings"""
        return self.settings.get("database_settings", {})
    
    def get_logging_settings(self) -> Dict[str, Any]:
        """Get logging configuration"""
        return self.settings.get("logging_settings", {})
    
    def list_quick_configurations(self) -> List[str]:
        """List available quick configuration presets"""
        return list(self.settings.get("quick_configurations", {}).keys())
    
    def get_quick_config_description(self, config_name: str) -> str:
        """Get description of a quick configuration"""
        quick_configs = self.settings.get("quick_configurations", {})
        config = quick_configs.get(config_name, {})
        return config.get("description", "No description available")
    
    def save_settings(self, new_settings: Dict[str, Any]):
        """Save updated settings to file"""
        try:
            self.settings = new_settings
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
            self.logger.info(f"Settings saved to {self.settings_file}")
        except Exception as e:
            self.logger.error(f"Failed to save settings: {str(e)}")
    
    def update_workflow_setting(self, workflow_name: str, setting_path: str, value: Any):
        """
        Update a specific workflow setting
        
        Args:
            workflow_name: Name of workflow
            setting_path: Dot-separated path to setting (e.g., "extraction_limits.max_properties_to_process")
            value: New value to set
        """
        try:
            # Navigate to the workflow settings
            workflow_settings = self.settings.setdefault("workflow_settings", {}).setdefault(workflow_name, {})
            
            # Parse the setting path
            path_parts = setting_path.split('.')
            current = workflow_settings
            
            # Navigate to the parent of the target setting
            for part in path_parts[:-1]:
                current = current.setdefault(part, {})
            
            # Set the value
            current[path_parts[-1]] = value
            
            self.logger.info(f"Updated {workflow_name}.{setting_path} = {value}")
            
        except Exception as e:
            self.logger.error(f"Failed to update setting {setting_path}: {str(e)}")
    
    def create_custom_config(self, name: str, description: str, **kwargs):
        """
        Create a new quick configuration
        
        Args:
            name: Configuration name
            description: Description of the configuration
            **kwargs: Configuration parameters
        """
        quick_configs = self.settings.setdefault("quick_configurations", {})
        quick_configs[name] = {
            "description": description,
            **kwargs
        }
        
        self.logger.info(f"Created custom configuration: {name}")
    
    def get_city_options(self) -> Dict[str, int]:
        """
        Get available city options from cities.json
        
        Returns:
            Dictionary mapping city names to city IDs
        """
        try:
            cities_file = Path(__file__).parent.parent / "docs" / "cities.json"
            if cities_file.exists():
                with open(cities_file, 'r') as f:
                    cities_data = json.load(f)
                
                # Extract city name to ID mapping
                city_map = {}
                for city in cities_data.get("Items", []):
                    city_name = city.get("Name", "")
                    city_id = city.get("CityId")
                    if city_name and city_id and ", CA" in city_name:  # Focus on California cities
                        clean_name = city_name.replace(", CA", "")
                        city_map[clean_name] = city_id
                
                return city_map
            else:
                self.logger.warning("cities.json file not found")
                return {}
                
        except Exception as e:
            self.logger.error(f"Failed to load city options: {str(e)}")
            return {}
    
    def get_property_type_options(self) -> Dict[str, int]:
        """Get available property type options"""
        return {
            "Hospitality": 1,
            "Industrial": 2, 
            "Land": 3,
            "Office": 5,
            "Retail": 6,
            "Flex": 7,
            "Apartment": 8,
            "Health Care": 10,
            "Self Storage": 11,
            "Seniors Housing": 12,
            "Sports & Entertainment": 15,
            "Homes": 16,
            "Data Center": 31
        }
    
    def print_configuration_summary(self, workflow_name: str, config: Dict[str, Any]):
        """Print a human-readable configuration summary"""
        print("\n" + "="*60)
        print(f"WORKFLOW CONFIGURATION: {workflow_name.upper()}")
        print("="*60)
        
        # Geographic filters
        geo_filters = config.get("geographic_filters", {})
        if geo_filters:
            print(f"[LOCATION] GEOGRAPHIC SCOPE:")
            if geo_filters.get("city_names"):
                print(f"   Cities: {', '.join(geo_filters['city_names'])}")
            if geo_filters.get("markets"):
                print(f"   Markets: {geo_filters['markets']}")
            if geo_filters.get("states"):
                print(f"   States: {', '.join(geo_filters['states'])}")
        
        # Property filters
        prop_filters = config.get("property_filters", {})
        if prop_filters:
            print(f"\n[PROPERTY] BUILDING FILTERS:")
            if prop_filters.get("property_type_names"):
                print(f"   Property Types: {', '.join(prop_filters['property_type_names'])}")
            if prop_filters.get("min_building_size"):
                print(f"   Minimum Building Size: {prop_filters['min_building_size']:,} SF")
            if prop_filters.get("building_classes"):
                print(f"   Building Classes: {', '.join(prop_filters['building_classes'])}")
        
        # Extraction limits
        limits = config.get("extraction_limits", {})
        if limits:
            print(f"\n[LIMITS] EXTRACTION LIMITS:")
            print(f"   Max Properties: {limits.get('max_properties_to_process', 'Unlimited')}")
            print(f"   Max Tenants per Property: {limits.get('max_tenants_per_property', 'Unlimited')}")
        
        # Lease window
        if config.get("expiration_start_date") and config.get("expiration_end_date"):
            print(f"\n[DATES] LEASE EXPIRATION WINDOW:")
            print(f"   From: {config['expiration_start_date']}")
            print(f"   To: {config['expiration_end_date']}")
        
        print("="*60 + "\n")


def load_workflow_config(workflow_name: str = "lease_expiration", 
                        quick_config: Optional[str] = None,
                        **overrides) -> Dict[str, Any]:
    """
    Convenience function to load workflow configuration
    
    Args:
        workflow_name: Name of the workflow
        quick_config: Quick configuration preset to apply
        **overrides: Additional configuration overrides
    
    Returns:
        Complete workflow configuration
    """
    settings_manager = SettingsManager()
    config = settings_manager.get_workflow_config(workflow_name, quick_config)
    
    # Apply any direct overrides
    for key, value in overrides.items():
        if '.' in key:
            # Handle nested keys like "extraction_limits.max_properties_to_process"
            parts = key.split('.')
            current = config
            for part in parts[:-1]:
                current = current.setdefault(part, {})
            current[parts[-1]] = value
        else:
            config[key] = value
    
    return config


def create_settings_from_args(args) -> Dict[str, Any]:
    """
    Create configuration from command-line arguments
    
    Args:
        args: Parsed command-line arguments
        
    Returns:
        Configuration dictionary based on command-line inputs
    """
    config_overrides = {}
    
    # Map common command-line arguments to configuration
    if hasattr(args, 'max_properties') and args.max_properties:
        config_overrides["extraction_limits.max_properties_to_process"] = args.max_properties
    
    if hasattr(args, 'cities') and args.cities:
        # Parse city list from command line
        city_list = [c.strip() for c in args.cities.split(',')]
        
        # Try to convert to city IDs if they're numeric
        city_ids = []
        for city in city_list:
            if city.isdigit():
                city_ids.append(int(city))
            else:
                # TODO: Look up city name in cities.json
                pass
        
        if city_ids:
            config_overrides["geographic_filters.cities"] = city_ids
    
    if hasattr(args, 'property_types') and args.property_types:
        # Parse property type list
        type_list = [int(t.strip()) for t in args.property_types.split(',') if t.strip().isdigit()]
        if type_list:
            config_overrides["property_filters.property_types"] = type_list
    
    if hasattr(args, 'min_building_size') and args.min_building_size:
        config_overrides["property_filters.min_building_size"] = args.min_building_size
    
    if hasattr(args, 'min_tenant_size') and args.min_tenant_size:
        config_overrides["tenant_filters.min_tenant_size"] = args.min_tenant_size
    
    return config_overrides