#!/usr/bin/env python3
"""
Simple runner script for CoStar API Monitor

This script provides an easy way to start the CoStar API monitoring session.
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to Python path so we can import from project root
sys.path.append(str(Path(__file__).parent.parent))

from costar_api_monitoring.costar_api_monitor import main

if __name__ == "__main__":
    print("🔍 CoStar API Network Monitor")
    print("=" * 50)
    print("This tool will monitor and document CoStar's API calls")
    print()
    print("Prerequisites:")
    print("✓ Make sure COSTAR_USERNAME and COSTAR_PW are set in .env file")
    print("✓ Chrome browser will open automatically") 
    print()
    print("Process:")
    print("1. 🔐 Login form will be auto-filled")
    print("2. 📱 Scan QR code when prompted")
    print("3. 🔍 Network monitoring starts when you reach /home/")
    print("4. 👆 Browse CoStar normally - JSON API calls are logged")
    print("5. 💾 Data saved automatically to sessions/ folder")
    print("6. ⏹️  Press Ctrl+C to stop and generate API documentation")
    print()
    print("Output:")
    print("• Live JSON API request/response logging in console")
    print("• Complete API catalog with examples (JSON endpoints only)")
    print("• Structured JSON data files for further analysis")
    print("• Markdown documentation with API examples")
    print()
    print("-" * 50)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n" + "=" * 50)
        print("🎉 API monitoring session completed!")
        print()
        print("Generated Files:")
        print("• requests_*.json - All captured requests")
        print("• responses_*.json - All captured responses") 
        print("• request_response_map_*.json - Request/response correlation")
        print("• discovered_endpoints_*.txt - Endpoint summary")
        print("• api_documentation_*.md - Complete API documentation")
        print()
        print("📁 Check costar_api_monitoring/sessions/ for your captured data")
        print("📋 Open the .md file for human-readable API documentation")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print()
        print("🔧 Troubleshooting:")
        print("1. Check your .env file has correct COSTAR_USERNAME and COSTAR_PW")
        print("2. Make sure Chrome is installed and accessible")
        print("3. Ensure you have network connectivity")
        print("4. Try running again - sometimes login timing issues occur")
        print()
        print("💡 If problems persist, check costar_api_monitor.log for details")