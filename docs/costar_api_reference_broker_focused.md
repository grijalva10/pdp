# CoStar API Reference Guide
## Broker-Focused Data Extraction for Maximum Commission Revenue

### Overview
This reference documents CoStar's API endpoints organized by **broker revenue potential** and **workflow utility**. Every endpoint documented has a direct path to commission generation and competitive advantage.

---

## Core API Architecture

### Base URLs
- **GraphQL Main**: `https://product.costar.com/graphql`
- **GraphQL UI**: `https://product.costar.com/mfe-universal-ui/api/graphql`  
- **BFF REST**: `https://product.costar.com/bff2/*`
- **Property Data Service**: `https://product.costar.com/pds/*`
- **Analytics**: `https://product.costar.com/app/suite-analytics-mfe/api/*`

### Standard Request Headers
```json
{
  "content-type": "application/json",
  "csappfeaturescontrol": "JWT_TOKEN_HERE",
  "csformattingprefs": "JWT_TOKEN_HERE",
  "csbuild": "local"
}
```

---

## **1. HIGH-VALUE: Property Discovery & Lead Generation**

### **Primary Money-Making Search Endpoints**

#### **Property Placards Search** (Core Lead Generation)
**Endpoint:** `POST /bff2/property/search/placards`

**Placard Response Structure:**
```json
{
  "searchResult": {
    "Pins": [
      {
        "i": 88840941,          // PropertyID
        "pt": 5,               // Property Type (5=Office, 2=Industrial, etc.)
        "c": [-117.842, 33.690], // Coordinates [lng, lat]
        "a": 1                 // Available flag (workflow trigger)
      }
    ]
  },
  "placards": [
    {
      "PropertyId": 53865,
      "PropertyAddressLineOne": "17305 Von Karman Ave",
      "PropertyAddressLineTwo": "Irvine, CA 92614",
      "PropertyTypeDetail": "1,710 SF Medical Condo · 2nd Fl · 201",
      "SaleCompBasicInfo": "Sold August 2025",
      "SaleCompAdditionalInfo": "Condo · Investment · 385 Days on Market",
      "BuildingRating": 3,
      "PropertyType": 5,
      "IsPortfolio": false
    }
  ]
}
```

#### **Workflow-Specific Search Patterns**

**1. Lease Expiration Goldmine Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}
    },
    "Property": {
      "PropertyTypes": [5, 2],
      "BuildingAreaRange": {"Minimum": 10000}
    },
    "Lease": {
      "LeaseExpiration": {
        "StartDate": "2026-01-01",
        "EndDate": "2026-12-31"
      }
    }
  }
}
```

**2. Underperforming Broker Replacement Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931]}
    },
    "Property": {
      "PropertyTypes": [5, 6, 2],
      "ForSale": {"DaysOnMarket": {"Minimum": 180}}
    },
    "Lease": {
      "ForLease": {
        "Available": true,
        "NoRecentActivity": 90
      }
    }
  }
}
```

**3. Corporate Expansion Prospects Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}
    },
    "Property": {
      "PropertyTypes": [5],
      "BuildingAreaRange": {"Minimum": 50000},
      "YearBuiltRange": {"Minimum": 1990}
    },
    "Lease": {
      "ForLease": {
        "SpaceTypes": [1, 2],
        "ContiguousSpace": {"Minimum": 20000}
      }
    }
  }
}
```

**4. Sublease Opportunity Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}
    },
    "Property": {
      "PropertyTypes": [5, 2, 6]
    },
    "Lease": {
      "ForLease": {
        "SpaceTypes": [3, 4]
      }
    }
  }
}
```

**5. Distressed Asset Scanner Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}
    },
    "Property": {
      "PropertyTypes": [5, 2, 6],
      "VacancyRate": {"Minimum": 30},
      "ForSale": {
        "PriceReduction": true,
        "DaysOnMarket": {"Minimum": 120}
      }
    }
  }
}
```

**6. Portfolio Owner Targeting Search:**
```json
{
  "searchCriteria": {
    "Geography": {
      "Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}
    },
    "Property": {
      "PropertyTypes": [5, 2, 6],
      "Ownership": {
        "OwnershipType": "Individual",
        "MultipleProperties": true
      }
    }
  }
}
```

---

## **2. HIGH-VALUE: Detailed Property Intelligence**

### **Property Detail APIs** (For Qualified Prospects Only)

#### **Complete Property Profile**
**GraphQL Query:**
```graphql
query PropertyComplete($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    building_Info(propertyId: $propertyId, detailContext: $detailContext) {
      propertyDescription
      isOpportunityZone
      building {
        estimatedRent
        buildingArea
        buildingClass
        yearBuilt
        stories
        parkingDescription {
          parkingRatio
          parkingType { type, spaces, cost }
        }
        ownerOccupied
        tenancy
      }
      expenses {
        taxes
        operatingExpenses
        totalExpenses
      }
      walkScore
      transitScore
    }
    tenants_Info(propertyId: $propertyId, maxNumberOfTenants: 10) {
      totalTenants
      numberOfAnchorTenants
      tenants {
        tenantName
        leaseExpirationDate { display, raw }
        areaOccupied { display, raw, uom }
        isAnchor
      }
    }
    propertyContacts_Info(propertyId: $propertyId, detailContext: $detailContext) {
      trueOwner
      recordedOwner
      ownerType
      propertyManager
      primaryLeasing
      leasingCompany
      saleBroker
    }
  }
}
```

#### **Space-Level Intelligence**
**Endpoints:**
- `POST /pds/properties/{propertyId}/spacesForLease` - Current availability
- `GET /pds/properties/{propertyId}/spaces/{date}` - Date-specific space data
- `POST /pds/properties/{propertyId}/tenantList` - Current tenant roster
- `POST /pds/properties/{propertyId}/tenantList/historic` - Historical tenancy
- `GET /pds/properties/{propertyId}/stackingPlan` - Current floor plans
- `POST /pds/properties/{propertyId}/stackingPlan/historic` - Historical layouts

---

## **3. HIGH-VALUE: Transaction & Lease Intelligence**

### **Lease Deal Search & Analysis**
**Endpoint:** `POST /pds/leasedeal/search`

**Search Payload:**
```json
{
  "Lease": {
    "LeaseDeal": {
      "ExcludeSuppressedLeaseComp": true,
      "SpaceUses": [1],
      "LeaseExpirationDate": {
        "Minimum": "2025/08/22",
        "Maximum": "2027/08/22"
      }
    }
  },
  "Geography": {
    "Filter": {
      "Ids": [25931],
      "FilterType": 3
    }
  }
}
```

### **Individual Lease Deal Data**
**Endpoints:**
- `GET /pds/leaseDeals/{dealId}` - Lease deal details
- `GET /pds/leaseDeals/{dealId}/contacts` - Deal participants (broker intelligence)
- `GET /pds/leaseDeals/{dealId}/info` - Deal structure information
- `GET /pds/leaseDeals/{dealId}/tenant` - Tenant details

**Response Data:**
```json
{
  "TenantName": "Major Corporation Inc",
  "Suite": "Suite 200",
  "SpaceSize": {"Display": "25,000 SF", "Raw": 25000},
  "AskingRent": {
    "Display": "$35.00/SF NNN",
    "Minimum": {"Rate": {"Amount": {"Raw": 35.00}}}
  },
  "ExpirationDate": {"Raw": "2027-12-31"},
  "Term": {"Raw": 60},
  "TenantIndustry": "Technology"
}
```

### **Lease Comparables Analysis**
**Endpoints:**
- `POST /pds/leaseComp/result/list/leaseComps` - Full lease comp data
- `POST /pds/leaseComp/result/index/leaseCompsSimplified` - Simplified comps
- `POST /pds/properties/{propertyId}/leaseComps` - Property-specific comps

---

## **4. HIGH-VALUE: Sale & Investment Intelligence**

### **Sale Comparables Search**
**Endpoint:** `POST /bff2/sale-comps/search/placards`

### **Sale Transaction Details**
**GraphQL Query:**
```graphql
query Sale_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    sale_Info(propertyId: $propertyId, detailContext: $detailContext) {
      hasForSale
      hasComp
      saleType
      capRate
      forSalePropertyCount
      lastSaleComp
      lastCapRate
      lastSaleDate
      netOperatingIncome { value }
      isBrokerCoOpAvailable
    }
  }
}
```

### **Financial Performance Data**
**GraphQL Query:**
```graphql
query CMBSFinancials_Loans_Info($request: FinancialDataRequest) {
  propertyDetail {
    cmbs_financial_info_loans(request: $request) {
      loanInfo { updatedDate }
      loans {
        id
        originationDate
        financialData {
          financialAccount
          accountData {
            account
            category
            amount
            amountPerArea
          }
        }
      }
    }
  }
}
```

---

## **5. HIGH-VALUE: Contact & Relationship Intelligence**

### **Property Ownership & Management**
**GraphQL Query:**
```graphql
query PropertyContacts_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    propertyContacts_Info(propertyId: $propertyId, detailContext: $detailContext) {
      trueOwner
      recordedOwner
      ownerType
      developer
      propertyManager
      architect
      primaryLeasing
      leasingCompany
      sublet
      saleBroker
      parentCompany
    }
  }
}
```

### **Contact Lookup**
**Endpoint:** `GET /bff2/user/costarContacts/USA/{locationId}/{contactId}`

### **Owner Portfolio Intelligence**
**Endpoints:**
- `GET /suiteapps/owners/api/ownersCompanies/*` - Owner company portfolios
- `POST /suiteapps/owners/api/ownersCompanies/search-performed` - Owner search tracking

---

## **6. HIGH-VALUE: Market Analytics & Timing Intelligence**

### **Market Conditions Analysis**
**Endpoint:** `GET /pds/analytics/marketconditions/{propertyId}/{date}`

### **Time-Series Market Data**
**Endpoint:** `POST /app/suite-analytics-mfe/api/analytic-results/time-series`

**Request Pattern:**
```json
{
  "filters": {
    "geography": {"market": 130, "submarket": 26},
    "propertyType": 5,
    "dateRange": {"start": "2020-Q1", "end": "2024-Q3"}
  },
  "metrics": ["askingRent", "vacancyRate", "absorption"],
  "aggregation": "quarterly"
}
```

### **Property Market Context**
**Endpoint:** `GET /app/suite-analytics-mfe/api/market-analytics/property-context/{propertyId}`

---

## **7. MEDIUM-VALUE: Supporting Intelligence APIs**

### **Geographic & Location Data**
**Endpoints:**
- `GET /bff2/demographics/resources/USA/{id}` - Demographics
- `GET /pds/location/{lat}/{lng}/traffic` - Traffic patterns
- `GET /pds/location/{lat}/{lng}/walkscore` - Walkability scores

### **User Tracking & Recents** (Competitive Intelligence)
**Endpoints:**
- `PUT /bff2/user/recents/recents/product/{type}` - Track recent property views
- `GET /bff2/user/data/favorites/{type}` - Favorite properties

---

## **Geographic Targeting Reference**

### **Orange County Core Markets**
```json
{
  "targetCities": [
    {"name": "Irvine, CA", "cityId": 25931},
    {"name": "Newport Beach, CA", "cityId": 29208},
    {"name": "Costa Mesa, CA", "cityId": 13205},
    {"name": "Santa Ana, CA", "cityId": 56257}
  ],
  "californiaState": {"subdivisionId": 5}
}
```

### **Property Type Reference**
```json
{
  "propertyTypes": [
    {"value": 5, "label": "Office", "broker_focus": "Corporate tenants, professional services"},
    {"value": 2, "label": "Industrial", "broker_focus": "Distribution, manufacturing, logistics"},
    {"value": 6, "label": "Retail", "broker_focus": "Restaurants, services, storefronts"},
    {"value": 7, "label": "Flex", "broker_focus": "R&D, creative office, multi-use"},
    {"value": 11, "label": "Multi-Family", "broker_focus": "Apartment investments"},
    {"value": 3, "label": "Land", "broker_focus": "Development opportunities"}
  ]
}
```

### **Space Type Reference** (Critical for Sublease Workflows)
```json
{
  "spaceTypes": [
    {"value": 1, "label": "Direct", "opportunity": "Primary leasing, landlord rep"},
    {"value": 2, "label": "Direct", "opportunity": "Primary leasing, landlord rep"}, 
    {"value": 3, "label": "Sublet", "opportunity": "Double-ended deals, quick closes"},
    {"value": 4, "label": "Assignment", "opportunity": "Lease takeovers, urgent moves"},
    {"value": 9, "label": "Coworking", "opportunity": "Flexible workspace solutions"}
  ]
}
```

---

## **Workflow-to-API Mapping**

### **Tenant Representative Workflows**

#### **Lease Expiration Goldmine** → APIs:
1. Property placards search (lease expiration filter)
2. `GraphQL Tenants_Info` (tenant roster + expiration dates)
3. `POST /pds/properties/{id}/tenantList` (current tenant details)
4. Contact lookup for decision makers

#### **Corporate Expansion Intelligence** → APIs:
1. Property placards search (large format, modern buildings)
2. `GraphQL Building` (corporate-suitable specifications)
3. `GraphQL Space_Info` (contiguous space availability)
4. Market analytics for expansion timing

#### **Sublease Pipeline** → APIs:
1. Property placards search (SpaceType: 3, 4)
2. `POST /pds/properties/{id}/spacesForLease` (sublet details)
3. Lease deal search (recent sublet activity)
4. Contact information for both parties

### **Landlord Representative Workflows**

#### **Underperforming Broker Replacement** → APIs:
1. Property placards search (high days on market)
2. `GraphQL PropertyContacts_Info` (current broker identification)
3. Market analytics (pricing vs market performance)
4. Owner contact information

#### **Portfolio Ownership Transitions** → APIs:
1. Property placards search (portfolio properties)
2. `GET /suiteapps/owners/api/ownersCompanies/*` (ownership tracking)
3. Sale comp analysis (recent ownership changes)
4. New owner contact acquisition

#### **Distressed Asset Identification** → APIs:
1. Property placards search (distressed indicators)
2. `GraphQL CMBSFinancials_Loans_Info` (loan stress analysis)
3. Market conditions analysis (performance vs market)
4. Owner financial stress indicators

---

## **Smart Data Collection Strategy**

### **Daily Lead Generation Routine**
```python
# Morning Market Sweep (6 targeted searches)
workflows = [
    ("lease_expiring", lease_expiration_search),
    ("underperforming", underperforming_broker_search), 
    ("corporate_prospects", corporate_expansion_search),
    ("sublease_opps", sublease_opportunity_search),
    ("distressed_assets", distressed_asset_search),
    ("portfolio_owners", portfolio_owner_search)
]

# Execute all searches (6 API calls)
for workflow_name, search_criteria in workflows:
    response = POST /bff2/property/search/placards(search_criteria)
    qualified_properties[workflow_name] = response['placards']

# Selective Detail Collection (50-100 API calls)
for workflow_name, properties in qualified_properties.items():
    for property in properties[:10]:  # Top 10 per workflow
        property_details = GET /pds/properties/{property['PropertyId']}
        tenant_info = GraphQL Tenants_Info
        contact_info = GraphQL PropertyContacts_Info
```

### **Weekly Deep Analysis**
- Historical lease deal analysis
- Broker performance tracking
- Market trend analysis
- Relationship mapping updates

---

## **Critical Business Intelligence Fields**

### **Opportunity Identification Flags**
- **Days on Market** (>180 = broker replacement opportunity)
- **Property Type + Size** (Office 50K+ SF = corporate prospect)
- **Space Type** (Sublet = double commission opportunity)
- **Lease Expiration Dates** (12-18 months = tenant rep goldmine)
- **Building Rating** (3+ = quality tenant prospects)
- **Is Portfolio** (true = high-value owner prospects)

### **Contact Intelligence Priority**
- **True Owner** vs **Recorded Owner** (decision maker identification)
- **Property Manager** (day-to-day contact)
- **Primary Leasing** (current broker - competitor intelligence)
- **Sale Broker** (transaction broker relationships)

### **Financial Intelligence Indicators**
- **Cap Rate** (investment grade vs distressed)
- **NOI** (cash flow analysis)
- **Loan Origination Date** (refinancing timeline)
- **Vacancy Rate** (operational performance)

---

## **8. HIGH-VALUE: Inventory Intelligence APIs**

### **For Sale Inventory Monitoring**
**Endpoints:**
- `POST /bff2/property/search/placards` (ForSale filter)
- `GET /pds/properties/{propertyId}/forSaleList` - Active sale listings

**For Sale Search Pattern:**
```json
{
  "searchCriteria": {
    "Geography": {"Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}},
    "Property": {
      "PropertyTypes": [5, 2, 6, 3],
      "ForSale": {"Active": true}
    }
  }
}
```

### **Available Space Inventory**
**Endpoints:**
- `POST /bff2/property/search/list-spaces` - Complete space inventory
- `POST /pds/properties/{propertyId}/spacesForLease` - Property-specific spaces
- `GET /pds/properties/{propertyId}/spaces/{date}` - Date-specific availability

**Space Inventory Search Pattern:**
```json
{
  "searchCriteria": {
    "Geography": {"Filter": {"FilterType": 3, "Ids": [25931, 29208, 13205]}},
    "Property": {"PropertyTypes": [5, 2, 6, 7]},
    "Lease": {
      "ForLease": {
        "Available": true,
        "SpaceTypes": [1, 2, 3, 4],
        "AreaRange": {"Minimum": 1000}
      }
    }
  }
}
```

---

## **9. HIGH-VALUE: Market Analytics for Marketing/Communications**

### **Market Conditions Intelligence**
**Endpoints:**
- `GET /pds/analytics/marketconditions/{propertyId}/{date}` - Current market metrics
- `POST /app/suite-analytics-mfe/api/analytic-results/time-series` - Historical trends

**Market Analytics Request:**
```json
{
  "filters": {
    "geography": {"market": 130, "submarket": 26},
    "propertyType": 5,
    "dateRange": {"start": "2020-Q1", "end": "2024-Q3"}
  },
  "metrics": ["askingRent", "vacancyRate", "capRate", "absorption"],
  "aggregation": "quarterly"
}
```

### **Market Intelligence GraphQL**
```graphql
query MarketConditions_Info($propertyId: Int!, $marketDate: String) {
  propertyDetail {
    marketConditions_Info(propertyId: $propertyId, marketDate: $marketDate) {
      askingRent {
        market { value, yearOverYearChange, yearOverYearChangeDirection }
        submarket { value, yearOverYearChange, yearOverYearChangeDirection }
      }
      vacancyRate {
        market { value, yearOverYearChange, yearOverYearChangeDirection }
        submarket { value, yearOverYearChange, yearOverYearChangeDirection }
      }
      submarketLeasing {
        twelveMonthSFLeased { value, yearOverYearChange }
        monthsOnMarket { value, yearOverYearChange }
      }
      submarketSalesActivity {
        twelveMonthSalesVolume2 { prevValue, currValue }
        twelveMonthAveragePrice2 { prevValue, currValue }
      }
      concessions {
        market { value, yearOverYearChange }
        submarket { value, yearOverYearChange }
      }
    }
  }
}
```

**Marketing/Communications Applications:**
- **Client Reports**: "Q3 Irvine Office Market: Cap rates 5.2%, Vacancy 8.5%"
- **Social Media**: "Newport Beach retail rents up 12% YoY - highest growth in OC"
- **Investment Advisory**: "Market timing signals suggest optimal buying window"
- **Broker Positioning**: Data-driven market commentary and expertise

---

## **ROI-Focused Implementation Priority**

### **Phase 1: Quick Wins (30-90 days)**
1. Lease Expiration Goldmine search
2. Underperforming Broker Replacement search  
3. For Sale Inventory Monitor (new listing alerts)
4. Basic property + tenant detail collection

### **Phase 2: Scale & Optimize (3-6 months)**
1. Corporate Expansion Intelligence
2. Sublease Opportunity Pipeline
3. Available Space Intelligence (complete market inventory)
4. Contact relationship mapping

### **Phase 3: Market Domination (6-12 months)**
1. Portfolio Owner Targeting
2. Distressed Asset Intelligence
3. Market Analytics Automation (marketing/communications)
4. Multi-market expansion using state data

This reference transforms CoStar data into a **systematic lead generation machine** focused exclusively on broker commission maximization and competitive advantage.