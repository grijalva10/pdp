# CoStar API Reference Guide
## Complete Data Extraction Patterns for AI CRE Platform

### Overview
This reference documents CoStar's API endpoints and data structures for commercial real estate data extraction, organized by data type. All patterns extracted from live monitoring sessions.

---

## Core API Architecture

### Base URLs
- **GraphQL Main**: `https://product.costar.com/graphql`
- **GraphQL UI**: `https://product.costar.com/mfe-universal-ui/api/graphql`  
- **BFF REST**: `https://product.costar.com/bff2/*`
- **Property Data Service**: `https://product.costar.com/pds/*`
- **Analytics**: `https://product.costar.com/app/suite-analytics-mfe/api/*`

### Request Format
**GraphQL Structure:**
```json
{
  "operationName": "QueryName",
  "variables": { /* parameters */ },
  "query": "query QueryName($var: Type) { /* GraphQL query */ }"
}
```

---

## 1. Property Data

### Property Search
**Endpoints:**
- `POST /bff2/property/search/count` - Get search result count
- `POST /bff2/property/search/placards` - Property search results

**Search Parameters:**
```json
{
  "searchCriteria": {
    "locationFilters": {
      "countryCode": "USA",
      "market": 130,
      "city": 29208,
      "propertyType": 5
    },
    "buildingAreaRange": {"min": 10000, "max": 100000},
    "yearBuiltRange": {"min": 2000, "max": 2024},
    "availabilityFilters": {
      "availableForLease": true,
      "availableForSale": true
    }
  },
  "pagination": {"page": 1, "pageSize": 25},
  "sortBy": "relevance"
}
```

### Property Details
**GraphQL Query - Building Information:**
```graphql
query Building($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    building_Info(propertyId: $propertyId, detailContext: $detailContext) {
      propertyTypeId
      propertyDescription
      isOpportunityZone
      building {
        estimatedRent
        buildingArea
        typicalFloor
        buildingHeight
        coreFactor
        slabDistance
        ceilingHeight
        floorThickness
        buildingClass
        rooms
        units
        averageUnitSize
        columnSpacing
        cranes
        docks
        crossDocks
        driveIns
        railSpots
        levelators
        power
        elevators
        elevatorBanks
        stories
        sprinklers
        floorLoad
        parkingDescription {
          parkingRatio
          parkingType {
            type
            spaces
            cost
            acres
          }
        }
        ownerOccupied
        tenancy
        construction
        truckWells
        truckPerWell
        truckCourt
        utilities
        propertyMix {
          name
          area
          percentage
        }
        affordableUnits
        buildings
        marketSegment
        apartmentRentType
        affordableRentSubtype
        metering
        roof
        siding
        walkup
        unitsPerLargeLandAreaUnits
        apartmentOwnershipType
        numberOfBeds
        bathBedRatio
        center
        buildingDepth
        location
        retailLocation
        breeamRating
      }
      expenses {
        taxes
        operatingExpenses
        totalExpenses
      }
      walkScore
      walkScoreLink
      transitScore
      transitScoreLink
      institutionName
      propertySubtype
      propertyType
      countryCode
      renovations {
        improvementTypes
        price
        pricePerBuildingArea
        startDate
        endDate
      }
      constructionEvents {
        eventType
        eventDate
      }
    }
  }
}
```

**Variables Example:**
```json
{
  "propertyId": 280576,
  "detailContext": {
    "propertyTypeId": 5,
    "countryCode": "USA",
    "latitude": 33.6907431,
    "longitude": -117.8813033
  }
}
```

### Land Information
**GraphQL Query:**
```graphql
query Land_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    land_Info(propertyId: $propertyId, detailContext: $detailContext) {
      propertyType
      countryCode
      landType
      locationType
      zoning
      areaUnit
      secondaryAreaUnit
      grossArea
      netArea
      minDivSize
      topographyType
      maxUnits
      unitsPerArea
      unitsPerSecondaryArea
      densityAllowed
      secondaryGrossArea
      secondaryNetArea
      dimensions
      numberOfLots
      onSiteImprovement
      offSiteImprovements
      currentUse
      currentImprovements
      proposedUses
      approvals
      frontage
      taxes
      opex
      totalExpenses
      opportunityZone
      walkScore
      walkScoreLink
      transitScore
      transitScoreLink
      buildingFar
      cornerLot
    }
  }
}
```

### Property Amenities
**GraphQL Query:**
```graphql
query Amenities_Info($propertyId: Int!) {
  propertyDetail {
    amenities_Info(propertyId: $propertyId) {
      propertyType
      amenities
      unitAmenities
      roomAmenities
    }
  }
}
```

---

## 2. Leasing Data

### Available Space Information
**GraphQL Query:**
```graphql
query ForLease_Info($propertyId: Int!) {
  propertyDetail {
    forLease_Info(propertyId: $propertyId) {
      countryCode
      smallestAvailableArea
      maxContiguousArea
      numberOfSpaces
      vacantArea
      percentLeased
      rentRange
      serviceType
      isRentRangeEstimated
      additionalTMIRent
      serviceCharges
      taxes
      spaceUseSummaries {
        spaceUseLabel
        availableArea
      }
      totalAvailableArea
    }
    undisclosedAvailability(propertyId: $propertyId) {
      countryCode
      postCode
      postCodeId
      propertyTypeId
      propertyType
      count
    }
  }
}
```

### Space Details
**GraphQL Query:**
```graphql
query Space_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    space_Info(propertyId: $propertyId, detailContext: $detailContext) {
      allSpaceForLeaseIds
      totalSpacesCount
      spaces {
        floor
        sfAvailable
        spaceUse
        rent
        serviceType
        spaceForLeaseId
        title
      }
    }
  }
}
```

### Current Spaces (Date-Specific)
**REST Endpoint:**
- `GET /pds/properties/{propertyId}/spaces/{date}`
  - Example: `/pds/properties/284215/spaces/2025-08-23`

### Spaces for Lease
**REST Endpoint:**
- `POST /pds/properties/{propertyId}/spacesForLease`

**Space Data Response Example:**
```json
{
  "spaces": [
    {
      "floor": "2nd Floor",
      "sfAvailable": 15000,
      "spaceUse": "Office",
      "rent": "$25.00/SF/Year",
      "serviceType": "NNN",
      "spaceForLeaseId": "12345",
      "title": "Suite 200 - Premium Office Space"
    },
    {
      "floor": "Ground Floor",
      "sfAvailable": 8500,
      "spaceUse": "Retail",
      "rent": "$35.00/SF/Year", 
      "serviceType": "Modified Gross",
      "spaceForLeaseId": "12346",
      "title": "Ground Floor Retail"
    }
  ]
}
```

### Leasing Activity
**GraphQL Query:**
```graphql
query LeasingActivity_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    leasingActivity_Info(propertyId: $propertyId, detailContext: $detailContext) {
      total
      leaseDeals {
        signDate
        areaLeased
        rent
        serviceType
        rentType
        spaceUse
        leaseDealId
        leaseCompSource
      }
      propertyId
    }
  }
}
```

### Lease Comparables
**Endpoints:**
- `POST /pds/leaseComp/result/context/leaseComps` - Lease comp context
- `POST /pds/leaseComp/result/index/leaseCompsSimplified` - Simplified lease comps
- `POST /pds/leaseComp/result/list/leaseComps` - Full lease comp list

**Lease Comp Search:**
```json
{
  "searchCriteria": {
    "propertyId": 284215,
    "radiusInMiles": 2.0,
    "propertyTypes": [5],
    "leaseDateRange": {
      "startDate": "2022-01-01",
      "endDate": "2024-12-31"
    },
    "areaRange": {
      "min": 5000,
      "max": 50000
    },
    "rentType": "NNN",
    "spaceUse": "Office"
  },
  "pagination": {
    "page": 1,
    "pageSize": 50
  }
}
```

---

## 3. Sale & Transaction Data

### Sale Information
**GraphQL Query:**
```graphql
query Sale_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    sale_Info(propertyId: $propertyId, detailContext: $detailContext) {
      propertyId
      hasForSale
      hasComp
      forSale
      saleType
      capRate
      forSalePropertyCount
      forSalePropertyCountLabel
      status
      saleStatus
      lastSaleComp
      lastCapRate
      lastSaleType
      lastSaleDate
      lastSalePropertyCount
      lastSalePropertyCountLabel
      dateLastUpdated {
        label
        value
      }
      dateOnMarket {
        label
        value
      }
      netOperatingIncome {
        label
        value
      }
      auctionPortfolio {
        label
        value
      }
      highlights {
        label
        values
      }
      isBrokerCoOpAvailable
      isFinancingAvailable
      brokerCoOpUrl
    }
  }
}
```

### Sale Comparables Search
**Endpoints:**
- `POST /bff2/sale-comps/search/count` - Sale comp search count
- `POST /bff2/sale-comps/search/placards` - Sale comp search results

**Search Parameters:**
```json
{
  "searchCriteria": {
    "location": {
      "propertyId": 280576,
      "radiusInMiles": 3.0
    },
    "propertyFilters": {
      "propertyTypes": [5],
      "buildingAreaRange": {"min": 10000, "max": 100000},
      "yearBuiltRange": {"min": 1990, "max": 2024}
    },
    "transactionFilters": {
      "saleDateRange": {
        "startDate": "2020-01-01",
        "endDate": "2024-08-25"
      },
      "priceRange": {"min": 1000000, "max": 50000000}
    }
  }
}
```

---

## 4. Market Analytics Data

### Market Conditions
**GraphQL Query:**
```graphql
query MarketConditions_Info($propertyId: Int!, $marketDate: String) {
  propertyDetail {
    marketConditions_Info(propertyId: $propertyId, marketDate: $marketDate) {
      askingRent {
        market { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        submarket { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        submarketStar { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        subjectProperty { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
      }
      vacancyRate {
        market { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        submarket { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        submarketStar { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        subjectProperty { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
      }
      submarketLeasing {
        twelveMonthSFLeased { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
        monthsOnMarket { 
          value
          yearOverYearChange
          yearOverYearChangeDirection 
        }
      }
      submarketSalesActivity {
        twelveMonthSalesVolume2 { 
          prevValue
          currValue 
        }
        twelveMonthAveragePrice2 { 
          prevValue
          currValue 
        }
      }
      concessions {
        market { 
          value
          yearOverYearChange 
        }
        submarket { 
          value
          yearOverYearChange 
        }
      }
      underConstructionUnits {
        market { 
          value
          yearOverYearChange 
        }
      }
    }
  }
}
```

### Analytics API Endpoints
**Time Series Data:**
- `POST /app/suite-analytics-mfe/api/analytic-results/time-series`

**Discrete Analytics:**
- `POST /app/suite-analytics-mfe/api/analytic-results/discrete`

**Market Analytics:**
- `POST /app/suite-analytics-mfe/api/market-analytics/geography-detail`
- `POST /app/suite-analytics-mfe/api/market-analytics/property-detail`
- `GET /app/suite-analytics-mfe/api/market-analytics/property-context/{propertyId}`

**Analytics Request Pattern:**
```json
{
  "filters": {
    "geography": {
      "market": 130,
      "submarket": 26
    },
    "propertyType": 5,
    "dateRange": {
      "start": "2020-Q1",
      "end": "2024-Q3"
    }
  },
  "metrics": ["askingRent", "vacancyRate", "absorption", "construction"],
  "aggregation": "quarterly"
}
```

---

## 5. Contact & Ownership Data

### Property Contacts
**GraphQL Query:**
```graphql
query PropertyContacts_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    propertyContacts_Info(propertyId: $propertyId, detailContext: $detailContext) {
      trueOwner
      hotelOperator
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
      freeHolder
    }
  }
}
```

### Tenant Information
**GraphQL Query:**
```graphql
query Tenants_Info($propertyId: Int!) {
  propertyDetail {
    tenants_Info(propertyId: $propertyId, maxNumberOfTenants: 5) {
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
```

### Current Tenant List
**REST Endpoint:**
- `POST /pds/properties/{propertyId}/tenantList`

### Historical Tenant List
**REST Endpoint:**
- `POST /pds/properties/{propertyId}/tenantList/historic`

### Stacking Plan
**REST Endpoints:**
- `GET /pds/properties/{propertyId}/stackingPlan` - Current stacking plan
- `POST /pds/properties/{propertyId}/stackingPlan/historic` - Historical stacking plan

**Tenant Data Response Example:**
```json
{
  "totalTenants": 12,
  "numberOfAnchorTenants": 2,
  "tenants": [
    {
      "tenantId": 54321,
      "tenantKey": "tenant_54321",
      "tenantName": "Major Corporation Inc",
      "leaseExpirationDate": {
        "display": "Dec 2027",
        "raw": "2027-12-31"
      },
      "areaOccupied": {
        "display": "25,000",
        "fullDisplay": "25,000 SF",
        "raw": 25000,
        "uom": "SF"
      },
      "isAnchor": true
    },
    {
      "tenantId": 54322,
      "tenantKey": "tenant_54322", 
      "tenantName": "Regional Business LLC",
      "leaseExpirationDate": {
        "display": "Jun 2026",
        "raw": "2026-06-30"
      },
      "areaOccupied": {
        "display": "8,500",
        "fullDisplay": "8,500 SF",
        "raw": 8500,
        "uom": "SF"
      },
      "isAnchor": false
    }
  ]
}
```

### Contact Lookup
**Endpoint:**
- `GET /bff2/user/costarContacts/USA/{locationId}/{contactId}`

---

## 6. Location & Demographics Data

### Demographics
**Endpoint:**
- `GET /bff2/demographics/resources/USA/{id}`

**Property Demographics:**
```json
POST /pds/properties/{propertyId}/demographics
{
  "radiusInMiles": 3.0,
  "demographicCategories": [
    "population",
    "income",
    "employment",
    "householdComposition"
  ]
}
```

### Transportation & Transit
**GraphQL Query:**
```graphql
query Transit_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {
  propertyDetail {
    transit_Info(propertyId: $propertyId, detailContext: $detailContext) {
      airports {
        name
        transitType
        distance { value, code, raw }
        driveTime { value, code, raw }
        walkTime { value, code, raw }
      }
      commuterRail {
        name
        transitType
        distance { value, code, raw }
        driveTime { value, code, raw }
        walkTime { value, code, raw }
      }
      railTerminals {
        name
        transitType
        distance { value, code, raw }
        driveTime { value, code, raw }
        walkTime { value, code, raw }
      }
      seaports {
        name
        transitType
        distance { value, code, raw }
        driveTime { value, code, raw }
        walkTime { value, code, raw }
      }
      subways {
        name
        transitType
        distance { value, code, raw }
        driveTime { value, code, raw }
        walkTime { value, code, raw }
      }
    }
  }
}
```

### Location Context
**Endpoints:**
- `GET /pds/location/{lat}/{lng}/traffic`
- `GET /pds/location/{lat}/{lng}/walkscore`
- `GET /pds/properties/{lat}/{lng}/transportation`

---

## 7. Financial Data

### CMBS Financial Information
**GraphQL Query:**
```graphql
query CMBSFinancials_Loans_Info($request: FinancialDataRequest) {
  propertyDetail {
    cmbs_financial_info_loans(request: $request) {
      propertyType
      perAreaDataAvailable
      countryCode
      geographyName
      loanInfo {
        updatedDate
      }
      marketStatementYears
      marketFinancialData {
        financialAccount
        accountData {
          endDate
          financialType
          amountType
          account
          category
          amount
          amountPerArea
        }
      }
      loans {
        id
        originationDate
        statementYears
        financialData {
          financialAccount
          accountData {
            endDate
            financialType
            amountType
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

**Variables Example:**
```json
{
  "request": {
    "propertyId": 280576,
    "getMarketFinancials": false,
    "userPreferences": {
      "marketId": null,
      "subDivisionId": null,
      "RateBasis": "month",
      "areaUnit": "AC",
      "buildingAreaUnit": "SF",
      "currencyCode": "USD",
      "lengthUnit": "FT",
      "distanceUnit": "MI",
      "countryInGlobal": "USA"
    }
  }
}
```

### Property DCF Analysis
**Endpoint:**
- `GET /pds/property/{propertyId}/leaseDcfs`

---

## 8. Search Filters & Lookup Values

### Filter Options
**Endpoints:**
- `GET /pds/search/filters/LeaseDealRentType/US/en-US`
- `GET /pds/search/filters/LeaseDealSourceType/US/en-US`
- `GET /pds/search/filters/LeaseDealStatus/US/en-US`
- `GET /pds/search/filters/LeaseType/US/en-US`
- `GET /pds/search/filters/SharingPermissionType/US/en-US`
- `GET /pds/search/filters/market/US/en-US`

### Lookup Values
**Endpoint:**
- `GET /pds/search/lookupvalues/US/en-US`

**Response Structure:**
```json
{
  "propertyTypes": [
    {"id": 1, "name": "Office"},
    {"id": 2, "name": "Retail"},
    {"id": 3, "name": "Industrial"},
    {"id": 4, "name": "Apartment"},
    {"id": 5, "name": "Hotel"}
  ],
  "rentTypes": [
    {"code": "NNN", "description": "Triple Net"},
    {"code": "GROSS", "description": "Gross"},
    {"code": "MOD_GROSS", "description": "Modified Gross"}
  ],
  "spaceUses": [
    {"id": 1, "name": "General Office"},
    {"id": 2, "name": "Medical Office"},
    {"id": 3, "name": "Retail"},
    {"id": 4, "name": "Warehouse"}
  ]
}
```

---

## 9. Common Parameters & Variables

### Geographic Context
```json
{
  "detailContext": {
    "propertyTypeId": 5,
    "countryCode": "USA",
    "forSaleId": null,
    "listingId": null,
    "latitude": 33.6907431,
    "longitude": -117.8813033,
    "tenXListingId": null,
    "fundKey": null,
    "isNoteAuction": null
  }
}
```

### Location Filters
```json
{
  "locationFilters": {
    "continent": null,
    "subContinent": null,
    "countryCode": "USA",
    "marketType": "CoStarMarket",
    "market": 130,
    "submarketCluster": null,
    "city": 29208,
    "propertyType": 5,
    "tier1": null,
    "countryDivisionType": null,
    "countryDivisionNarrowSearchBy": null,
    "tier2": 5
  }
}
```

### User Preferences
```json
{
  "userPreferences": {
    "marketId": null,
    "subDivisionId": null,
    "RateBasis": "month",
    "areaUnit": "AC",
    "buildingAreaUnit": "SF",
    "flexTreatment": "Industrial",
    "reletSpaceName": "Direct",
    "resultPageSize": "4",
    "defaultTab": "1",
    "selectedCultureGlobalized": "en-US",
    "currencyCode": "USD",
    "lengthUnit": "FT",
    "distanceUnit": "MI",
    "countryInGlobal": "USA"
  }
}
```

---

## Data Extraction Summary

### Key CRE Data Available:
1. **Property Specifications**: Building area, year built, class, amenities, parking
2. **Space-Level Data**: Individual spaces, floor plans, availability, rental rates per space
3. **Tenant Information**: Current tenants, lease terms, occupancy, stacking plans, historical tenancy
4. **Financial Metrics**: Rent, expenses, sale prices, cap rates, NOI
5. **Market Conditions**: Vacancy rates, asking rents, absorption, YoY changes  
6. **Leasing Activity**: Lease deals, lease terms, leasing activity history
7. **Transaction History**: Sale comps, transaction details, pricing trends
8. **Location Analytics**: Demographics, walk scores, transit access
9. **Contact Information**: Owners, property managers, leasing agents
10. **Market Analytics**: Time-series data, market comparisons, forecasts

### Search Capabilities:
- Geographic filtering (market, submarket, radius)
- Property type and specifications  
- Financial criteria (rent/price ranges)
- Date ranges for transactions
- Availability status
- Building characteristics

This reference provides the core data extraction patterns needed to integrate CoStar's commercial real estate data into AI platforms and analytical systems.