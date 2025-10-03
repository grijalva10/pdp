#!/usr/bin/env python3
"""
CoStar Session Manager - Authentication and Session Persistence

Handles the complex CoStar login process including QR code authentication
and maintains session state for all workflow operations.

Business Value:
- Reliable authentication for daily data collection
- Session persistence to avoid repeated QR code scans
- Graceful handling of authentication failures
- Foundation for all broker intelligence workflows

Authentication Flow:
1. Navigate to CoStar login page
2. Fill username/password from environment variables
3. Wait for user to scan QR code on mobile device
4. Detect successful authentication and home page access
5. Enable network monitoring for API request capture
6. Maintain session for multiple workflow executions
"""

import os
import asyncio
import json
import logging
from typing import Optional
from pathlib import Path
from datetime import datetime, timedelta

from pydoll.browser import Chrome
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CoStarSessionManager:
    """
    Manages CoStar authentication and session lifecycle
    
    Based on existing patterns from lease_deals.py
    but enhanced for production reliability and multi-workflow support.
    """
    
    def __init__(self):
        """
        Initialize session manager with:
        - CoStar credentials from environment variables
        - Browser automation setup (PyDoll Chrome)
        - Login form selectors and timeouts
        - Session validation endpoints
        - Network monitoring configuration
        """
        # Load credentials from environment
        self.username = os.getenv('COSTAR_USERNAME')
        self.password = os.getenv('COSTAR_PW')
        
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
        self.QR_CODE_TIMEOUT = 300  # 5 minutes for QR code scanning
        
        # Session state
        self.browser: Optional[Chrome] = None
        self.tab: Optional[object] = None
        self.is_authenticated = False
        self.session_start_time: Optional[datetime] = None
        
        # Logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    async def run_with_session(self, workflow_callback):
        """
        Run workflow with authenticated CoStar session
        
        Args:
            workflow_callback: Async function to call with authenticated tab
        
        This manages the entire browser lifecycle and authentication
        """
        try:
            self.logger.info("Starting CoStar session...")
            self.browser = Chrome()
            
            async with self.browser:
                self.tab = await self.browser.start()
                
                # Authenticate
                auth_success = await self._authenticate()
                if not auth_success:
                    raise Exception("CoStar authentication failed")
                
                # Run the workflow with authenticated session
                self.logger.info("Session ready - executing workflow...")
                result = await workflow_callback(self.tab)
                
                self.logger.info("Workflow completed successfully")
                return result
                
        except Exception as e:
            self.logger.error(f"Session execution failed: {str(e)}")
            raise
        finally:
            # Browser cleanup happens automatically with async context manager
            self.is_authenticated = False
            if self.session_start_time:
                duration = datetime.now() - self.session_start_time
                self.logger.info(f"Session duration: {duration}")
    
    def _get_cookie_file_path(self) -> Path:
        """Get path to cookie storage file following existing patterns"""
        session_dir = Path("session")
        session_dir.mkdir(exist_ok=True)
        return session_dir / "costar_cookies.json"
    
    async def _load_session_cookies(self) -> list:
        """Load cookies from file and return as CookieParam list"""
        try:
            cookie_file = self._get_cookie_file_path()
            if not cookie_file.exists():
                return []
            
            with open(cookie_file, 'r') as f:
                cookie_data = json.load(f)
            
            # Verify username match
            if cookie_data.get('username') != self.username:
                self.logger.info("Cookie file is for different username, ignoring")
                return []
            
            # Check age (7 day expiry)
            saved_at = datetime.fromisoformat(cookie_data['saved_at'])
            if datetime.now() - saved_at > timedelta(days=7):
                self.logger.info("Cookies are too old, ignoring")
                return []
            
            # Convert to CookieParam format
            from pydoll.protocol.network.types import CookieParam
            cookies = []
            for cookie_dict in cookie_data['cookies']:
                # Only include required fields, handle missing ones gracefully
                cookie_param = CookieParam(
                    name=cookie_dict['name'],
                    value=cookie_dict['value'],
                    domain=cookie_dict.get('domain'),
                    path=cookie_dict.get('path', '/'),
                    secure=cookie_dict.get('secure', False),
                    httpOnly=cookie_dict.get('httpOnly', False)
                )
                cookies.append(cookie_param)
            
            self.logger.info(f"Loaded {len(cookies)} cookies from file")
            return cookies
        except Exception as e:
            self.logger.warning(f"Failed to load cookies: {str(e)}")
            return []
    
    async def _save_session_cookies(self) -> None:
        """Save current browser cookies to file"""
        try:
            cookies = await self.browser.get_cookies()
            
            # Handle cookies as dictionaries (PyDoll returns dict objects)
            cookie_list = []
            for cookie in cookies:
                # Cookie is already a dictionary from PyDoll
                if isinstance(cookie, dict):
                    cookie_dict = {
                        'name': cookie.get('name'),
                        'value': cookie.get('value'),
                        'domain': cookie.get('domain'),
                        'path': cookie.get('path', '/'),
                        'secure': cookie.get('secure', False),
                        'httpOnly': cookie.get('httpOnly', False),
                        'expires': cookie.get('expires', None)
                    }
                else:
                    # Fallback for object format (if ever needed)
                    cookie_dict = {
                        'name': getattr(cookie, 'name', None),
                        'value': getattr(cookie, 'value', None),
                        'domain': getattr(cookie, 'domain', None),
                        'path': getattr(cookie, 'path', '/'),
                        'secure': getattr(cookie, 'secure', False),
                        'httpOnly': getattr(cookie, 'httpOnly', False),
                        'expires': getattr(cookie, 'expires', None)
                    }
                cookie_list.append(cookie_dict)
            
            cookie_data = {
                'cookies': cookie_list,
                'saved_at': datetime.now().isoformat(),
                'username': self.username
            }
            
            cookie_file = self._get_cookie_file_path()
            with open(cookie_file, 'w') as f:
                json.dump(cookie_data, f, indent=2, default=str)
            
            self.logger.info(f"Saved {len(cookie_list)} cookies to {cookie_file}")
        except Exception as e:
            self.logger.warning(f"Failed to save cookies: {str(e)}")
    
    async def _try_restore_session(self) -> bool:
        """Try to restore session using saved cookies"""
        try:
            self.logger.info("Attempting to restore session from saved cookies...")
            
            # Load cookies from file
            cookies = await self._load_session_cookies()
            if not cookies:
                self.logger.info("No valid cookies found, proceeding with login")
                return False
            
            # Set cookies in browser
            await self.browser.set_cookies(cookies)
            
            # Validate by checking protected page
            await self.tab.go_to(self.HOME_URL)
            await asyncio.sleep(3)  # Wait for potential redirect
            
            # Check if we're still authenticated (using same logic as existing auth)
            result = await self.tab.execute_script("return window.location.href;")
            
            # Handle CDP response structure (copied from existing code)
            if isinstance(result, dict):
                if 'result' in result and 'result' in result['result']:
                    current_url = result['result']['result']['value']
                elif 'result' in result:
                    current_url = str(result['result'])
                else:
                    current_url = str(result)
            else:
                current_url = str(result)
            
            if self.HOME_URL in current_url:
                self.logger.info("Session successfully restored from cookies!")
                self.is_authenticated = True
                self.session_start_time = datetime.now()
                
                # Navigate away from homepage to avoid telemetry (copied from existing code)
                self.logger.info("Navigating to Lease Comps page to avoid homepage telemetry...")
                await self.tab.go_to("https://product.costar.com/LeaseComps/Search/Index/US")
                await asyncio.sleep(3)  # Wait for page to load
                
                self.logger.info("CoStar session is ready via cookie restoration...")
                
                # Wait a bit before making API requests (from existing code)
                await asyncio.sleep(5)
                
                return True
            else:
                self.logger.info("Cookie validation failed, proceeding with login")
                return False
                
        except Exception as e:
            self.logger.warning(f"Cookie restoration failed: {str(e)}")
            return False
    
    async def _authenticate(self):
        """
        Complete CoStar login process within the browser context
        
        Returns:
            True if authentication successful, False otherwise
        """
        try:
            self.logger.info("Starting CoStar authentication...")
            
            # NEW: Try restoring session from saved cookies first
            if await self._try_restore_session():
                return True
            
            # EXISTING: Navigate to login page
            self.logger.info("Navigating to CoStar login page...")
            await self.tab.go_to(self.LOGIN_URL)
            
            # Wait for login form to load
            form = await self.tab.find(id=self.LOGIN_FORM_ID, timeout=self.FORM_LOAD_TIMEOUT)
            if not form:
                raise Exception("Login form not found")
            
            # Fill in credentials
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
                raise Exception("Username field not found")
            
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
                raise Exception("Password field not found")
            
            # Submit login form
            self.logger.info("Submitting login form...")
            login_button = await self.tab.find(id=self.LOGIN_BUTTON_ID, timeout=self.ELEMENT_TIMEOUT)
            if login_button:
                await login_button.click()
            else:
                raise Exception("Login button not found")
            
            # Wait for QR code or direct login success
            self.logger.info("Waiting for QR code scan or authentication...")
            self.logger.info("Please scan the QR code on your mobile device if prompted")
            
            # Monitor URL changes for successful authentication
            auth_timeout = self.QR_CODE_TIMEOUT
            check_interval = self.URL_CHECK_INTERVAL
            elapsed_time = 0
            
            while elapsed_time < auth_timeout:
                try:
                    # Get current URL using execute_script (exact lease_deals.py pattern)
                    result = await self.tab.execute_script("return window.location.href;")
                    
                    # Handle CDP response structure properly (from lease_deals.py)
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
                    
                    # Check for successful authentication (exact lease_deals.py pattern)
                    if self.HOME_URL in current_url:
                        self.logger.info("Successfully logged in! Home page detected.")
                        self.is_authenticated = True
                        self.session_start_time = datetime.now()
                        
                        # Navigate away from homepage to avoid heavy telemetry monitoring
                        self.logger.info("Navigating to Lease Comps page to avoid homepage telemetry...")
                        await self.tab.go_to("https://product.costar.com/LeaseComps/Search/Index/US")
                        await asyncio.sleep(3)  # Wait for page to load
                        
                        self.logger.info("CoStar session is ready - starting data extraction...")
                        
                        # Wait a bit before making API requests (from lease_deals.py)
                        await asyncio.sleep(5)
                        
                        # NEW: Save cookies for next time
                        await self._save_session_cookies()
                        
                        return True
                    
                except Exception as e:
                    self.logger.warning(f"Error checking URL: {str(e)}")
                    current_url = "unknown"
                
                await asyncio.sleep(check_interval)
                elapsed_time += check_interval
                
                if elapsed_time % 10 == 0:  # Log every 10 seconds with URL
                    self.logger.info(f"Still waiting for authentication... ({elapsed_time}/{auth_timeout}s) - URL: {current_url}")
            
            # Timeout reached
            self.logger.error("Authentication timeout - QR code not scanned within time limit")
            return False
            
        except Exception as e:
            self.logger.error(f"Authentication failed: {str(e)}")
            return False
    
    def get_session_info(self):
        """
        Get current session information for logging/monitoring
        """
        return {
            "authenticated": self.is_authenticated,
            "session_start": self.session_start_time.isoformat() if self.session_start_time else None,
            "username": self.username,
            "browser_active": self.browser is not None
        }