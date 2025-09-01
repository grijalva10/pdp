# Data Extraction Engine Overview
## Strategic CoStar Intelligence Collection Service

### Service Purpose
The Data Extraction Engine is the foundation of the FlowAI ecosystem - a PyDoll-based Python service that extracts strategic commercial real estate data from CoStar using authenticated QR scan access, then processes and loads it into Supabase for AI analysis.

### Execution Control
The engine implements a single execution gate to prevent accidental network calls during development:
- **Environment Variable**: `ENABLE_EXECUTION` must be set to `"true"` for any network operations
- **Default Behavior**: All workflows print "Execution disabled" and exit gracefully if gate is not enabled
- **Safety**: Prevents unintended CoStar API calls during development and testing

### Core Constraints & Opportunities
- **QR Authentication Required**: Only Jeff can extract data via phone QR scan
- **PyDoll Browser Automation**: Uses authenticated browser sessions for data access
- **Limited Daily Access**: Strategic targeting required due to CoStar restrictions
- **Exclusive Intelligence**: Other brokers cannot replicate this data access
- **Competitive Moat**: Creates insurmountable advantage through data exclusivity

---

## Architecture Overview

```
Jeff's Computer → CoStar QR Auth → PyDoll Browser → JSON Processing → Supabase
     ↓                ↓               ↓              ↓              ↓
Manual Trigger → Authentication → API Requests → Normalization → Bulk Load
     ↓                ↓               ↓              ↓              ↓
Daily Schedule → Restricted Access → Strategic Data → Clean Schema → AI Analysis
```

### Service Responsibilities
1. **Authenticated Sessions**: Handle CoStar QR scan and session management
2. **Strategic Extraction**: Target high-value markets using workflow patterns
3. **Data Processing**: Clean, normalize, and structure CoStar JSON responses
4. **Database Loading**: Efficiently bulk load data into Supabase extracted tables
5. **Quality Assurance**: Validate data completeness and accuracy
6. **Workflow Intelligence**: Extract data optimized for 22 revenue workflows

---

## Current Project Structure

```
local_extraction_engine/
├── main.py                           # Main execution script
├── core/                            # Core authentication and API client
│   ├── costar_client.py            # CoStar API client wrapper
│   └── session_manager.py          # Session state management
├── workflows/                      # Workflow-specific extraction patterns
│   ├── lease_expiration.py         # Lease expiration workflow (skeleton)
│   ├── for_sale_inventory.py       # For-sale monitoring workflow (skeleton)
│   ├── available_space_inventory.py # Available space tracking
│   └── market_analytics.py         # Market intelligence extraction
├── data_processors/               # Data cleaning and normalization  
│   └── normalizer.py              # JSON data normalization
├── supabase_sync/                # Database integration
│   └── uploader.py               # Supabase bulk loading
└── docs/                         # Documentation
    ├── costar_data_model.md      # Complete CoStar schema
    ├── costar_api_reference.md   # API endpoints and patterns
    └── data_extraction_overview.md # This document
```

---

## Extraction Technology Stack

### **Core Technologies**
- **Python 3.11+** - Primary language
- **PyDoll** - Browser automation for authenticated CoStar access
- **Chrome Browser** - Headless browser for session management
- **asyncio** - Asynchronous request handling
- **Supabase Client** - Database connectivity and bulk loading
- **JSON Processing** - Native JSON handling for API responses
- **Logging** - Comprehensive extraction logging and monitoring

### **Working Implementation Example (lease_deals.py)**
```python
from pydoll.browser import Chrome

class LeaseDealsCollector:
    """Working CoStar data extraction using PyDoll automation"""
    
    def __init__(self):
        self.LOGIN_URL = "https://product.costar.com/"
        self.SEARCH_URL = "https://product.costar.com/pds/leasedeal/search"
        self.LEASE_DEAL_URL = "https://product.costar.com/pds/leaseDeals"
        
    async def run(self):
        """Main extraction workflow"""
        self.browser = Chrome()
        
        async with self.browser:
            self.tab = await self.browser.start()
            
            # 1. Authenticate with QR scan
            await self.login()
            
            # 2. Extract lease deals
            await self.search_lease_deals()
            await self.collect_lease_deal_details()
            await self.collect_contacts()
            
            # 3. Extract available spaces
            await self.collect_forlease_spaces()
            
            # 4. Normalize and save
            await self.normalize_and_save_data()
```

---

## Strategic Extraction Approach

### **Workflow-Driven Data Collection**
Instead of attempting comprehensive data extraction, focus on strategic intelligence that maximizes the 22 workflow opportunities:

#### **Primary Revenue Workflows (High Priority)**
1. **Lease Expiration Goldmine** - Target tenant rosters with 12-24 month expiration windows
2. **Landlord Pain Points** - Focus on properties with financial distress indicators
3. **Broker Replacement** - Monitor underperforming listings and extended marketing times
4. **Owner Succession** - Track aging property owners and portfolio transitions

#### **Geographic Targeting Strategy** 
Based on your `lease_deals.py` bounding box approach:
```json
{
  "primary_markets": {
    "orange_county": {
      "cities": ["Irvine", "Newport Beach", "Costa Mesa", "Anaheim"],
      "bounding_box": {
        "upper_left": {"lat": 33.878, "lng": -118.085},
        "lower_right": {"lat": 33.498, "lng": -117.457}
      }
    }
  },
  "property_focus": {
    "office": {"min_sf": 5000, "classes": ["A", "B"]},
    "industrial": {"min_sf": 20000, "dock_doors": true},
    "retail": {"shopping_centers": true, "min_anchors": 1}
  }
}
```

#### **Daily Extraction Limits**
- **~1500 properties per day** with complete relationship data
- **Rotation strategy** by city and property type
- **Quality over quantity** approach for maximum AI value

---

## Data Extraction Workflows

### **Daily Extraction Routine (Based on lease_deals.py)**
```python
async def daily_extraction_workflow():
    """Complete daily extraction matching lease_deals.py pattern"""
    
    collector = WorkflowCollector()
    
    try:
        # 1. Initialize PyDoll session
        collector.browser = Chrome()
        async with collector.browser:
            collector.tab = await collector.browser.start()
            
            # 2. Authenticate with QR scan
            await collector.login()  # Fills credentials, waits for QR
            
            # 3. Execute today's workflow extractions
            today_config = get_daily_extraction_config()
            
            for workflow in today_config['workflows']:
                if workflow['type'] == 'lease_expiration':
                    await extract_lease_expiration_data(collector, workflow['config'])
                elif workflow['type'] == 'for_sale_inventory':
                    await extract_for_sale_data(collector, workflow['config'])
                elif workflow['type'] == 'available_spaces':
                    await extract_available_spaces(collector, workflow['config'])
                
            # 4. Process and normalize data
            normalized_data = await collector.normalize_and_save_data()
            
            # 5. Upload to Supabase
            await upload_to_supabase(normalized_data)
            
            # 6. Trigger AI analysis
            await notify_ai_service(normalized_data['session_metadata'])
            
    except Exception as e:
        logger.error(f"Daily extraction failed: {e}")
        await send_error_notification(e)
```

### **QR Authentication Process (From lease_deals.py)**
```python
async def login(self):
    """Automated login with QR authentication"""
    
    # Navigate to CoStar login
    await self.tab.go_to("https://product.costar.com/")
    
    # Fill credentials
    username_input = await self.tab.find(id="username")
    await username_input.insert_text(self.username)
    
    password_input = await self.tab.find(id="password") 
    await password_input.insert_text(self.password)
    
    # Submit form
    login_button = await self.tab.find(id="loginButton")
    await login_button.click()
    
    # Wait for QR scan completion
    print("📱 Scan QR code with your CoStar mobile app")
    await self.wait_for_home_page()  # Polls until authenticated
```

---

## Extraction Modules

### **Lease Expiration Data Collection**
```python
async def extract_lease_expiration_data(collector, config):
    """Extract tenant roster and lease expiration data"""
    
    # 1. Search for properties with tenant information
    search_payload = build_tenant_search_payload(config)
    properties = await collector.search_properties(search_payload)
    
    for property_id in properties:
        # 2. Get tenant roster with lease expirations
        tenants_data = await collector.tab.request.post(
            "https://product.costar.com/graphql",
            json={
                "operationName": "Tenants_Info",
                "variables": {"propertyId": property_id},
                "query": TENANTS_INFO_QUERY
            }
        )
        
        # 3. Extract lease expiration details
        tenant_roster = process_tenant_data(tenants_data.json())
        
        # 4. Filter for target expiration window (12-24 months)
        target_tenants = [
            tenant for tenant in tenant_roster
            if is_target_expiration(tenant['leaseExpirationDate'])
        ]
        
        collector.tenant_roster.extend(target_tenants)

def is_target_expiration(expiration_date):
    """Check if lease expires in target window"""
    months_until = calculate_months_until(expiration_date)
    return 12 <= months_until <= 24
```

### **Financial Performance Collection**
```python
async def extract_financial_performance(collector, property_id):
    """Extract financial data for landlord pain point detection"""
    
    # Get CMBS financial data
    financial_response = await collector.tab.request.post(
        "https://product.costar.com/graphql",
        json={
            "operationName": "CMBSFinancials_Loans_Info",
            "variables": {
                "request": {
                    "propertyId": property_id,
                    "getMarketFinancials": True
                }
            },
            "query": CMBS_FINANCIALS_QUERY
        }
    )
    
    financial_data = financial_response.json()
    
    # Calculate distress indicators
    distress_signals = analyze_financial_distress(financial_data)
    
    return {
        "property_id": property_id,
        "financial_data": financial_data,
        "distress_indicators": distress_signals,
        "extraction_date": datetime.now().date()
    }
```

### **Available Space Intelligence**
```python
async def extract_available_spaces(collector, config):
    """Extract available space inventory for tenant matching"""
    
    # Use your existing ForLease search pattern
    forlease_payload = {
        "criteria": {
            "Geography": config['geography'],
            "Property": {"PropertyTypes": config['property_types']},
            "Lease": {"ForLease": {"SpaceUses": config['space_uses']}}
        },
        "pageSize": config['page_size'],
        "pageNumber": 1
    }
    
    # Execute search using your proven pattern
    response = await collector.tab.request.post(
        "https://product.costar.com/bff2/property/search/list-spaces",
        json=forlease_payload
    )
    
    spaces_data = response.json()
    return collector.normalize_available_spaces(spaces_data['rows'])
```

---

## Data Processing Pipeline

### **JSON Normalization (Based on lease_deals.py)**
```python
def normalize_and_save_data(self):
    """Normalize extracted data into database-ready format"""
    
    # Match your existing normalization structure
    self.normalized_data = {
        "session_metadata": {
            "session_id": self.session_id,
            "collected_at": datetime.now().isoformat(),
            "collection_type": "workflow_extraction",
            "stats": self.calculate_extraction_stats()
        },
        "extracted_properties": self.normalize_properties(),
        "extracted_tenant_roster": self.normalize_tenant_roster(),
        "extracted_lease_deals": self.normalize_lease_deals(),
        "extracted_contacts": self.normalize_contacts(),
        "extracted_spaces": self.normalize_available_spaces(),
        "extracted_financial_data": self.normalize_financial_data()
    }
    
    return self.normalized_data

def normalize_tenant_roster(self):
    """Extract tenant roster data with lease expirations"""
    tenant_roster = []
    
    for tenant_data in self.collected_tenants:
        for tenant in tenant_data.get('tenants', []):
            tenant_record = {
                "costar_tenant_id": tenant['tenantId'],
                "costar_property_id": tenant_data['propertyId'],
                "tenant_name": tenant['tenantName'],
                "lease_expiration_date": tenant['leaseExpirationDate']['raw'],
                "area_occupied_sf": tenant['areaOccupied']['raw'],
                "is_anchor_tenant": tenant['isAnchor'],
                "tenant_category": tenant.get('industry'),
                "renewal_probability": calculate_renewal_probability(tenant),
                "extraction_date": datetime.now().date()
            }
            tenant_roster.append(tenant_record)
    
    return tenant_roster
```

### **Data Quality Validation**
```python
def validate_extraction_quality(self, normalized_data):
    """Comprehensive data quality validation"""
    
    quality_metrics = {
        "total_properties": len(normalized_data['extracted_properties']),
        "properties_with_tenants": 0,
        "lease_expirations_found": 0,
        "contact_completeness": 0,
        "financial_data_coverage": 0
    }
    
    # Validate lease expiration data quality
    for tenant in normalized_data['extracted_tenant_roster']:
        if tenant['lease_expiration_date']:
            quality_metrics['lease_expirations_found'] += 1
            
    # Calculate quality score
    quality_score = calculate_overall_quality_score(quality_metrics)
    
    if quality_score < 80:
        logger.warning(f"Low data quality: {quality_score}%")
        
    return quality_metrics, quality_score
```

---

## Supabase Integration

### **Bulk Loading (Using uploader.py)**
```python
# supabase_sync/uploader.py integration
async def upload_to_supabase(normalized_data):
    """Bulk upload using existing uploader.py patterns"""
    
    uploader = SupabaseUploader()
    
    # Upload each extracted table
    upload_results = {}
    
    for table_name, records in normalized_data.items():
        if table_name.startswith('extracted_'):
            try:
                result = await uploader.bulk_upsert(
                    table=table_name,
                    data=records,
                    conflict_resolution='costar_property_id'
                )
                upload_results[table_name] = {
                    'success': True,
                    'records_inserted': result['count'],
                    'conflicts_resolved': result['conflicts']
                }
                
            except Exception as e:
                upload_results[table_name] = {
                    'success': False,
                    'error': str(e)
                }
    
    return upload_results
```

### **Incremental Updates**
```python
def handle_data_updates(self, new_data, existing_data):
    """Handle updates to existing extracted data"""
    
    # Compare extraction dates
    if new_data['extraction_date'] > existing_data['extraction_date']:
        # Update with newer data
        updated_record = merge_data_records(existing_data, new_data)
        
        # Track changes for AI analysis
        changes = detect_data_changes(existing_data, new_data)
        if changes:
            log_significant_changes(changes)
            trigger_ai_reanalysis(updated_record['costar_property_id'])
        
        return updated_record
    
    return existing_data
```

---

## Workflow-Specific Extraction Patterns

### **Lease Expiration Workflow (Primary Revenue Source)**
**Target**: Properties with tenant rosters and lease expiration data
**API Pattern**: Tenants_Info GraphQL → Individual tenant records with expiration dates
**Data Focus**: `lease_expiration_date`, `renewal_probability`, `area_occupied_sf`

```python
# Based on your lease_expiration.py structure
LEASE_EXPIRATION_SEARCH = {
    "Lease": {
        "LeaseDeal": {
            "LeaseExpirationDate": {
                "Minimum": "2025/08/22",  # 12 months out
                "Maximum": "2027/08/22"   # 24 months out
            },
            "SpaceUses": [1]  # Office space
        }
    },
    "Geography": {
        "Filter": {
            "Ids": [25931],  # Irvine city ID
            "FilterType": 3
        }
    }
}
```

### **For Sale Inventory Workflow (Investment Opportunities)**
**Target**: All for-sale listings with pricing and broker performance data
**API Pattern**: Sale_Info GraphQL → Property sale data with broker intelligence
**Data Focus**: Days on market, pricing changes, broker performance

```python
# Based on your for_sale_inventory.py structure
async def extract_for_sale_inventory(collector, config):
    """Monitor complete for-sale inventory"""
    
    # Search for all active listings
    search_response = await collector.tab.request.post(
        "https://product.costar.com/bff2/property/search/placards",
        json=build_for_sale_search_payload(config)
    )
    
    listings = search_response.json()
    
    # Extract detailed sale information
    for listing in listings['properties']:
        sale_data = await get_sale_details(collector, listing['propertyId'])
        
        # Track broker performance metrics
        broker_performance = analyze_listing_broker_performance(sale_data)
        
        collector.for_sale_inventory.append({
            **sale_data,
            'broker_performance': broker_performance,
            'opportunity_signals': detect_sale_opportunity_signals(sale_data)
        })
```

### **Available Space Intelligence** 
**Target**: Comprehensive space inventory for tenant matching
**API Pattern**: ForLease search → Space-level availability data
**Data Focus**: Available space, rent rates, lease terms, tenant matching

```python
# Using your proven ForLease search pattern
FORLEASE_SEARCH_PAYLOAD = {
    "criteria": {
        "BoundingBox": config['bounding_box'],
        "Geography": config['geography'],
        "Property": {"PropertyTypes": config['property_types']},
        "Lease": {"ForLease": {"SpaceTypes": [2, 4, 1, 3]}}
    },
    "pageSize": 5000,
    "pageNumber": 1
}
```

---

## Performance Monitoring

### **Extraction Success Metrics**
```python
def calculate_extraction_success_rate(session_results):
    """Monitor extraction performance"""
    
    metrics = {
        "properties_targeted": session_results['properties_attempted'],
        "properties_extracted": len(session_results['extracted_properties']),
        "tenant_data_success": len(session_results['extracted_tenant_roster']),
        "contact_data_success": len(session_results['extracted_contacts']),
        "financial_data_success": len(session_results['extracted_financial_data']),
        "api_success_rate": session_results['successful_requests'] / session_results['total_requests']
    }
    
    # Calculate overall success score
    success_score = (
        (metrics['properties_extracted'] / metrics['properties_targeted']) * 0.4 +
        (metrics['tenant_data_success'] / metrics['properties_extracted']) * 0.3 +
        (metrics['api_success_rate']) * 0.3
    ) * 100
    
    return metrics, success_score
```

### **Daily Extraction Scheduling**
```python
import schedule

def setup_extraction_schedule():
    """Schedule daily extractions based on workflow priorities"""
    
    # Primary workflow extraction (daily at 6 AM)
    schedule.every().day.at("06:00").do(
        run_lease_expiration_extraction
    )
    
    # Rotate through markets weekly
    schedule.every().monday.at("06:30").do(
        run_market_extraction, market="orange_county_north"
    )
    schedule.every().wednesday.at("06:30").do(
        run_market_extraction, market="orange_county_central"
    )
    schedule.every().friday.at("06:30").do(
        run_market_extraction, market="orange_county_south"
    )
    
    # Weekly comprehensive financial data
    schedule.every().sunday.at("05:00").do(
        run_financial_performance_extraction
    )
```

---

## Integration with FlowAI System

### **Data Flow to AI Service**
```python
async def notify_ai_service(session_metadata):
    """Notify AI service of new data availability"""
    
    # Send extraction summary to AI service
    ai_notification = {
        "extraction_session": session_metadata['session_id'],
        "extraction_date": session_metadata['collected_at'],
        "data_summary": {
            "new_properties": session_metadata['stats']['properties'],
            "new_tenant_records": session_metadata['stats']['tenant_roster'],
            "new_lease_deals": session_metadata['stats']['lease_deals'],
            "new_financial_data": session_metadata['stats']['financial_data']
        },
        "workflow_triggers": identify_workflow_triggers(session_metadata),
        "priority_analysis_needed": flag_high_priority_data(session_metadata)
    }
    
    # Trigger AI analysis
    await send_to_ai_service(ai_notification)
```

### **Quality Assurance Integration**
```python
def validate_workflow_data_completeness(normalized_data):
    """Ensure critical workflow data is present"""
    
    validation_results = {}
    
    # Lease expiration workflow validation
    lease_expiration_data = [
        tenant for tenant in normalized_data['extracted_tenant_roster']
        if tenant['lease_expiration_date'] and 
           is_target_expiration_window(tenant['lease_expiration_date'])
    ]
    
    validation_results['lease_expiration_opportunities'] = len(lease_expiration_data)
    
    # Financial distress validation
    financial_distress_properties = [
        prop for prop in normalized_data['extracted_financial_data']
        if prop['financial_health_score'] <= 5
    ]
    
    validation_results['landlord_pain_opportunities'] = len(financial_distress_properties)
    
    return validation_results
```

---

## Success Metrics & KPIs

### **Extraction Performance**
- **Data Coverage**: Properties extracted / properties targeted (>90%)
- **Data Quality**: Completeness score for critical fields (>95%)
- **API Success Rate**: Successful requests / total requests (>98%)
- **Workflow Data**: Lease expiration records captured (>80% of properties)

### **Business Impact**
- **Revenue Opportunities**: High-value leads identified per extraction
- **Competitive Intelligence**: Broker performance data captured
- **Market Intelligence**: Advisory-quality market data collected
- **Relationship Intelligence**: Decision maker contacts acquired

### **System Reliability**
- **Authentication Success**: QR login success rate (>99%)
- **Session Persistence**: Extraction completion rate (>95%)
- **Error Recovery**: Automatic retry success (>90%)
- **Data Integrity**: Zero data corruption incidents

---

## v0 Lease Expiration Workflow

### Strict POST Order Implementation
The v0 lease expiration workflow follows a precise sequence of GraphQL operations for each property:

1. **Tenants_Info** → Scan for lease expirations within target window
2. **Filter Decision** → Only proceed if expirations found within timeframe
3. **getPropertyInfo** → Core property profile + owner companies  
4. **Lease_Info** → Available spaces data
5. **CompaniesSearchWithData** → Enrich owner company details using IDs from step 3
6. **CompanyContactsListResults** → Contact details (if contact keys available)

### JSONL Output Schema
The v0 workflow outputs data to local JSONL files with the following structure:

#### properties.jsonl
```json
{
  "property_id": 12345,
  "property_type": "Office",
  "property_subtype": "Office Building",
  "building_area_total": 150000,
  "year_built": 1995,
  "percent_leased": 85.5,
  "city": "Irvine",
  "state": "CA",
  "postal_code": "92618",
  "country_code": "US",
  "latitude": 33.6846,
  "longitude": -117.8265,
  "primary_photo_url": "https://...",
  "for_lease": {...},
  "for_sale": {...},
  "as_of": "2023-08-29T10:00:00"
}
```

#### tenants.jsonl
```json
{
  "tenant_id": 789,
  "tenant_name": "Tech Corporation",
  "industry": "Technology",
  "as_of": "2023-08-29T10:00:00"
}
```

#### leases.jsonl
```json
{
  "lease_id": "abc123def456",
  "property_id": 12345,
  "tenant_id": 789,
  "space_id": null,
  "expiration_date": "2025-12-31",
  "area_occupied_raw": 15000,
  "is_anchor": true,
  "as_of": "2023-08-29T10:00:00"
}
```

#### spaces.jsonl
```json
{
  "space_id": 456,
  "property_id": 12345,
  "suite": "200",
  "floor": "2nd Floor",
  "space_use": "Office",
  "space_type": "Direct",
  "available_area": 5000,
  "contiguous_floor_area": 5000,
  "building_contiguous": false,
  "rent_range": "$28.00 - $32.00",
  "lease_term": "5-10 Years",
  "status": "Available",
  "has_photo": true,
  "has_floor_plan": true,
  "as_of": "2023-08-29T10:00:00"
}
```

#### companies.jsonl
```json
{
  "company_id": 101,
  "company_key": "ABC-DEF-123",
  "name": "Property Investment LLC",
  "number_of_properties": 25,
  "primary_property_type": "Office",
  "territory": "Orange County",
  "as_of": "2023-08-29T10:00:00"
}
```

#### contacts.jsonl
```json
{
  "contact_id": "xyz789abc123",
  "company_id": 101,
  "full_name": "John Smith",
  "title": "Property Manager",
  "role": "Manager",
  "email": "john.smith@example.com",
  "phone_office": "(949) 555-0123",
  "phone_mobile": "(949) 555-0124",
  "address": "123 Main St",
  "city": "Irvine",
  "state": "CA",
  "country": "US",
  "website": "https://example.com",
  "linkedin": "https://linkedin.com/in/johnsmith",
  "as_of": "2023-08-29T10:00:00"
}
```

#### property_company_relationships.jsonl
```json
{
  "property_id": 12345,
  "company_id": 101,
  "relationship_type": "trueOwner",
  "source": "property_info",
  "as_of": "2023-08-29T10:00:00"
}
```

### processed_ids.txt
Plain text file with one property_id per line after successful processing.

### Usage Example
```bash
# Set execution gate
export ENABLE_EXECUTION=true

# Run v0 workflow
python -m local_extraction_engine.main lease-expiration \
  --seed-file ./data/seeds/property_ids.csv \
  --months 24 \
  --outdir ./data/output/2023-08-29/lease_expiration/
```

---

This Data Extraction Engine creates the exclusive foundation that powers FlowAI's competitive advantage, ensuring Jeff's team has access to strategic market intelligence that drives the 22 revenue-generating workflows while maintaining the highest data quality and system reliability.