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
import logging
from typing import Optional
from pathlib import Path
from datetime import datetime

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
    
    async def _authenticate(self):
        """
        Complete CoStar login process within the browser context
        
        Returns:
            True if authentication successful, False otherwise
        """
        try:
            self.logger.info("Starting CoStar authentication...")
            
            # Navigate to login page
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