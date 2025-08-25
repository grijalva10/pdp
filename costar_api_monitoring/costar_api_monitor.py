#!/usr/bin/env python3
"""
CoStar API Network Monitor

This script logs into CoStar and monitors all network requests to product.costar.com/*
to map out their API endpoints and capture request/response data for documentation.

Usage:
    python run_api_monitor.py

The script will:
1. Login to CoStar using existing credentials
2. Enable network monitoring 
3. Wait for user to manually browse CoStar
4. Log all product.costar.com/* API calls in real-time
5. Generate API documentation on exit
"""

import os
import json
import logging
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Set
from functools import partial
from urllib.parse import urlparse

from dotenv import load_dotenv
from pydoll.browser import Chrome
from pydoll.protocol.network.events import NetworkEvent

# Load environment variables
load_dotenv()


class CoStarAPIMonitor:
    """
    CoStar API Network Monitor
    
    Logs into CoStar and passively monitors all network traffic to product.costar.com/*
    to discover and document API endpoints, parameters, and response structures.
    """
    
    def __init__(self) -> None:
        # Load credentials from environment
        self.username: str = os.getenv('COSTAR_USERNAME')
        self.password: str = os.getenv('COSTAR_PW')
        
        if not self.username or not self.password:
            raise ValueError("COSTAR_USERNAME and COSTAR_PW environment variables must be set")
        
        # CoStar URLs and selectors
        self.LOGIN_URL = "https://product.costar.com/"
        self.HOME_URL = "https://product.costar.com/home/"
        self.LOGIN_FORM_ID = "signinform"
        self.USERNAME_INPUT_ID = "username"
        self.PASSWORD_INPUT_ID = "password"
        self.LOGIN_BUTTON_ID = "loginButton"
        
        # Timing settings
        self.FORM_LOAD_TIMEOUT = 10
        self.ELEMENT_TIMEOUT = 5
        self.URL_CHECK_INTERVAL = 2
        
        # Browser components
        self.browser: Optional[Chrome] = None
        self.tab: Optional[Any] = None
        
        # Monitoring data
        self.monitored_requests: List[Dict[str, Any]] = []
        self.monitored_responses: List[Dict[str, Any]] = []
        self.discovered_endpoints: Set[str] = set()
        self.request_response_map: Dict[str, Dict[str, Any]] = {}
        
        # Session management
        self.session_id: Optional[str] = None
        self.session_dir: Optional[Path] = None
        
        # Setup logging
        self.setup_logging()
        self.logger.info("CoStar API Monitor initialized")
    
    def setup_logging(self) -> None:
        """Configure logging for the application"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('costar_api_monitor.log')
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def create_session_directory(self) -> None:
        """Create a unique session directory for this monitoring session"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_id = f"api_monitoring_{timestamp}"
        self.session_dir = Path("costar_api_monitoring") / "sessions" / self.session_id
        self.session_dir.mkdir(parents=True, exist_ok=True)
        
        # Create subdirectories
        (self.session_dir / "requests").mkdir(exist_ok=True)
        (self.session_dir / "responses").mkdir(exist_ok=True)
        (self.session_dir / "documentation").mkdir(exist_ok=True)
        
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
                    await asyncio.sleep(3)  # Wait a bit before starting monitoring
                    break
                
                await asyncio.sleep(self.URL_CHECK_INTERVAL)
                
            except Exception as e:
                self.logger.error(f"Error checking current URL: {e}")
                await asyncio.sleep(self.URL_CHECK_INTERVAL)
    
    def is_costar_api_request(self, url: str) -> bool:
        """Check if the request is to a CoStar product API endpoint"""
        parsed_url = urlparse(url)
        return parsed_url.hostname and 'product.costar.com' in parsed_url.hostname
    
    def is_json_content(self, headers: Dict[str, Any]) -> bool:
        """Check if the request/response has JSON content type"""
        content_type = headers.get('content-type', headers.get('Content-Type', ''))
        return 'application/json' in content_type.lower()
    
    async def handle_request_sent(self, tab, event) -> None:
        """Handle network request sent events - only log JSON API requests"""
        try:
            request_data = event['params']['request']
            url = request_data.get('url', '')
            
            # Filter for CoStar product API requests only
            if not self.is_costar_api_request(url):
                return
            
            headers = request_data.get('headers', {})
            method = request_data.get('method', 'GET')
            
            # Only log requests that involve JSON content
            # Check if request has JSON content-type OR if it's likely an API endpoint
            is_json_request = (
                self.is_json_content(headers) or 
                '/api/' in url or 
                '/bff' in url or 
                '/pds/' in url or
                method in ['POST', 'PUT', 'PATCH']  # These methods often carry JSON
            )
            
            if not is_json_request:
                return
                
            request_id = event['params']['requestId']
            
            # Log the request
            request_info = {
                'request_id': request_id,
                'timestamp': datetime.now().isoformat(),
                'method': method,
                'url': url,
                'headers': headers,
                'post_data': request_data.get('postData', None)
            }
            
            self.monitored_requests.append(request_info)
            self.discovered_endpoints.add(f"{method} {url}")
            
            # Initialize mapping for request-response correlation
            self.request_response_map[request_id] = {
                'request': request_info,
                'response': None,
                'response_body': None
            }
            
            self.logger.info(f"REQUEST: {method} {url}")
            
        except Exception as e:
            self.logger.error(f"Error handling request: {e}")
    
    async def handle_response_received(self, tab, event) -> None:
        """Handle network response received events - only log JSON API responses"""
        try:
            response_data = event['params']['response']
            url = response_data.get('url', '')
            request_id = event['params']['requestId']
            
            # Only process responses for requests we're already tracking
            if request_id not in self.request_response_map:
                return
            
            # Filter for CoStar product API responses only
            if not self.is_costar_api_request(url):
                return
            
            headers = response_data.get('headers', {})
            mime_type = response_data.get('mimeType', '')
            status = response_data.get('status', 0)
            
            # Only log responses with JSON content
            if not (self.is_json_content(headers) or 'json' in mime_type.lower()):
                # Remove from tracking if response isn't JSON
                if request_id in self.request_response_map:
                    del self.request_response_map[request_id]
                return
            
            # Log the response
            response_info = {
                'request_id': request_id,
                'timestamp': datetime.now().isoformat(),
                'url': url,
                'status': status,
                'status_text': response_data.get('statusText', ''),
                'headers': headers,
                'mime_type': mime_type
            }
            
            self.monitored_responses.append(response_info)
            
            # Update request-response mapping
            if request_id in self.request_response_map:
                self.request_response_map[request_id]['response'] = response_info
            
            self.logger.info(f"RESPONSE: {status} {url}")
            
            # Try to get response body for successful JSON responses
            if status == 200:
                try:
                    response_body = await tab.get_network_response_body(request_id)
                    if response_body:
                        # Store response body
                        if request_id in self.request_response_map:
                            self.request_response_map[request_id]['response_body'] = response_body
                        
                        self.logger.debug(f"Captured JSON response body for {url} ({len(response_body)} chars)")
                        
                except Exception as body_error:
                    self.logger.debug(f"Could not get response body for {url}: {body_error}")
            
        except Exception as e:
            self.logger.error(f"Error handling response: {e}")
    
    async def start_network_monitoring(self) -> None:
        """Enable network monitoring and register event handlers"""
        self.logger.info("Starting network monitoring...")
        
        # Enable network events
        await self.tab.enable_network_events()
        
        # Register event handlers
        await self.tab.on(
            NetworkEvent.REQUEST_WILL_BE_SENT, 
            partial(self.handle_request_sent, self.tab)
        )
        
        await self.tab.on(
            NetworkEvent.RESPONSE_RECEIVED, 
            partial(self.handle_response_received, self.tab)
        )
        
        self.logger.info("Network monitoring is now active!")
        self.logger.info("Only JSON API calls to product.costar.com/* will be logged")
        self.logger.info("Static assets (images, CSS, JS files) will be ignored")
        self.logger.info("Browse CoStar normally - the script will capture API data")
        self.logger.info("Press Ctrl+C when done to generate API documentation")
    
    async def save_monitoring_data(self) -> None:
        """Save all captured monitoring data to session directory"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save requests
        requests_file = self.session_dir / f"requests_{timestamp}.json"
        with open(requests_file, 'w', encoding='utf-8') as f:
            json.dump(self.monitored_requests, f, indent=2, default=str)
        
        # Save responses
        responses_file = self.session_dir / f"responses_{timestamp}.json"
        with open(responses_file, 'w', encoding='utf-8') as f:
            json.dump(self.monitored_responses, f, indent=2, default=str)
        
        # Save request-response mapping
        mapping_file = self.session_dir / f"request_response_map_{timestamp}.json"
        with open(mapping_file, 'w', encoding='utf-8') as f:
            json.dump(self.request_response_map, f, indent=2, default=str)
        
        # Save discovered endpoints summary
        endpoints_file = self.session_dir / f"discovered_endpoints_{timestamp}.txt"
        with open(endpoints_file, 'w', encoding='utf-8') as f:
            f.write("CoStar API Endpoints Discovered\n")
            f.write("=" * 50 + "\n\n")
            for endpoint in sorted(self.discovered_endpoints):
                f.write(f"{endpoint}\n")
        
        self.logger.info(f"💾 Monitoring data saved to: {self.session_dir}")
    
    def generate_api_documentation(self) -> None:
        """Generate comprehensive API documentation from captured data"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        doc_file = self.session_dir / "documentation" / f"api_documentation_{timestamp}.md"
        
        with open(doc_file, 'w', encoding='utf-8') as f:
            f.write("# CoStar API Documentation\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Session: {self.session_id}\n\n")
            
            f.write(f"## Summary\n\n")
            f.write(f"- **Total Requests**: {len(self.monitored_requests)}\n")
            f.write(f"- **Total Responses**: {len(self.monitored_responses)}\n")
            f.write(f"- **Unique Endpoints**: {len(self.discovered_endpoints)}\n\n")
            
            f.write("## Discovered API Endpoints\n\n")
            for endpoint in sorted(self.discovered_endpoints):
                f.write(f"- `{endpoint}`\n")
            
            f.write("\n## Request/Response Details\n\n")
            
            # Group by endpoint for better organization
            endpoint_examples = {}
            for req_id, mapping in self.request_response_map.items():
                if mapping['request'] and mapping['response']:
                    method = mapping['request']['method']
                    url = mapping['request']['url']
                    endpoint_key = f"{method} {url}"
                    
                    if endpoint_key not in endpoint_examples:
                        endpoint_examples[endpoint_key] = []
                    
                    endpoint_examples[endpoint_key].append(mapping)
            
            for endpoint, examples in endpoint_examples.items():
                f.write(f"### {endpoint}\n\n")
                
                # Show first example
                example = examples[0]
                
                f.write("**Request Headers:**\n```json\n")
                json.dump(example['request'].get('headers', {}), f, indent=2)
                f.write("\n```\n\n")
                
                if example['request'].get('post_data'):
                    f.write("**Request Body:**\n```json\n")
                    try:
                        post_data = json.loads(example['request']['post_data'])
                        json.dump(post_data, f, indent=2)
                    except:
                        f.write(example['request']['post_data'])
                    f.write("\n```\n\n")
                
                f.write("**Response Headers:**\n```json\n")
                json.dump(example['response'].get('headers', {}), f, indent=2)
                f.write("\n```\n\n")
                
                if example.get('response_body'):
                    f.write("**Response Body (sample):**\n```json\n")
                    try:
                        response_data = json.loads(example['response_body'])
                        # Truncate large responses
                        json.dump(response_data, f, indent=2)
                    except:
                        f.write(example['response_body'][:1000] + "..." if len(example['response_body']) > 1000 else example['response_body'])
                    f.write("\n```\n\n")
                
                f.write("---\n\n")
        
        self.logger.info(f"📋 API documentation generated: {doc_file}")
    
    def print_monitoring_stats(self) -> None:
        """Print monitoring session statistics"""
        self.logger.info("=" * 60)
        self.logger.info("COSTAR API MONITORING STATISTICS")
        self.logger.info("=" * 60)
        self.logger.info(f"Session ID: {self.session_id}")
        self.logger.info(f"Total Requests Monitored: {len(self.monitored_requests)}")
        self.logger.info(f"Total Responses Captured: {len(self.monitored_responses)}")
        self.logger.info(f"Unique API Endpoints Discovered: {len(self.discovered_endpoints)}")
        self.logger.info(f"Request-Response Pairs: {len(self.request_response_map)}")
        self.logger.info(f"Session Data Saved To: {self.session_dir}")
        self.logger.info("=" * 60)
    
    async def cleanup(self) -> None:
        """Clean up resources and save final data"""
        try:
            await self.save_monitoring_data()
            self.generate_api_documentation()
            self.print_monitoring_stats()
            self.logger.info(f"API monitoring session completed. Data saved to: {self.session_dir}")
            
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
                
                # Start network monitoring
                await self.start_network_monitoring()
                
                # Keep monitoring until user interrupts
                try:
                    while True:
                        await asyncio.sleep(1)
                        
                        # Periodic saves every 30 seconds
                        if len(self.monitored_requests) > 0 and len(self.monitored_requests) % 10 == 0:
                            await self.save_monitoring_data()
                            
                except KeyboardInterrupt:
                    self.logger.info("\nMonitoring stopped by user")
                    
        except KeyboardInterrupt:
            self.logger.info("Monitoring stopped by user")
        except Exception as e:
            self.logger.error(f"Script execution failed: {e}")
            raise
        finally:
            await self.cleanup()


async def main() -> None:
    """Main entry point for CoStar API Monitor"""
    monitor = CoStarAPIMonitor()
    await monitor.run()


if __name__ == "__main__":
    asyncio.run(main())