#!/usr/bin/env python3
"""
Simple runner script for CoStar Monitor
"""

import asyncio
from costar_monitor import main

if __name__ == "__main__":
    print("CoStar Network Monitor")
    print("=" * 50)
    print("✓ Make sure COSTAR_USERNAME and COSTAR_PW are set in .env file")
    print("✓ Chrome browser will open automatically") 
    print("✓ Login form will be auto-filled")
    print("✓ Scan QR code when prompted")
    print("✓ Network monitoring starts when you reach /home/")
    print("✓ Data saved every 30 seconds to sessions/ folder")
    print("✓ Press Ctrl+C to stop and save final data")
    print("-" * 50)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n")
        print("=" * 50)
        print("Monitoring stopped by user.")
        print("All data has been saved to the session directory.")
        print("Check the sessions/ folder for your captured network data.")
    except Exception as e:
        print(f"\nError: {e}")
        print("\nTroubleshooting:")
        print("1. Check your .env file has correct credentials")
        print("2. Make sure Chrome is installed")
        print("3. Try running again")