#!/usr/bin/env python3
"""
CoStar Lease Deals Scraper

This script automates login to CoStar product platform and collects lease deal data
including deal details and contacts for specified search criteria.
"""

import os
import json
import logging
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

from dotenv import load_dotenv
from pydoll.browser import Chrome

# Load environment variables
load_dotenv()

class LeaseDealsCollector:
    """
    CoStar Lease Deals Data Collector
    
    Automates login to CoStar and collects lease deal data including:
    - Search results for lease deals
    - Individual lease deal details
    - Contact information for each lease deal
    """
    
    def __init__(self) -> None:
        # Load credentials directly from environment
        self.username: str = os.getenv('COSTAR_USERNAME')
        self.password: str = os.getenv('COSTAR_PW')
        
        if not self.username or not self.password:
            raise ValueError("COSTAR_USERNAME and COSTAR_PW environment variables must be set")
        
        # Configuration settings
        self.LOGIN_URL = "https://product.costar.com/"
        self.HOME_URL = "https://product.costar.com/home/"
        self.LOGIN_FORM_ID = "signinform"
        self.USERNAME_INPUT_ID = "username"
        self.PASSWORD_INPUT_ID = "password"
        self.LOGIN_BUTTON_ID = "loginButton"
        self.FORM_LOAD_TIMEOUT = 10
        self.ELEMENT_TIMEOUT = 5
        self.URL_CHECK_INTERVAL = 2
        self.REQUEST_DELAY = 1  # Rate limiting delay between requests
        self.session_id: Optional[str] = None
        self.session_dir: Optional[Path] = None
        self.browser: Optional[Chrome] = None
        self.tab: Optional[Any] = None
        
        # Lease deal data
        self.lease_deal_ids: List[int] = []
        self.lease_deals: List[Dict[str, Any]] = []
        self.contacts: List[Dict[str, Any]] = []
        
        # ForLease data
        self.forlease_spaces: List[Dict[str, Any]] = []
        self.properties: List[Dict[str, Any]] = []
        self.normalized_data: Dict[str, Any] = {}
        
        # API endpoints
        self.SEARCH_URL = "https://product.costar.com/pds/leasedeal/search"
        self.LEASE_DEAL_URL = "https://product.costar.com/pds/leaseDeals"
        self.FORLEASE_SEARCH_URL = "https://product.costar.com/bff2/property/search/list-spaces"
        self.PROPERTIES_SEARCH_URL = "https://product.costar.com/bff2/property/search/list-properties"
        
        # Search payload
        self.search_payload = {
            "Lease": {
                "LeaseDeal": {
                    "ExcludeSuppressedLeaseComp": True,
                    "SpaceUses": [1],
                    "LeaseExpirationDate": {
                        "Minimum": "2025/08/22",
                        "Maximum": "2027/08/22"
                    }
                }
            },
            "BoundingBox": {
                "UpperLeft": {
                    "Latitude": 33.87852076446291,
                    "Longitude": -118.08581976982421
                },
                "LowerRight": {
                    "Latitude": 33.49858519212454,
                    "Longitude": -117.45753913017577
                }
            },
            "Resolution": {
                "MapHeight": 665,
                "MapWidth": 915
            },
            "Geography": {
                "CountryCode": "US",
                "Filter": {
                    "Ids": [25931],
                    "FilterType": 3,
                    "AdditionalData": [
                        {
                            "cityId": 25931,
                            "cityName": "Irvine, CA",
                            "marketId": None,
                            "subdivisionId": 5,
                            "boundingBox": {
                                "upperLeftLatitude": 33.786309,
                                "upperLeftLongitude": -117.8689399,
                                "lowerRightLatitude": 33.591106,
                                "lowerRightLongitude": -117.674419
                            }
                        }
                    ]
                }
            }
        }
        
        # ForLease search payloads
        self.forlease_search_payload = {
            "0": {
                "criteria": {
                    "BoundingBox": {
                        "UpperLeft": {
                            "Latitude": 33.85799585839351,
                            "Longitude": -118.05148749443354
                        },
                        "LowerRight": {
                            "Latitude": 33.51919609693295,
                            "Longitude": -117.49187140556636
                        }
                    },
                    "Geography": {
                        "Filter": {
                            "FilterType": 3,
                            "Ids": [25931]
                        }
                    },
                    "Property": {
                        "PropertyTypes": [5]  # Office properties
                    },
                    "Lease": {
                        "ForLease": {
                            "SpaceTypes": [2, 4, 1, 3],
                            "SpaceUses": [1]
                        }
                    },
                    "ListingType": 1
                },
                "pageSize": 5000,  # Start with large page size
                "pageNumber": 1,
                "preferences": {
                    "RateBasis": "month",
                    "CurrencyCode": "USD",
                    "BuildingAreaUnit": "SF",
                    "secondaryAreaUnit": "SF",
                    "AreaUom": "AC",
                    "lengthUnit": "FT"
                },
                "spacePreferences": {
                    "rateBasis": "month",
                    "areaUnit": "AC",
                    "reletSpaceName": "Direct"
                },
                "spaces": []
            },
            "1": False,
            "2": None
        }
        
        # Setup logging
        self.setup_logging()
        self.logger.info("Lease Deals Collector initialized")
    
    def setup_logging(self) -> None:
        """Configure logging for the application"""
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('lease_deals.log')
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def create_session_directory(self) -> None:
        """Create a unique session directory for this data collection session"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_id = f"lease_deals_{timestamp}"
        self.session_dir = Path("lease_deals_sessions") / self.session_id
        self.session_dir.mkdir(parents=True, exist_ok=True)
        
        # Create subdirectories
        (self.session_dir / "lease_deals").mkdir(exist_ok=True)
        (self.session_dir / "contacts").mkdir(exist_ok=True)
        (self.session_dir / "forlease_spaces").mkdir(exist_ok=True)
        (self.session_dir / "properties").mkdir(exist_ok=True)
        (self.session_dir / "logs").mkdir(exist_ok=True)
        
        self.logger.info(f"Created session directory: {self.session_dir}")
    
    async def login(self) -> None:
        """Perform automated login to CoStar with credential filling and QR code waiting"""
        self.logger.info("Navigating to CoStar login page...")
        await self.tab.go_to(self.LOGIN_URL)
        
        # Wait for login form to load
        form = await self.tab.find(id=self.LOGIN_FORM_ID, timeout=self.FORM_LOAD_TIMEOUT)
        if not form:
            raise Exception("Login form not found")
        
        self.logger.info("Filling login credentials...")
        
        # Find and fill username field
        username_input = await self.tab.find(id=self.USERNAME_INPUT_ID, timeout=self.ELEMENT_TIMEOUT)
        if username_input:
            # Clear field by selecting all and typing
            await username_input.click()
            await asyncio.sleep(0.2)
            await self.tab.execute_script(f"document.getElementById('{self.USERNAME_INPUT_ID}').value = '';")
            await asyncio.sleep(0.3)
            await username_input.insert_text(self.username)
            await asyncio.sleep(0.5)
            self.logger.info("Username entered successfully")
        else:
            self.logger.error("Username input field not found")
        
        # Find and fill password field
        password_input = await self.tab.find(id=self.PASSWORD_INPUT_ID, timeout=self.ELEMENT_TIMEOUT)
        if password_input:
            # Clear field by selecting all and typing
            await password_input.click()
            await asyncio.sleep(0.2)
            await self.tab.execute_script(f"document.getElementById('{self.PASSWORD_INPUT_ID}').value = '';")
            await asyncio.sleep(0.3)
            await password_input.insert_text(self.password)
            await asyncio.sleep(0.5)
            self.logger.info("Password entered successfully")
        else:
            self.logger.error("Password input field not found")
        
        self.logger.info("Submitting login form...")
        login_button = await self.tab.find(id=self.LOGIN_BUTTON_ID, timeout=self.ELEMENT_TIMEOUT)
        if login_button:
            await login_button.click()
        
        self.logger.info("Login submitted. Waiting for QR code authentication...")
        self.logger.info("Please scan the QR code with your mobile device.")
        
        # Wait for user to complete QR code authentication
        await self.wait_for_home_page()
    
    async def wait_for_home_page(self) -> None:
        """Wait for user to complete QR authentication and reach home page"""
        self.logger.info("Monitoring for successful login (waiting for home page)...")
        
        # Poll for home page URL
        while True:
            try:
                result = await self.tab.execute_script("return window.location.href;")
                # Handle CDP response structure properly
                if isinstance(result, dict):
                    if 'result' in result and 'result' in result['result']:
                        current_url = result['result']['result']['value']
                    elif 'result' in result:
                        current_url = str(result['result'])
                    else:
                        current_url = str(result)
                else:
                    current_url = str(result)
                
                self.logger.debug(f"Current URL: {current_url}")
                
                if self.HOME_URL in current_url:
                    self.logger.info("Successfully logged in! Home page detected.")
                    # Wait a bit longer before making API requests
                    await asyncio.sleep(5)
                    break
                
                # Check if still on login page or QR page
                await asyncio.sleep(self.URL_CHECK_INTERVAL)
                
            except Exception as e:
                self.logger.error(f"Error checking current URL: {e}")
                await asyncio.sleep(self.URL_CHECK_INTERVAL)
    
    async def search_lease_deals(self) -> None:
        """Search for lease deals using the specified payload"""
        self.logger.info("Starting lease deal search...")
        
        try:
            self.logger.info(f"Sending POST request to: {self.SEARCH_URL}")
            self.logger.debug(f"Request payload: {json.dumps(self.search_payload, indent=2)}")
            
            # PyDoll request returns Response object
            response = await self.tab.request.post(self.SEARCH_URL, json=self.search_payload)
            search_data = response.json()
            
            self.logger.info(f"Search request completed. Response type: {type(search_data)}")
            self.logger.debug(f"Response data keys: {list(search_data.keys()) if isinstance(search_data, dict) else 'Not a dict'}")
            
            if not search_data:
                self.logger.warning("No search results received")
                return
            
            # Save search results
            await self.save_search_results(search_data)
            
            # Extract lease deal IDs
            if isinstance(search_data, dict) and 'Items' in search_data:
                for item in search_data['Items']:
                    if isinstance(item, dict) and 'LeaseDealIds' in item:
                        self.lease_deal_ids.extend(item['LeaseDealIds'])
            
            self.logger.info(f"Found {len(self.lease_deal_ids)} lease deal IDs")
            
        except Exception as e:
            self.logger.error(f"Error searching lease deals: {e}")
            raise
    
    async def collect_lease_deal_details(self) -> None:
        """Collect detailed information for each lease deal ID"""
        # Limit to 5 samples for testing
        test_ids = self.lease_deal_ids[:5]
        self.logger.info(f"Collecting details for {len(test_ids)} lease deals (testing mode)...")
        
        for i, lease_deal_id in enumerate(test_ids):
            try:
                self.logger.debug(f"Fetching lease deal {i+1}/{len(test_ids)}: {lease_deal_id}")
                
                # PyDoll request returns Response object
                detail_url = f"{self.LEASE_DEAL_URL}/{lease_deal_id}"
                response = await self.tab.request.get(detail_url)
                detail_data = response.json()
                
                if detail_data:
                    # Add metadata
                    detail_data['_lease_deal_id'] = lease_deal_id
                    detail_data['_collected_at'] = datetime.now().isoformat()
                    self.lease_deals.append(detail_data)
                    
                    # Save individual lease deal
                    await self.save_lease_deal(lease_deal_id, detail_data)
                    self.logger.debug(f"Successfully collected lease deal {lease_deal_id}")
                else:
                    self.logger.warning(f"No valid data for lease deal {lease_deal_id}")
                
                # Rate limiting
                await asyncio.sleep(self.REQUEST_DELAY)
                
            except Exception as e:
                self.logger.warning(f"Error fetching lease deal {lease_deal_id}: {e}")
        
        self.logger.info(f"Collected {len(self.lease_deals)} lease deal details successfully")
    
    async def collect_contacts(self) -> None:
        """Collect contact information for each lease deal"""
        # Limit to 5 samples for testing
        test_ids = self.lease_deal_ids[:5]
        self.logger.info(f"Collecting contacts for {len(test_ids)} lease deals (testing mode)...")
        
        for i, lease_deal_id in enumerate(test_ids):
            try:
                self.logger.debug(f"Fetching contacts {i+1}/{len(test_ids)}: {lease_deal_id}")
                
                # PyDoll request returns Response object
                contacts_url = f"{self.LEASE_DEAL_URL}/{lease_deal_id}/contacts"
                response = await self.tab.request.get(contacts_url)
                contacts_data = response.json()
                
                if contacts_data:
                    # Add metadata
                    contact_record = {
                        '_lease_deal_id': lease_deal_id,
                        '_collected_at': datetime.now().isoformat(),
                        'contacts': contacts_data
                    }
                    self.contacts.append(contact_record)
                    
                    # Save individual contacts
                    await self.save_contacts(lease_deal_id, contact_record)
                    self.logger.debug(f"Successfully collected contacts for lease deal {lease_deal_id}")
                else:
                    self.logger.warning(f"No contacts data for lease deal {lease_deal_id}")
                
                # Rate limiting
                await asyncio.sleep(self.REQUEST_DELAY)
                
            except Exception as e:
                self.logger.warning(f"Error fetching contacts for lease deal {lease_deal_id}: {e}")
        
        self.logger.info(f"Collected contacts for {len(self.contacts)} lease deals successfully")
    
    async def collect_forlease_spaces(self) -> None:
        """Collect ForLease spaces using hybrid pagination strategy"""
        self.logger.info("Starting ForLease spaces collection...")
        
        try:
            # Use smaller page size for testing
            all_spaces = await self.collect_spaces_single_request(page_size=10)
        except Exception as e:
            self.logger.warning(f"Request failed: {e}. Falling back to pagination.")
            all_spaces = await self.collect_spaces_paginated(page_size=10)
        
        self.forlease_spaces = all_spaces
        self.logger.info(f"Collected {len(self.forlease_spaces)} ForLease spaces successfully")
        
        # Save all spaces data
        await self.save_forlease_data()
    
    async def collect_spaces_single_request(self, page_size: int) -> List[Dict[str, Any]]:
        """Try to collect all spaces in a single request with large page size"""
        payload = self.forlease_search_payload.copy()
        payload["0"]["pageSize"] = page_size
        payload["0"]["pageNumber"] = 1
        
        self.logger.info(f"Attempting single request with page size {page_size}")
        
        response = await self.tab.request.post(self.FORLEASE_SEARCH_URL, json=payload)
        data = response.json()
        
        spaces = data.get('rows', [])
        if not spaces:
            raise Exception("No spaces returned in response")
        
        self.logger.info(f"Single request successful: {len(spaces)} spaces collected")
        return spaces
    
    async def collect_spaces_paginated(self, page_size: int) -> List[Dict[str, Any]]:
        """Collect spaces using pagination loop"""
        all_spaces = []
        page_number = 1
        
        self.logger.info(f"Starting paginated collection with page size {page_size}")
        
        while True:
            try:
                payload = self.forlease_search_payload.copy()
                payload["0"]["pageSize"] = page_size
                payload["0"]["pageNumber"] = page_number
                
                response = await self.tab.request.post(self.FORLEASE_SEARCH_URL, json=payload)
                data = response.json()
                
                spaces = data.get('rows', [])
                if not spaces:
                    self.logger.info(f"No more spaces found at page {page_number}")
                    break
                
                all_spaces.extend(spaces)
                self.logger.info(f"Page {page_number}: collected {len(spaces)} spaces (total: {len(all_spaces)})")
                
                # Check if we got less than page_size (last page)
                if len(spaces) < page_size:
                    self.logger.info("Reached last page")
                    break
                
                page_number += 1
                await asyncio.sleep(self.REQUEST_DELAY)  # Rate limiting
                
            except Exception as e:
                self.logger.error(f"Error collecting page {page_number}: {e}")
                break
        
        return all_spaces
    
    async def collect_property_details(self) -> None:
        """Collect property-level details for unique PropertyIds from spaces"""
        self.logger.info("Starting property details collection...")
        
        # Extract unique PropertyIds from collected spaces
        property_ids = set()
        for space in self.forlease_spaces:
            if 'PropertyId' in space:
                property_ids.add(space['PropertyId'])
        
        self.logger.info(f"Found {len(property_ids)} unique properties to collect")
        
        # Collect property details for each unique PropertyId
        for i, property_id in enumerate(property_ids):
            try:
                self.logger.debug(f"Fetching property {i+1}/{len(property_ids)}: {property_id}")
                
                # Use list-properties API to get property details
                # This may need a different payload structure
                # For now, we'll skip this and focus on spaces data
                # since spaces already contain building-level info
                
                await asyncio.sleep(self.REQUEST_DELAY)  # Rate limiting
                
            except Exception as e:
                self.logger.warning(f"Error fetching property {property_id}: {e}")
        
        self.logger.info(f"Property details collection completed")
    
    async def save_search_results(self, search_data: Dict[str, Any]) -> None:
        """Save the search results data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        search_file = self.session_dir / f"search_results_{timestamp}.json"
        
        with open(search_file, 'w', encoding='utf-8') as f:
            json.dump(search_data, f, indent=2, default=str)
        
        self.logger.info(f"Saved search results to: {search_file}")
    
    async def save_lease_deal(self, lease_deal_id: int, detail_data: Dict[str, Any]) -> None:
        """Save individual lease deal data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        deal_file = self.session_dir / "lease_deals" / f"lease_deal_{lease_deal_id}_{timestamp}.json"
        
        with open(deal_file, 'w', encoding='utf-8') as f:
            json.dump(detail_data, f, indent=2, default=str)
    
    async def save_contacts(self, lease_deal_id: int, contacts_data: Dict[str, Any]) -> None:
        """Save individual contacts data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        contacts_file = self.session_dir / "contacts" / f"contacts_{lease_deal_id}_{timestamp}.json"
        
        with open(contacts_file, 'w', encoding='utf-8') as f:
            json.dump(contacts_data, f, indent=2, default=str)
    
    async def save_forlease_data(self) -> None:
        """Save ForLease spaces data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save all ForLease spaces in one file
        forlease_file = self.session_dir / f"all_forlease_spaces_{timestamp}.json"
        with open(forlease_file, 'w', encoding='utf-8') as f:
            json.dump(self.forlease_spaces, f, indent=2, default=str)
        
        # Save individual spaces for debugging
        for space in self.forlease_spaces:
            space_id = space.get('SpaceId', 'unknown')
            space_file = self.session_dir / "forlease_spaces" / f"space_{space_id}_{timestamp}.json"
            with open(space_file, 'w', encoding='utf-8') as f:
                json.dump(space, f, indent=2, default=str)
        
        self.logger.info(f"Saved {len(self.forlease_spaces)} ForLease spaces")
    
    async def normalize_and_save_data(self) -> None:
        """Normalize all data into database-ready format and save as single JSON"""
        self.logger.info("Starting data normalization...")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create normalized data structure
        self.normalized_data = {
            "session_metadata": {
                "session_id": self.session_id,
                "collected_at": datetime.now().isoformat(),
                "collection_type": "full_data_extract",
                "stats": {
                    "lease_deals": len(self.lease_deals),
                    "contacts": len(self.contacts),
                    "forlease_spaces": len(self.forlease_spaces),
                    "properties": len(self.properties)
                }
            },
            "properties": self.normalize_properties(),
            "companies": self.normalize_companies(),
            "contacts": self.normalize_contacts(),
            "lease_deals": self.normalize_lease_deals(),
            "available_spaces": self.normalize_available_spaces(),
            "space_contacts": self.normalize_space_contacts(),
            "property_ownership": self.normalize_property_ownership()
        }
        
        # Save normalized data
        normalized_file = self.session_dir / f"normalized_data_{timestamp}.json"
        with open(normalized_file, 'w', encoding='utf-8') as f:
            json.dump(self.normalized_data, f, indent=2, default=str)
        
        self.logger.info(f"Saved normalized data to: {normalized_file}")
    
    def normalize_properties(self) -> List[Dict[str, Any]]:
        """Extract and normalize property data from spaces"""
        properties_dict = {}
        
        # Extract unique properties from ForLease spaces
        for space in self.forlease_spaces:
            property_id = space.get('PropertyId')
            if property_id and property_id not in properties_dict:
                properties_dict[property_id] = {
                    "property_id": property_id,
                    "building_address": space.get('BuildingAddress'),
                    "city": space.get('City'),
                    "state_code": space.get('StateCode'),
                    "postal_code": space.get('PostCode'),
                    "county": space.get('County'),
                    "building_class": space.get('BuildingClass'),
                    "year_built": self.parse_year_from_string(space.get('YearBuiltRenovated')),
                    "year_renovated": self.parse_renovation_year(space.get('YearBuiltRenovated')),
                    "total_building_sf": self.parse_sf(space.get('PropertySizeSF')),
                    "stories": space.get('Stories'),
                    "parking_ratio": self.parse_decimal(space.get('ParkingRatio')),
                    "building_park": space.get('BuildingPark'),
                    "property_type": space.get('PropertyType'),
                    "submarket": space.get('Submarket'),
                    "submarket_cluster": space.get('SubmarketCluster'),
                    "percent_leased": self.parse_decimal(space.get('PercentLeased'))
                }
        
        return list(properties_dict.values())
    
    def normalize_companies(self) -> List[Dict[str, Any]]:
        """Extract and normalize company data"""
        companies = []
        company_id = 1
        
        # Add tenant companies from lease deals
        for deal in self.lease_deals:
            tenant_name = deal.get('TenantName')
            if tenant_name:
                companies.append({
                    "company_id": company_id,
                    "costar_id": None,
                    "name": tenant_name,
                    "company_type": "tenant",
                    "industry": deal.get('TenantIndustry')
                })
                company_id += 1
        
        # Add listing companies from spaces
        for space in self.forlease_spaces:
            listing_company = space.get('ListingCompany', {})
            if isinstance(listing_company, dict) and listing_company.get('name'):
                companies.append({
                    "company_id": company_id,
                    "costar_id": listing_company.get('id'),
                    "name": listing_company['name'],
                    "company_type": "listing_company",
                    "industry": None
                })
                company_id += 1
        
        return companies
    
    def normalize_contacts(self) -> List[Dict[str, Any]]:
        """Extract and normalize contact data"""
        # This is a placeholder - full implementation would parse contacts
        # from various sources and link them to companies
        return []
    
    def normalize_lease_deals(self) -> List[Dict[str, Any]]:
        """Normalize lease deals data"""
        normalized_deals = []
        
        for deal in self.lease_deals:
            normalized_deals.append({
                "lease_deal_id": deal.get('_lease_deal_id'),
                "property_id": deal.get('PropertyId'),
                "tenant_name": deal.get('TenantName'),  # We'll link to company_id later
                "suite": deal.get('Suite'),
                "lease_sf": self.parse_sf_from_display(deal.get('SpaceSize', {})),
                "current_rent_display": self.safe_get_nested(deal, ['AskingRent', 'Display']),
                "current_rent_annual_psf": self.safe_get_nested(deal, ['AskingRent', 'Minimum', 'Rate', 'Amount', 'Raw']),
                "lease_expiry_date": self.safe_get_nested(deal, ['ExpirationDate', 'Raw']),
                "lease_start_date": self.safe_get_nested(deal, ['StartDate', 'Raw']),
                "lease_term_years": self.safe_get_nested(deal, ['Term', 'Raw']),
                "tenant_industry": deal.get('TenantIndustry'),
                "building_address": self.safe_get_nested(deal, ['MarketingAddress', 'OneLine'])
            })
        
        return normalized_deals
    
    def normalize_available_spaces(self) -> List[Dict[str, Any]]:
        """Normalize available spaces data"""
        normalized_spaces = []
        
        for space in self.forlease_spaces:
            normalized_spaces.append({
                "space_id": space.get('SpaceId'),
                "property_id": space.get('PropertyId'),
                "suite": space.get('Suite'),
                "floor_number": space.get('FloorNumber'),
                "available_sf": self.parse_sf(space.get('SpaceSFAvailable')),
                "rent_display": space.get('RentPerAreaUnitPerTimePeriod'),
                "lease_type": space.get('LeaseTypeDirect'),
                "term": space.get('Term'),
                "occupancy": space.get('Occupancy'),
                "space_use": space.get('SpaceUse'),
                "buildout": space.get('BuildOut'),
                "condition": space.get('Condition'),
                "notes": space.get('Notes'),
                "services": space.get('Services'),
                "listed_duration": space.get('Listed')
            })
        
        return normalized_spaces
    
    def normalize_space_contacts(self) -> List[Dict[str, Any]]:
        """Create space-contact relationships"""
        # This is a placeholder - full implementation would create junction table
        return []
    
    def normalize_property_ownership(self) -> List[Dict[str, Any]]:
        """Create property ownership relationships"""
        # This is a placeholder - full implementation would create ownership links
        return []
    
    def safe_get_nested(self, data, keys):
        """Safely navigate nested dictionaries without AttributeError"""
        current = data
        for key in keys:
            if isinstance(current, dict):
                current = current.get(key)
            else:
                return None
        return current
    
    def parse_sf(self, sf_value) -> Optional[int]:
        """Parse square footage from various string formats"""
        if not sf_value:
            return None
        
        if isinstance(sf_value, (int, float)):
            return int(sf_value)
        
        # Remove commas and extract numbers
        import re
        if isinstance(sf_value, str):
            numbers = re.findall(r'[\d,]+', sf_value)
            if numbers:
                return int(numbers[0].replace(',', ''))
        
        return None
    
    def parse_sf_from_display(self, size_data) -> Optional[int]:
        """Parse SF from lease deal size display field"""
        if isinstance(size_data, dict):
            display = size_data.get('Display', '')
            return self.parse_sf(display)
        return None
    
    def parse_decimal(self, value) -> Optional[float]:
        """Parse decimal values"""
        if not value:
            return None
        
        if isinstance(value, (int, float)):
            return float(value)
        
        if isinstance(value, str):
            # Remove any non-numeric characters except decimal points
            import re
            cleaned = re.sub(r'[^0-9.]', '', value)
            try:
                return float(cleaned)
            except ValueError:
                return None
        
        return None
    
    def parse_year_from_string(self, year_string) -> Optional[int]:
        """Parse year from strings like '1989/2012'"""
        if not year_string:
            return None
        
        if isinstance(year_string, str):
            # Extract first 4-digit year
            import re
            years = re.findall(r'\b\d{4}\b', year_string)
            if years:
                return int(years[0])
        
        return None
    
    def parse_renovation_year(self, year_string) -> Optional[int]:
        """Parse renovation year from strings like '1989/2012'"""
        if not year_string or '/' not in str(year_string):
            return None
        
        if isinstance(year_string, str):
            # Extract second 4-digit year after slash
            import re
            years = re.findall(r'\b\d{4}\b', year_string)
            if len(years) > 1:
                return int(years[1])
        
        return None
    
    async def save_summary_data(self) -> None:
        """Save comprehensive summary data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save all lease deals in one file
        all_deals_file = self.session_dir / f"all_lease_deals_{timestamp}.json"
        with open(all_deals_file, 'w', encoding='utf-8') as f:
            json.dump(self.lease_deals, f, indent=2, default=str)
        
        # Save all contacts in one file
        all_contacts_file = self.session_dir / f"all_contacts_{timestamp}.json"
        with open(all_contacts_file, 'w', encoding='utf-8') as f:
            json.dump(self.contacts, f, indent=2, default=str)
        
        # Create summary report
        summary_file = self.session_dir / f"summary_{timestamp}.txt"
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"CoStar Lease Deals Collection Summary\n")
            f.write(f"Session ID: {self.session_id}\n")
            f.write(f"Collected: {datetime.now()}\n")
            f.write(f"Total lease deal IDs found: {len(self.lease_deal_ids)}\n")
            f.write(f"Lease deals collected: {len(self.lease_deals)}\n")
            f.write(f"Contacts collected: {len(self.contacts)}\n")
            f.write(f"ForLease spaces collected: {len(self.forlease_spaces)}\n")
            f.write(f"\nLease Deal IDs: {self.lease_deal_ids}\n")
        
        self.logger.info(f"Saved summary data to session directory")
    
    def print_collection_stats(self) -> None:
        """Print collection statistics"""
        self.logger.info("=" * 60)
        self.logger.info("COLLECTION STATISTICS")
        self.logger.info("=" * 60)
        self.logger.info(f"Session ID: {self.session_id}")
        self.logger.info(f"Total lease deal IDs found: {len(self.lease_deal_ids)}")
        self.logger.info(f"Lease deals collected: {len(self.lease_deals)}")
        self.logger.info(f"Contacts collected: {len(self.contacts)}")
        self.logger.info(f"ForLease spaces collected: {len(self.forlease_spaces)}")
        self.logger.info(f"Success rate (details): {len(self.lease_deals)}/{len(self.lease_deal_ids)} ({100*len(self.lease_deals)/max(1,len(self.lease_deal_ids)):.1f}%)")
        self.logger.info(f"Success rate (contacts): {len(self.contacts)}/{len(self.lease_deal_ids)} ({100*len(self.contacts)/max(1,len(self.lease_deal_ids)):.1f}%)")
        self.logger.info(f"Data saved to: {self.session_dir}")
        self.logger.info("=" * 60)
    
    async def cleanup(self) -> None:
        """Clean up resources and save final data"""
        try:
            await self.save_summary_data()
            self.print_collection_stats()
            self.logger.info(f"Data collection completed. Session saved to: {self.session_dir}")
            
            # Browser cleanup handled by context manager
            self.logger.info("Browser cleanup completed")
            
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")
    
    async def run(self) -> None:
        """Main execution method"""
        try:
            self.create_session_directory()
            
            self.logger.info("Starting Chrome browser...")
            self.browser = Chrome()
            
            async with self.browser:
                self.tab = await self.browser.start()
                
                # Login process
                await self.login()
                
                # Collect lease deals data
                await self.search_lease_deals()
                await self.collect_lease_deal_details()
                await self.collect_contacts()
                
                # Collect ForLease spaces data
                await self.collect_forlease_spaces()
                
                # Create normalized data for database import
                await self.normalize_and_save_data()
            
        except KeyboardInterrupt:
            self.logger.info("Collection stopped by user")
            raise
        except Exception as e:
            self.logger.error(f"Script execution failed: {e}")
            raise
        finally:
            await self.cleanup()

async def main() -> None:
    """Main entry point for Lease Deals Collector"""
    collector = LeaseDealsCollector()
    await collector.run()

if __name__ == "__main__":
    asyncio.run(main())