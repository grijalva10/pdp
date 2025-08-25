#!/usr/bin/env python3
"""
Test script for the Lease Deals Collector
"""

import os
import json
import asyncio
from dotenv import load_dotenv

load_dotenv()

# Set dummy credentials for testing
os.environ['COSTAR_USERNAME'] = 'test_user'
os.environ['COSTAR_PW'] = 'test_password'

from lease_deals import LeaseDealsCollector

async def test_configuration():
    """Test the lease deals collector configuration"""
    print("Lease Deals Collector Configuration Test")
    print("=" * 50)
    
    collector = LeaseDealsCollector()
    
    print(f"Search URL: {collector.SEARCH_URL}")
    print(f"Lease Deal URL: {collector.LEASE_DEAL_URL}")
    print(f"Session ID will be: lease_deals_[timestamp]")
    
    # Test search payload
    print(f"\nSearch Payload:")
    print(json.dumps(collector.search_payload, indent=2))
    
    print(f"\nFile Structure will be:")
    print("lease_deals_sessions/")
    print("  lease_deals_[timestamp]/")
    print("    lease_deals/")
    print("      lease_deal_{id}_{timestamp}.json")
    print("    contacts/")
    print("      contacts_{id}_{timestamp}.json")
    print("    logs/")
    print("    search_results_{timestamp}.json")
    print("    all_lease_deals_{timestamp}.json")
    print("    all_contacts_{timestamp}.json")
    print("    summary_{timestamp}.txt")

async def test_workflow():
    """Test the expected workflow without actually running it"""
    print(f"\nExpected Workflow:")
    print("1. Login to CoStar (same as costar_monitor.py)")
    print("2. POST to /pds/leasedeal/search with Irvine, CA payload")
    print("3. Extract LeaseDealIds from response Items array")
    print("4. For each LeaseDealId:")
    print("   - GET /pds/leaseDeals/{id} (lease deal details)")
    print("   - GET /pds/leaseDeals/{id}/contacts (contact info)")
    print("5. Save all data in organized folder structure")
    print("6. Create summary report")

async def main():
    """Run all tests"""
    await test_configuration()
    await test_workflow()
    
    print("\n" + "=" * 50)
    print("Configuration test completed successfully!")
    print("\nTo run the actual collector:")
    print("1. Ensure your .env file has COSTAR_USERNAME and COSTAR_PW")
    print("2. Run: python lease_deals.py")
    print("3. Complete QR code authentication when prompted")
    print("4. Data will be saved to lease_deals_sessions/ folder")

if __name__ == "__main__":
    asyncio.run(main())