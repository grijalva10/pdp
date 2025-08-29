#!/usr/bin/env python3
"""
CoStar API Client - Core Authentication and Request Management

This module provides the foundational API client for all CoStar interactions.
Handles authentication, session management, and standardized request patterns.

Business Value:
- Single point of authentication management across all workflows
- Consistent request patterns and error handling
- Rate limiting and API abuse prevention
- Session persistence for long-running data collection

Architecture:
- Built on top of existing PyDoll browser automation
- Shares authenticated session across all workflow modules
- Provides standard request methods (GET, POST) with error handling
- Manages API rate limits and throttling automatically
"""

import json
import asyncio
import logging
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
from .apis.lease_api import LeaseAPI

class CoStarAPIClient:
    """
    Core API client for all CoStar interactions
    
    Responsibilities:
    - Maintain authenticated session state
    - Provide standardized request methods for workflows
    - Handle rate limiting and throttling
    - Manage request/response logging for debugging
    - Provide retry mechanisms for failed requests
    """
    
    def __init__(self, authenticated_tab):
        """
        Initialize API client with authenticated session
        
        Args:
            authenticated_tab: PyDoll browser tab with authenticated CoStar session
            
        Configuration:
        - Request timeout settings
        - Rate limiting parameters (requests per minute)
        - Retry logic for failed requests
        - Logging level and output destinations
        """
        self.tab = authenticated_tab
        
        # Rate limiting configuration
        self.REQUEST_DELAY = 1.0  # Seconds between requests
        self.MAX_RETRIES = 3
        self.RETRY_DELAY = 2.0  # Base delay for exponential backoff
        self.REQUEST_TIMEOUT = 30000  # 30 seconds timeout
        
        # Request tracking
        self.request_count = 0
        self.successful_requests = 0
        self.failed_requests = 0
        self.last_request_time = None
        
        # API endpoints
        self.BASE_URL = "https://product.costar.com"
        self.GRAPHQL_URL = f"{self.BASE_URL}/graphql"
        self.GRAPHQL_UI_URL = f"{self.BASE_URL}/mfe-universal-ui/api/graphql"
        self.BFF_URL = f"{self.BASE_URL}/bff2"
        self.PDS_URL = f"{self.BASE_URL}/pds"
        
        # Logging
        self.logger = logging.getLogger(__name__)
        
        # API modules
        self.lease = None
    
    def initialize(self):
        """
        Initialize the client (tab is already provided in constructor)
        """
        # Initialize API modules
        self.lease = LeaseAPI(self)
        
        self.logger.info("CoStar API client initialized")
    
    async def _enforce_rate_limit(self):
        """
        Enforce rate limiting between requests
        """
        if self.last_request_time:
            elapsed = datetime.now() - self.last_request_time
            min_interval = timedelta(seconds=self.REQUEST_DELAY)
            
            if elapsed < min_interval:
                sleep_time = (min_interval - elapsed).total_seconds()
                self.logger.debug(f"Rate limiting: sleeping for {sleep_time:.2f}s")
                await asyncio.sleep(sleep_time)
        
        self.last_request_time = datetime.now()
    
    async def get(self, endpoint: str, params: Optional[Dict] = None) -> Optional[Dict]:
        """
        Standard GET request method with error handling
        
        Features:
        - Automatic rate limiting between requests
        - Retry logic for network failures
        - Response validation and error detection
        - Request/response logging for debugging
        
        Returns:
        - Parsed JSON response data
        - None if request failed after retries
        """
        await self._enforce_rate_limit()
        
        url = f"{self.BASE_URL}{endpoint}"
        if params:
            # Convert params to query string
            query_params = "&".join([f"{k}={v}" for k, v in params.items()])
            url += f"?{query_params}"
        
        for attempt in range(self.MAX_RETRIES + 1):
            try:
                self.logger.debug(f"GET {url} (attempt {attempt + 1})")
                self.logger.debug(f"Request timeout: {self.REQUEST_TIMEOUT/1000}s")
                self.request_count += 1
                
                # Make request using PyDoll tab
                response = await self.tab.request.get(url, timeout=self.REQUEST_TIMEOUT/1000)
                
                if response and response.ok:
                    try:
                        result = response.json()
                        self.successful_requests += 1
                        return result
                    except Exception as json_error:
                        # Log response details for debugging
                        self.logger.error(f"GET {url} JSON parsing failed: {json_error}")
                        self.logger.error(f"Response status: {response.status_code}")
                        self.logger.error(f"Response text: {response.text[:500]}")
                        raise json_error
                else:
                    status = response.status_code if response else "no response"
                    text = response.text[:200] if response and hasattr(response, 'text') else "no content"
                    self.logger.warning(f"GET {url} failed with status {status}: {text}")
                    
            except Exception as e:
                self.logger.error(f"GET {url} error: {str(e)}")
                
                if attempt < self.MAX_RETRIES:
                    retry_delay = self.RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    self.logger.info(f"Retrying in {retry_delay}s...")
                    await asyncio.sleep(retry_delay)
                else:
                    self.failed_requests += 1
                    return None
        
        self.failed_requests += 1
        return None
    
    async def post(self, endpoint: str, data: Optional[Dict] = None) -> Optional[Dict]:
        """
        Standard POST request method with error handling
        
        Features:
        - JSON payload handling and validation
        - Authentication header management
        - Rate limiting and retry logic
        - Response parsing and error detection
        
        Returns:
        - Parsed JSON response data
        - None if request failed after retries
        """
        await self._enforce_rate_limit()
        
        url = f"{self.BASE_URL}{endpoint}"
        
        for attempt in range(self.MAX_RETRIES + 1):
            try:
                self.logger.debug(f"POST {url} (attempt {attempt + 1})")
                self.logger.debug(f"Request timeout: {self.REQUEST_TIMEOUT/1000}s")
                self.logger.debug(f"Request payload keys: {list(data.keys()) if data else 'None'}")
                self.request_count += 1
                
                # Make request using PyDoll tab
                response = await self.tab.request.post(url, json=data, timeout=self.REQUEST_TIMEOUT/1000)
                
                if response and response.ok:
                    try:
                        result = response.json()
                        self.successful_requests += 1
                        return result
                    except Exception as json_error:
                        # Log response details for debugging
                        self.logger.error(f"POST {url} JSON parsing failed: {json_error}")
                        self.logger.error(f"Response status: {response.status_code}")
                        self.logger.error(f"Response text: {response.text[:500]}")
                        raise json_error
                else:
                    status = response.status_code if response else "no response"
                    text = response.text[:200] if response and hasattr(response, 'text') else "no content"
                    self.logger.warning(f"POST {url} failed with status {status}: {text}")
                    
            except Exception as e:
                self.logger.error(f"POST {url} error: {str(e)}")
                
                if attempt < self.MAX_RETRIES:
                    retry_delay = self.RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    self.logger.info(f"Retrying in {retry_delay}s...")
                    await asyncio.sleep(retry_delay)
                else:
                    self.failed_requests += 1
                    return None
        
        self.failed_requests += 1
        return None
    
    async def graphql_query(self, operation_name: str, query: str, variables: Optional[Dict] = None) -> Optional[Dict]:
        """
        Execute GraphQL query with standardized error handling
        
        Args:
            operation_name: GraphQL operation name
            query: GraphQL query string
            variables: Query variables
        
        Returns:
            GraphQL response data or None if failed
        """
        payload = {
            "operationName": operation_name,
            "query": query
        }
        
        if variables:
            payload["variables"] = variables
        
        # Use main GraphQL endpoint
        response = await self.post("/graphql", payload)
        
        if response and "data" in response:
            return response["data"]
        elif response and "errors" in response:
            self.logger.error(f"GraphQL errors for {operation_name}: {response['errors']}")
            return None
        else:
            self.logger.error(f"Invalid GraphQL response for {operation_name}")
            return None
    
    async def search_properties(self, search_criteria: Dict) -> Optional[List[Dict]]:
        """
        Search for properties using BFF search endpoint (spaces endpoint for compatibility)
        
        Args:
            search_criteria: Property search parameters (should be in the format used by lease_deals.py)
        
        Returns:
            List of property/space data or None if failed
        """
        # Use the proven working endpoint from lease_deals.py
        response = await self.post("/bff2/property/search/list-spaces", search_criteria)
        
        if response and "rows" in response:
            # Extract unique properties from spaces data
            spaces = response["rows"]
            self.logger.info(f"Found {len(spaces)} spaces from search")
            return spaces
        elif response and "properties" in response:
            return response["properties"]
        elif response and "results" in response:
            return response["results"]
        else:
            self.logger.error("Invalid property search response - no recognized data structure")
            if response:
                self.logger.debug(f"Response keys: {list(response.keys())}")
            return None
    
    async def get_property_tenants(self, property_id: int) -> Optional[Dict]:
        """
        Get tenant roster for a specific property
        
        Args:
            property_id: CoStar property ID
        
        Returns:
            Tenant roster data or None if failed
        """
        query = """
        query Tenants_Info($propertyId: Int!) {
          propertyDetail {
            tenants_Info(propertyId: $propertyId, maxNumberOfTenants: 50) {
              totalTenants
              numberOfAnchorTenants
              tenants {
                tenantId
                tenantKey
                tenantName
                leaseExpirationDate {
                  display
                  raw
                }
                areaOccupied {
                  display
                  fullDisplay
                  raw
                  uom
                }
                isAnchor
              }
            }
          }
        }
        """
        
        variables = {"propertyId": property_id}
        
        response = await self.graphql_query("Tenants_Info", query, variables)
        
        if response and "propertyDetail" in response:
            return response["propertyDetail"]["tenants_Info"]
        else:
            return None
    
    async def get_property_contacts(self, property_id: int, detail_context: Dict) -> Optional[Dict]:
        """
        Get property contacts (owners, managers, brokers)
        
        Args:
            property_id: CoStar property ID
            detail_context: Property context information
        
        Returns:
            Property contacts data or None if failed
        """
        query = """
        query PropertyContacts_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
          propertyDetail {
            propertyContacts_Info(propertyId: $propertyId, detailContext: $detailContext) {
              trueOwner
              recordedOwner
              ownerType
              propertyManager
              primaryLeasing
              leasingCompany
              saleBroker
              parentCompany
            }
          }
        }
        """
        
        variables = {
            "propertyId": property_id,
            "detailContext": detail_context
        }
        
        response = await self.graphql_query("PropertyContacts_Info", query, variables)
        
        if response and "propertyDetail" in response:
            return response["propertyDetail"]["propertyContacts_Info"]
        else:
            return None
    
    async def get_property_details(self, property_id: int, detail_context: Dict) -> Optional[Dict]:
        """
        Get comprehensive property building information
        
        Args:
            property_id: CoStar property ID
            detail_context: Property context information
        
        Returns:
            Building information or None if failed
        """
        query = """
        query Building_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
          propertyDetail {
            building_Info(propertyId: $propertyId, detailContext: $detailContext) {
              propertyTypeId
              propertyDescription
              building {
                buildingArea
                buildingClass
                year_built: yearBuilt
                year_renovated: yearRenovated
                stories
                parkingDescription {
                  parkingRatio
                  parkingType {
                    type
                    spaces
                  }
                }
                ceilingHeight
                elevators
                construction
              }
              walkScore
              transitScore
            }
          }
        }
        """
        
        variables = {
            "propertyId": property_id,
            "detailContext": detail_context
        }
        
        response = await self.graphql_query("Building_Info", query, variables)
        
        if response and "propertyDetail" in response:
            return response["propertyDetail"]["building_Info"]
        else:
            return None
    
    def get_request_stats(self) -> Dict[str, Any]:
        """
        Return API usage statistics for monitoring:
        - Total requests made today
        - Success/failure rates
        - Average response times
        - Rate limit status
        """
        success_rate = (self.successful_requests / self.request_count * 100) if self.request_count > 0 else 0
        
        return {
            "total_requests": self.request_count,
            "successful_requests": self.successful_requests,
            "failed_requests": self.failed_requests,
            "success_rate": f"{success_rate:.1f}%",
            "last_request": self.last_request_time.isoformat() if self.last_request_time else None,
            "rate_limit_delay": self.REQUEST_DELAY
        }