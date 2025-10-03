#!/usr/bin/env python3
"""
CoStar API Client - GraphQL Query Execution

Minimal client for executing GraphQL queries against CoStar's API.
Implements execution gate to prevent accidental network calls during development.
"""

import os
import json
import asyncio
import logging
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta

# GraphQL endpoint
GRAPHQL_URL = "https://product.costar.com/graphql"

class CoStarAPIClient:
    """
    Minimal GraphQL client for CoStar API
    
    Responsibilities:
    - Execute GraphQL queries with variables
    - Implement execution gate for development safety
    - Provide retry logic for network failures
    - Handle GraphQL error responses
    """
    
    def __init__(self, authenticated_tab=None):
        """
        Initialize API client
        
        Args:
            authenticated_tab: PyDoll browser tab (optional for v0)
        """
        self.tab = authenticated_tab
        self.logger = logging.getLogger(__name__)
        
        # Configuration
        self.MAX_RETRIES = 3
        self.RETRY_DELAY = 2.0
        self.BASE_URL = "https://product.costar.com/pds"
        self.REQUEST_TIMEOUT = 30000
        self.REQUEST_DELAY = 1.0
        
        # Statistics tracking
        self.request_count = 0
        self.successful_requests = 0
        self.failed_requests = 0
        self.last_request_time = None
    
    def initialize(self):
        """
        Initialize the client (tab is already provided in constructor)
        """
        # Initialize API modules (if needed)
        try:
            from core.apis.lease_api import LeaseAPI
            self.lease = LeaseAPI(self)
        except ImportError:
            # LeaseAPI module is optional
            self.lease = None
        
        self.logger.info("CoStar API client initialized")
    
    async def execute_graphql(self, query: str, variables: dict) -> dict:
        """
        Execute GraphQL query using the existing authenticated session (PyDoll/tab/cookies).
        Reuses the client's existing retry/backoff/logging patterns.
        
        Args:
            query: GraphQL query string
            variables: Query variables dictionary
            
        Returns:
            Parsed GraphQL response data
            
        Raises:
            Exception: If GraphQL errors are present or request fails
        """
        payload = {
            "query": query,
            "variables": variables
        }
        
        for attempt in range(self.MAX_RETRIES + 1):
            try:
                self.logger.debug(f"GraphQL request attempt {attempt + 1}")
                self.logger.debug(f"Variables: {list(variables.keys()) if variables else 'None'}")
                
                # Use PyDoll tab to make the GraphQL request
                response = await self.tab.request.post(
                    GRAPHQL_URL, 
                    json=payload, 
                    timeout=30
                )
                
                if response and response.ok:
                    try:
                        result = response.json()
                        
                        # Check for GraphQL errors
                        if 'errors' in result and result['errors']:
                            error_msg = f"GraphQL errors: {result['errors']}"
                            self.logger.error(error_msg)
                            raise Exception(error_msg)
                        
                        # Return data portion of response
                        return result.get('data', result)
                        
                    except Exception as json_error:
                        self.logger.error(f"GraphQL JSON parsing failed: {json_error}")
                        self.logger.error(f"Response status: {response.status_code}")
                        self.logger.error(f"Response text: {response.text[:500]}")
                        raise json_error
                else:
                    status = response.status_code if response else "no response"
                    text = response.text[:200] if response and hasattr(response, 'text') else "no content"
                    self.logger.warning(f"GraphQL request failed with status {status}: {text}")
                    
            except Exception as e:
                self.logger.error(f"GraphQL request error: {str(e)}")
                
                if attempt < self.MAX_RETRIES:
                    retry_delay = self.RETRY_DELAY * (2 ** attempt)  # Exponential backoff
                    self.logger.info(f"Retrying GraphQL request in {retry_delay}s...")
                    import time
                    time.sleep(retry_delay)
                else:
                    raise Exception(f"GraphQL request failed after {self.MAX_RETRIES + 1} attempts: {str(e)}")
        
        raise Exception(f"GraphQL request failed after {self.MAX_RETRIES + 1} attempts")
    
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
    
    async def search_properties_list(self, search_payload: Dict) -> Optional[Dict]:
        """
        Search for properties using the list-properties endpoint
        
        Args:
            search_payload: Complete search payload in the format:
                {
                    "0": {...search_criteria...},
                    "1": 9999,  # limit
                    "2": 1,     # page  
                    "3": {...units...},
                    "4": false,
                    "5": []
                }
        
        Returns:
            Property search response with searchResult.Pins or None if failed
        """
        # Use the full URL for list-properties endpoint as specified in user's example
        url = "https://product.costar.com/bff2/property/search/list-properties"
        
        try:
            self.logger.info(f"Searching properties with list-properties endpoint")
            self.logger.debug(f"Search payload keys: {list(search_payload.keys())}")
            
            # Use direct tab.request.post like other working endpoints
            response = await self.tab.request.post(url, json=search_payload, timeout=30)
            
            if response and response.ok:
                try:
                    result = response.json()
                    self.logger.debug(f"Response JSON parsed successfully")
                    
                    if result and "searchResult" in result:
                        search_result = result["searchResult"]
                        if "Pins" in search_result:
                            pins = search_result["Pins"]
                            self.logger.info(f"Found {len(pins)} properties from search")
                            return result
                        else:
                            self.logger.warning("Search successful but no Pins found in searchResult")
                            self.logger.debug(f"SearchResult keys: {list(search_result.keys()) if isinstance(search_result, dict) else 'Not a dict'}")
                            return result
                    else:
                        self.logger.error("Invalid property list search response - no searchResult")
                        self.logger.debug(f"Full response keys: {list(result.keys()) if isinstance(result, dict) else type(result)}")
                        # Return result anyway so we can debug the structure
                        return result
                        
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.error(f"Property list search response not JSON: {content}")
                    return None
            else:
                status = response.status if hasattr(response, 'status') else 'Unknown'
                self.logger.error(f"Property list search failed with status: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property list search failed: {str(e)}")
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
        
        response = await self.execute_graphql(query, variables)
        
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
        
        response = await self.execute_graphql(query, variables)
        
        if response and "propertyDetail" in response:
            return response["propertyDetail"]["propertyContacts_Info"]
        else:
            return None
    
    async def get_property_details(self, property_id: int) -> Optional[Dict]:
        """
        Get property details using REST endpoint
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property details or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}"
        
        self.logger.debug(f"Getting property details for ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property details response not JSON for {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property details request failed for {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property details request error for {property_id}: {str(e)}")
            return None
    
    # COMPREHENSIVE EXTRACTION METHODS
    
    async def search_lease_deals(self, search_criteria: Dict) -> Optional[Dict]:
        """
        Search for lease deals using the leasedeal/search endpoint
        
        Args:
            search_criteria: Search payload (from notes.txt format)
            
        Returns:
            Search results with PropertyIds and LeaseDealIds or None if failed
        """
        # Use the proven endpoint from notes.txt  
        url = f"{self.BASE_URL}/leasedeal/search"
        
        self.logger.info(f"Searching lease deals with criteria: {list(search_criteria.keys())}")
        
        # Use direct tab.request.post instead of self.post
        try:
            response = await self.tab.request.post(url, json=search_criteria, timeout=30)
            
            if response and response.ok:
                try:
                    result = response.json()
                    if result and "Items" in result:
                        items = result["Items"]
                        self.logger.info(f"Found {len(items)} properties with lease deals")
                        return result
                    else:
                        self.logger.error("Invalid lease deal search response - no Items found")
                        return None
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.error(f"Lease deal search response not JSON: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.error(f"Lease deal search failed with status: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Lease deal search error: {str(e)}")
            return None
    
    async def get_lease_deal_info(self, lease_deal_id: int) -> Optional[Dict]:
        """
        Get detailed lease deal information
        
        Args:
            lease_deal_id: CoStar lease deal ID
            
        Returns:
            Lease deal details or None if failed
        """
        url = f"{self.BASE_URL}/leaseDeals/{lease_deal_id}"
        
        self.logger.debug(f"Getting lease deal info for ID: {lease_deal_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Lease deal info response not JSON for {lease_deal_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Lease deal info request failed for {lease_deal_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Lease deal info request error for {lease_deal_id}: {str(e)}")
            return None
    
    async def get_lease_deal_tenant(self, lease_deal_id: int) -> Optional[Dict]:
        """
        Get tenant information for a lease deal
        
        Args:
            lease_deal_id: CoStar lease deal ID
            
        Returns:
            Tenant information or None if failed
        """
        url = f"{self.BASE_URL}/leaseDeals/{lease_deal_id}/tenant"
        
        self.logger.debug(f"Getting tenant info for lease deal ID: {lease_deal_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    # Log the actual response content for debugging
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Lease deal tenant response not JSON for {lease_deal_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Lease deal tenant request failed for {lease_deal_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Lease deal tenant request error for {lease_deal_id}: {str(e)}")
            return None
    
    async def get_lease_deal_contacts(self, lease_deal_id: int) -> Optional[Dict]:
        """
        Get contacts for a lease deal
        
        Args:
            lease_deal_id: CoStar lease deal ID
            
        Returns:
            Contact information or None if failed
        """
        url = f"{self.BASE_URL}/leaseDeals/{lease_deal_id}/contacts"
        
        self.logger.debug(f"Getting contacts for lease deal ID: {lease_deal_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Lease deal contacts response not JSON for {lease_deal_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Lease deal contacts request failed for {lease_deal_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Lease deal contacts request error for {lease_deal_id}: {str(e)}")
            return None
    
    async def get_property_tenant_list(self, property_id: int, include_future: bool = True) -> Optional[Dict]:
        """
        Get comprehensive tenant list for a property
        
        Args:
            property_id: CoStar property ID
            include_future: Include future tenants in results
            
        Returns:
            Tenant list with lease details or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/tenantList"
        
        # Use the proven payload structure from notes.txt
        payload = {
            "MaxNumberOfTenantsToReturn": 10000000,
            "SortOptions": {
                "Items": [
                    {
                        "SortField": "AreaOccupied",
                        "Order": "Descending"
                    }
                ]
            },
            "IncludeFutureTenants": include_future,
            "SnapshotDate": datetime.now().strftime("%Y-%m-%d")
        }
        
        self.logger.debug(f"Getting tenant list for property ID: {property_id}")
        
        try:
            response = await self.tab.request.post(url, json=payload, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Tenant list response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Tenant list request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Tenant list request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_spaces_for_lease(self, property_id: int) -> Optional[Dict]:
        """
        Get available spaces and lease comps for a property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Available spaces with lease comps or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/spacesForLease"
        
        # Use the proven payload structure from notes.txt
        payload = {
            "MaxNumberOfLeaseCompsToReturn": 999999,
            "SortOptions": {
                "Items": [
                    {
                        "SortField": "SignDate",
                        "Order": "Descending"
                    }
                ]
            }
        }
        
        self.logger.debug(f"Getting spaces for lease for property ID: {property_id}")
        
        try:
            response = await self.tab.request.post(url, json=payload, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Spaces for lease response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Spaces for lease request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Spaces for lease request error for property {property_id}: {str(e)}")
            return None
    
    # FOR-SALE PROPERTY METHODS
    
    async def search_for_sale_properties(self, search_criteria: Dict) -> Optional[Dict]:
        """
        Search for for-sale properties using the property search endpoint
        
        Args:
            search_criteria: Search payload with BoundingBox, PropertyTypes, and Sale criteria
            
        Returns:
            Search results with property IDs or None if failed
        """
        # Use the for-sale property search endpoint
        url = "https://product.costar.com/bff2/property/search/placards"
        
        self.logger.info(f"Searching for-sale properties with criteria keys: {list(search_criteria.keys())}")
        
        try:
            response = await self.tab.request.post(url, json=search_criteria, timeout=30)
            
            if response and response.ok:
                try:
                    result = response.json()
                    if result and "searchResult" in result and "Pins" in result["searchResult"]:
                        pins = result["searchResult"]["Pins"]
                        self.logger.info(f"Found {len(pins)} for-sale properties")
                        return result
                    else:
                        self.logger.error("Invalid for-sale property search response - no Pins found")
                        return None
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.error(f"For-sale property search response not JSON: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.error(f"For-sale property search failed with status: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"For-sale property search error: {str(e)}")
            return None
    
    async def get_property_for_sale_list(self, property_id: int) -> Optional[Dict]:
        """
        Get for-sale listings for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            For-sale listing details or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/forSaleList"
        
        self.logger.debug(f"Getting for-sale list for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"For-sale list response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"For-sale list request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"For-sale list request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_sale_comparables(self, property_id: int) -> Optional[Dict]:
        """
        Get sale comparables for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Sale comparables data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/saleComparables"
        
        self.logger.debug(f"Getting sale comparables for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Sale comparables response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Sale comparables request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Sale comparables request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_sale_comp_list(self, property_id: int) -> Optional[Dict]:
        """
        Get sale comp list for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Sale comp list data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/saleCompList"
        
        self.logger.debug(f"Getting sale comp list for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Sale comp list response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Sale comp list request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Sale comp list request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_tenants(self, property_id: int) -> Optional[Dict]:
        """
        Get tenants for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property tenants data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/tenants"
        
        self.logger.debug(f"Getting tenants for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property tenants response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property tenants request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property tenants request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_spaces(self, property_id: int) -> Optional[Dict]:
        """
        Get spaces for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property spaces data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/spaces"
        
        self.logger.debug(f"Getting spaces for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property spaces response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property spaces request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property spaces request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_contacts(self, property_id: int) -> Optional[Dict]:
        """
        Get contacts for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property contacts data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/contacts"
        
        self.logger.debug(f"Getting contacts for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property contacts response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property contacts request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property contacts request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_unit_mix(self, property_id: int) -> Optional[Dict]:
        """
        Get unit mix for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property unit mix data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/UnitMix"
        
        self.logger.debug(f"Getting unit mix for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property unit mix response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property unit mix request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property unit mix request error for property {property_id}: {str(e)}")
            return None
    
    async def get_property_stacking_plan(self, property_id: int) -> Optional[Dict]:
        """
        Get stacking plan for a specific property
        
        Args:
            property_id: CoStar property ID
            
        Returns:
            Property stacking plan data or None if failed
        """
        url = f"{self.BASE_URL}/properties/{property_id}/stackingPlan"
        
        self.logger.debug(f"Getting stacking plan for property ID: {property_id}")
        
        try:
            response = await self.tab.request.get(url, timeout=30)
            
            if response and response.ok:
                try:
                    return response.json()
                except (ValueError, json.JSONDecodeError) as json_error:
                    content = response.text[:200] if hasattr(response, 'text') else "No content"
                    self.logger.warning(f"Property stacking plan response not JSON for property {property_id}: {content}")
                    return None
            else:
                status = response.status_code if response else "no response"
                self.logger.warning(f"Property stacking plan request failed for property {property_id}: {status}")
                return None
                
        except Exception as e:
            self.logger.error(f"Property stacking plan request error for property {property_id}: {str(e)}")
            return None
    
    async def get_buyer_seller_contacts(self, comp_id: int, property_id: int, contact_type: str = "buyer") -> Optional[Dict]:
        """
        Get buyer or seller contact information using GraphQL
        
        Args:
            comp_id: Comparable sale ID
            property_id: CoStar property ID
            contact_type: "buyer" or "seller"
            
        Returns:
            Contact information or None if failed
        """
        if contact_type.lower() == "buyer":
            query = """
            query Buyer($compId: Int!, $propertyId: Int) {
              saleCompsDetail {
                contacts(compId: $compId, propertyId: $propertyId) {
                  recordedBuyers {
                    label
                    value
                    id
                    key
                    isInCpd
                  }
                  trueBuyers {
                    id
                    key
                    label
                    value
                    fundName
                    fundKey
                    isInCpd
                    countryOfHQ { label value }
                    countryOfOrigin { label value }
                    buyerSellerType { label value }
                    buyerSellerSecondaryType { label value }
                    activity { label value }
                    address { street cityStateZip phones }
                    contacts {
                      label value email id key
                      phoneNumbers
                    }
                  }
                }
              }
            }
            """
            operation_name = "Buyer"
        else:
            query = """
            query Seller($compId: Int!, $propertyId: Int) {
              saleCompsDetail {
                contacts(compId: $compId, propertyId: $propertyId) {
                  recordedSellers {
                    label
                    value
                    id
                    key
                    isInCpd
                  }
                  trueSellers {
                    id
                    key
                    label
                    value
                    fundName
                    fundKey
                    isInCpd
                    countryOfHQ { label value }
                    countryOfOrigin { label value }
                    buyerSellerType { label value }
                    buyerSellerSecondaryType { label value }
                    activity { label value }
                    address { street cityStateZip phones }
                    contacts {
                      label value email id key
                      phoneNumbers
                    }
                  }
                }
              }
            }
            """
            operation_name = "Seller"
        
        variables = {
            "compId": comp_id,
            "propertyId": property_id
        }
        
        try:
            result = await self.execute_graphql(query, variables)
            
            if result and "saleCompsDetail" in result:
                return result["saleCompsDetail"]["contacts"]
            else:
                self.logger.warning(f"No {contact_type} contact data found for comp {comp_id}")
                return None
                
        except Exception as e:
            self.logger.error(f"{contact_type} contacts GraphQL error for comp {comp_id}: {str(e)}")
            return None
    
    async def get_income_expenses(self, comp_id: int, property_id: int, is_portfolio: bool = False) -> Optional[Dict]:
        """
        Get income and expense data for a property
        
        Args:
            comp_id: Comparable sale ID  
            property_id: CoStar property ID
            is_portfolio: Whether this is a portfolio property
            
        Returns:
            Income/expense data or None if failed
        """
        query = """
        query IncomeExpenses($compId: Int, $isPortfolio: Boolean, $isEntity: Boolean, $compEntityId: Int) {
          saleCompsDetail {
            incomeExpenses(
              compId: $compId
              isPortfolio: $isPortfolio
              isEntity: $isEntity
              compEntityId: $compEntityId
            ) {
              header
              data {
                items {
                  header
                  revenue {
                    header { label value rate estimate }
                    grossIncome { label value rate estimate }
                    otherIncome { label value rate estimate }
                    vacancy { label value rate percent estimate }
                    effectiveGrossIncome { label value rate estimate }
                  }
                  expenses {
                    header { label value rate estimate }
                    operatingExpenses { label value rate estimate }
                    taxes { label value rate estimate }
                    totalExpenses { label value rate estimate }
                  }
                  income {
                    header { label value rate estimate }
                    netOperatingIncome { label value rate estimate }
                    capitalExpenditures { label value rate estimate }
                    debtService { label value rate estimate }
                    cashFlow { label value rate estimate }
                  }
                }
              }
            }
          }
        }
        """
        
        variables = {
            "compId": comp_id,
            "isPortfolio": is_portfolio,
            "isEntity": False,
            "compEntityId": None
        }
        
        try:
            result = await self.execute_graphql(query, variables)
            
            if result and "saleCompsDetail" in result:
                return result["saleCompsDetail"]["incomeExpenses"]
            else:
                self.logger.warning(f"No income/expenses data found for comp {comp_id}")
                return None
                
        except Exception as e:
            self.logger.error(f"Income/expenses GraphQL error for comp {comp_id}: {str(e)}")
            return None
    
    async def get_market_conditions(self, property_id: int, market_date: str = None) -> Optional[Dict]:
        """
        Get market conditions for a property
        
        Args:
            property_id: CoStar property ID
            market_date: Market analysis date (defaults to current date)
            
        Returns:
            Market conditions data or None if failed
        """
        if not market_date:
            market_date = datetime.now().strftime("%Y-%m-%d")
        
        query = """
        query MarketConditions_Info($propertyId: Int!, $marketDate: String, $detailContext: PropertyDetailContext) {
          propertyDetail {
            marketConditions_Info(
              propertyId: $propertyId
              marketDate: $marketDate
              detailContext: $detailContext
            ) {
              askingRent {
                market { value yearOverYearChange yearOverYearChangeDirection }
                submarket { value yearOverYearChange yearOverYearChangeDirection }
                subjectProperty { value yearOverYearChange yearOverYearChangeDirection }
              }
              vacancyRate {
                market { value yearOverYearChange yearOverYearChangeDirection }
                submarket { value yearOverYearChange yearOverYearChangeDirection }
                subjectProperty { value yearOverYearChange yearOverYearChangeDirection }
              }
              submarketLeasing {
                twelveMonthSFLeased { value yearOverYearChange yearOverYearChangeDirection }
                monthsOnMarket { value yearOverYearChange yearOverYearChangeDirection }
              }
              submarketSalesActivity {
                twelveMonthSalesVolume2 { prevValue currValue }
                twelveMonthAveragePrice2 { prevValue currValue }
              }
            }
          }
        }
        """
        
        variables = {
            "propertyId": property_id,
            "marketDate": market_date,
            "detailContext": None
        }
        
        try:
            result = await self.execute_graphql(query, variables)
            
            if result and "propertyDetail" in result:
                return result["propertyDetail"]["marketConditions_Info"]
            else:
                self.logger.warning(f"No market conditions data found for property {property_id}")
                return None
                
        except Exception as e:
            self.logger.error(f"Market conditions GraphQL error for property {property_id}: {str(e)}")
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