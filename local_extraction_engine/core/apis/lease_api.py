#!/usr/bin/env python3
"""
Lease API - CoStar Lease Deal and Expiration Endpoints

Provides all lease-related API functionality for CoStar data extraction:
- Lease deal searches with expiration filters
- Individual lease deal details
- Lease comparison data
- Tenant lease history

Business Value:
- Direct access to lease expiration data for tenant rep opportunities  
- Comprehensive lease deal intelligence for market analysis
- Historical lease data for trend analysis and forecasting
"""

import logging
import json
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta

class LeaseAPI:
    """
    Lease-specific API methods for CoStar data extraction
    
    Endpoints:
    - /pds/leasedeal/search - Search lease deals with filters
    - /pds/leasedeal/details - Get detailed lease information
    - /pds/leasedeal/comps - Get comparable lease deals
    """
    
    def __init__(self, client):
        """
        Initialize with base CoStar API client
        
        Args:
            client: Authenticated CoStarAPIClient instance
        """
        self.client = client
        self.logger = logging.getLogger(__name__)
    
    async def search_lease_comps(self, search_criteria: Dict) -> Optional[Dict]:
        """
        Search for lease deals with expiring leases
        
        Args:
            search_criteria: Lease deal search parameters with structure:
            {
                "Lease": {
                    "LeaseDeal": {
                        "ExcludeSuppressedLeaseComp": true,
                        "SpaceUses": [1],  # Office
                        "LeaseExpirationDate": {
                            "Minimum": "2025/08/27",
                            "Maximum": "2027/08/27"
                        }
                    }
                },
                "BoundingBox": {...},
                "Geography": {...}
            }
        
        Returns:
            {
                "LeaseDealCount": 266,
                "PropertyCount": 145,
                "Items": [
                    {
                        "LeaseDealIds": [257697771],
                        "PropertyId": 30549,
                        "Location": {...}
                    }
                ]
            }
        """
        response = await self.client.post("/pds/leasedeal/search", search_criteria)
        
        if response:
            lease_count = response.get('LeaseDealCount', 0)
            property_count = response.get('PropertyCount', 0)
            self.logger.info(f"Found {lease_count} lease deals across {property_count} properties")
            return response
        else:
            self.logger.error("Lease comp search failed")
            return None
    
    async def get_lease_comp(self, lease_deal_id: int) -> Optional[Dict]:
        """
        Get detailed information for a specific lease deal
        
        Args:
            lease_deal_id: CoStar lease deal ID
        
        Returns:
            Detailed lease information or None if failed
        """
        endpoint = f"/pds/leasedeal/{lease_deal_id}/details"
        response = await self.client.get(endpoint)
        
        if response:
            self.logger.debug(f"Retrieved lease comp details for {lease_deal_id}")
            return response
        else:
            self.logger.error(f"Failed to get lease comp details for {lease_deal_id}")
            return None
    
    def build_expiration_search_criteria(self, 
                                       start_date: str, 
                                       end_date: str,
                                       bounding_box: Dict,
                                       space_uses: List[int] = [1]) -> Dict:
        """
        Build standardized search criteria for lease expiration searches
        
        Args:
            start_date: Start date in YYYY/MM/DD format
            end_date: End date in YYYY/MM/DD format  
            bounding_box: Geographic bounding box from cities.json
            space_uses: List of space use IDs (1=Office, 2=Industrial, etc.)
        
        Returns:
            Complete search criteria dictionary
        """
        return {
            "Lease": {
                "LeaseDeal": {
                    "ExcludeSuppressedLeaseComp": True,
                    "SpaceUses": space_uses,
                    "LeaseTypes": [1],  # Direct lease
                    "LeaseExpirationDate": {
                        "Minimum": start_date,
                        "Maximum": end_date
                    },
                    "LeaseDealStatuses": [1]  # Active leases
                }
            },
            "BoundingBox": bounding_box
        }
    
    def get_city_bounding_box(self, city_name: str) -> Optional[Dict]:
        """
        Get bounding box for a city from cities.json
        
        Args:
            city_name: Name of city (e.g., "Irvine, CA")
            
        Returns:
            BoundingBox dictionary or None if city not found
        """
        try:
            cities_file = Path(__file__).parent.parent / "filters" / "cities.json"
            
            with open(cities_file, 'r') as f:
                cities_data = json.load(f)
            
            # Search for city by name
            for city in cities_data:
                if city.get("Name", "").lower() == city_name.lower():
                    return city.get("BoundingBox")
            
            self.logger.warning(f"City '{city_name}' not found in cities.json")
            return None
            
        except Exception as e:
            self.logger.error(f"Failed to load cities data: {str(e)}")
            return None
    
    def build_orange_county_bounding_box(self) -> Dict:
        """
        Build bounding box for Orange County area (fallback if city lookup fails)
        
        Returns:
            BoundingBox for Orange County, CA
        """
        return {
            "UpperLeft": {
                "Latitude": 33.87852076446291,
                "Longitude": -118.08581976982421
            },
            "LowerRight": {
                "Latitude": 33.49858519212454,
                "Longitude": -117.45753913017577
            }
        }