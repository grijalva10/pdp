#!/usr/bin/env python3
"""
Example usage of the refactored CoStar Data Extraction Workflow

Shows how to use the dynamic search criteria with markets and space uses.
"""

from local_extraction_engine.workflows.comprehensive_extraction import ComprehensiveExtractionWorkflow

def main():
    print("🚀 CoStar Data Extraction Workflow - Usage Example")
    
    # Show available options - basic version
    ComprehensiveExtractionWorkflow.print_available_options()
    
    # Show comprehensive lookup options
    print("\n" + "="*60)
    print("💡 TIP: For all lookup options, use:")
    print("ComprehensiveExtractionWorkflow.print_all_lookup_options()")
    print("="*60)
    
    # Example 1: Create search criteria for Orange County
    print("\n" + "="*60)
    print("EXAMPLE 1: Orange County - Industrial & Office")
    print("="*60)
    
    try:
        criteria_oc = ComprehensiveExtractionWorkflow.create_search_criteria(
            market_name="Orange County (California)",
            space_uses=[1, 7],  # Office and Industrial
            min_years_out=0,    # Leases expiring from today onwards (default)
            max_years_out=2     # Leases expiring up to 2 years from today (default)
        )
        print("✅ Search criteria created successfully for Orange County")
        print(f"📅 Lease expiration range: {criteria_oc['Lease']['LeaseDeal']['LeaseExpirationDate']['Minimum']} to {criteria_oc['Lease']['LeaseDeal']['LeaseExpirationDate']['Maximum']}")
        print(f"🏢 Space uses: {criteria_oc['Lease']['LeaseDeal']['SpaceUses']}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 2: Create search criteria for Austin
    print("\n" + "="*60) 
    print("EXAMPLE 2: Austin - Office Only")
    print("="*60)
    
    try:
        criteria_austin = ComprehensiveExtractionWorkflow.create_search_criteria(
            market_name="Austin",
            space_uses=[1],     # Office only
            min_years_out=0,    # Leases expiring from today onwards  
            max_years_out=1     # Leases expiring up to 1 year from today
        )
        print("✅ Search criteria created successfully for Austin")
        print(f"📅 Lease expiration range: {criteria_austin['Lease']['LeaseDeal']['LeaseExpirationDate']['Minimum']} to {criteria_austin['Lease']['LeaseDeal']['LeaseExpirationDate']['Maximum']}")
        print(f"🏢 Space uses: {criteria_austin['Lease']['LeaseDeal']['SpaceUses']}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 3: How to run the extraction
    print("\n" + "="*60)
    print("EXAMPLE 3: How to Run Extraction")
    print("="*60)
    
    print("""
    # Step 1: Create your search criteria
    search_criteria = ComprehensiveExtractionWorkflow.create_search_criteria(
        market_name="Orange County (California)",
        space_uses=[1, 7],  # Office and Industrial
        min_years_out=0,    # From today onwards
        max_years_out=2     # Up to 2 years from today
    )
    
    # Step 2: Initialize workflow with your authenticated API client
    from local_extraction_engine.core.costar_client import CoStarAPIClient
    
    # Assuming you have an authenticated tab/session
    api_client = CoStarAPIClient(authenticated_tab)  
    workflow = ComprehensiveExtractionWorkflow(
        api_client=api_client,
        config={"search_criteria": search_criteria}
    )
    
    # Step 3: Run extraction
    results = await workflow.execute_extraction()
    
    # Step 4: Save results
    output_path = await workflow.save_extraction_results("output")
    """)
    
    # Example 4: Using lookup values programmatically
    print("\n" + "="*60)
    print("EXAMPLE 4: Using Lookup Values Programmatically")
    print("="*60)
    
    # Get space uses programmatically
    space_uses = ComprehensiveExtractionWorkflow.get_available_space_uses()
    print(f"✅ Available space uses: {list(space_uses.values())}")
    
    # Get lease types
    lease_types = ComprehensiveExtractionWorkflow.get_available_lease_types()
    print(f"✅ Available lease types: {list(lease_types.values())}")
    
    # Get sort fields
    sort_fields = ComprehensiveExtractionWorkflow.get_available_sort_fields()
    print(f"✅ Sort fields for lease deals: {sort_fields.get('lease_deals', [])}")
    
    print("="*60)
    print("🎉 Ready to extract CoStar data with dynamic search criteria!")
    print("💾 All lookup values now organized in: local_extraction_engine/core/filters/lookup_values.json")
    print("="*60)

if __name__ == "__main__":
    main()