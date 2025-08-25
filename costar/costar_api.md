https://product.costar.com/graphql
payload
[
    {
        "operationName": "Sale_Info",
        "variables": {
            "propertyId": 5545083,
            "detailContext": {
                "propertyTypeId": 5,
                "countryCode": "USA",
                "forSaleId": null,
                "listingId": null,
                "latitude": 33.630019,
                "longitude": -117.730936,
                "tenXListingId": null,
                "fundKey": null,
                "isNoteAuction": null
            }
        },
        "query": "query Sale_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    sale_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      header\n      ...saleICFields\n      ...auctionSaleICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment saleICFields on Sale_Info {\n  propertyId\n  hasForSale\n  hasComp\n  forSale\n  saleType\n  capRate\n  forSalePropertyCount\n  forSalePropertyCountLabel\n  status\n  saleStatus\n  lastSaleComp\n  lastCapRate\n  lastSaleType\n  lastSaleDate\n  lastSalePropertyCount\n  lastSalePropertyCountLabel\n  __typename\n}\n\nfragment auctionSaleICFields on Sale_Info {\n  dateLastUpdated {\n    label\n    value\n    __typename\n  }\n  dateOnMarket {\n    label\n    value\n    __typename\n  }\n  netOperatingIncome {\n    label\n    value\n    __typename\n  }\n  auctionPortfolio {\n    label\n    value\n    __typename\n  }\n  highlights {\n    label\n    values\n    __typename\n  }\n  isBrokerCoOpAvailable\n  isFinancingAvailable\n  brokerCoOpUrl\n  __typename\n}"
    },
    {
        "operationName": "PropertyForSaleHighlights_Info",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query PropertyForSaleHighlights_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    propertyForSaleHighlights(\n      propertyId: $propertyId\n      detailContext: $detailContext\n    ) {\n      header\n      highlights\n      propertyId\n      tenXListingId\n      __typename\n    }\n    __typename\n  }\n}"
    },
    {
        "operationName": "Building",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query Building($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    building_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...buildingICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment buildingICFields on Building_Info {\n  propertyTypeId\n  propertyDescription\n  isOpportunityZone\n  building {\n    estimatedRent\n    buildingArea\n    typicalFloor\n    buildingHeight\n    coreFactor\n    slabDistance\n    ceilingHeight\n    floorThickness\n    buildingClass\n    rooms\n    units\n    averageUnitSize\n    columnSpacing\n    cranes\n    docks\n    crossDocks\n    driveIns\n    railSpots\n    railLine\n    levelators\n    power\n    averageRoomSize\n    hotelBrand\n    hotelChain\n    elevators\n    elevatorBanks\n    stories\n    sprinklers\n    floorLoad\n    parkingDescription {\n      parkingRatio\n      parkingType {\n        type\n        spaces\n        cost\n        acres\n        __typename\n      }\n      __typename\n    }\n    ownerOccupied\n    tenancy\n    construction\n    truckWells\n    truckPerWell\n    truckCourt\n    utilities\n    propertyMix {\n      name\n      area\n      percentage\n      __typename\n    }\n    affordableUnits\n    buildings\n    marketSegment\n    apartmentRentType\n    affordableRentSubtype\n    metering\n    roof\n    siding\n    walkup\n    unitsPerLargeLandAreaUnits\n    apartmentOwnershipType\n    numberOfBeds\n    bathBedRatio\n    center\n    buildingDepth\n    location\n    retailLocation\n    breeamRating\n    hospitality {\n      rooms\n      hotelLocationType\n      meetingSpace\n      meetingSpaceMaxContig\n      primaryCorridor\n      isAllSuites\n      __typename\n    }\n    __typename\n  }\n  labSpace\n  land\n  buildingPark\n  expenses {\n    taxes\n    operatingExpenses\n    totalExpenses\n    __typename\n  }\n  walkScore\n  walkScoreLink\n  transitScore\n  transitScoreLink\n  institutionName\n  propertySubtype\n  propertyType\n  countryCode\n  renovations {\n    improvementTypes\n    price\n    pricePerBuildingArea\n    startDate\n    endDate\n    __typename\n  }\n  constructionEvents {\n    eventType\n    eventDate\n    __typename\n  }\n  __typename\n}"
    },
    {
        "operationName": "Land_Info",
        "variables": {
            "propertyId": 5545083,
            "detailContext": {
                "propertyTypeId": 5,
                "countryCode": "USA",
                "forSaleId": null,
                "listingId": null,
                "latitude": 33.630019,
                "longitude": -117.730936,
                "tenXListingId": null,
                "fundKey": null,
                "isNoteAuction": null
            }
        },
        "query": "query Land_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    land_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...landICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment landICFields on Land_Info {\n  propertyType\n  countryCode\n  landType\n  locationType\n  zoning\n  areaUnit\n  secondaryAreaUnit\n  grossArea\n  netArea\n  minDivSize\n  topographyType\n  maxUnits\n  unitsPerArea\n  unitsPerSecondaryArea\n  densityAllowed\n  secondaryGrossArea\n  secondaryNetArea\n  dimensions\n  numberOfLots\n  onSiteImprovement\n  offSiteImprovements\n  currentUse\n  currentImprovements\n  proposedUses\n  approvals\n  frontage\n  taxes\n  opex\n  totalExpenses\n  opportunityZone\n  walkScore\n  walkScoreLink\n  transitScore\n  transitScoreLink\n  buildingFar\n  cornerLot\n  __typename\n}"
    },
    {
        "operationName": "Amenities_Info",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query Amenities_Info($propertyId: Int!) {\n  propertyDetail {\n    amenities_Info(propertyId: $propertyId) {\n      ...amenitiesICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment amenitiesICFields on Amenities_Info {\n  propertyType\n  amenities\n  unitAmenities\n  roomAmenities\n  __typename\n}"
    },
    {
        "operationName": "BuildingNotes_Info",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query BuildingNotes_Info($propertyId: Int!) {\n  propertyDetail {\n    buildingNotes_Info(propertyId: $propertyId) {\n      ...buildingNotesICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment buildingNotesICFields on BuildingNotes_Info {\n  propertyTypeId\n  note\n  __typename\n}"
    },
    {
        "operationName": "ForLease_Info",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query ForLease_Info($propertyId: Int!, $saleDate: String, $compEntityId: Int) {\n  propertyDetail {\n    forLease_Info(\n      propertyId: $propertyId\n      saleDate: $saleDate\n      compEntityId: $compEntityId\n    ) {\n      ...forLeaseICFields\n      __typename\n    }\n    undisclosedAvailability(propertyId: $propertyId) {\n      countryCode\n      postCode\n      postCodeId\n      propertyTypeId\n      propertyType\n      count\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment forLeaseICFields on ForLease_Info {\n  countryCode\n  smallestAvailableArea\n  maxContiguousArea\n  numberOfSpaces\n  vacantArea\n  percentLeased\n  rentRange\n  serviceType\n  isRentRangeEstimated\n  additionalTMIRent\n  serviceCharges\n  taxes\n  spaceUseSummaries {\n    spaceUseLabel\n    availableArea\n    __typename\n  }\n  totalAvailableArea\n  __typename\n}"
    },
    {
        "operationName": "Space_Info",
        "variables": {
            "propertyId": 5545083,
            "detailContext": {
                "propertyTypeId": 5,
                "countryCode": "USA",
                "forSaleId": null,
                "listingId": null,
                "latitude": 33.630019,
                "longitude": -117.730936,
                "tenXListingId": null,
                "fundKey": null,
                "isNoteAuction": null
            }
        },
        "query": "query Space_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    space_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...spaceICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment spaceICFields on Space_Info {\n  allSpaceForLeaseIds\n  totalSpacesCount\n  spaces {\n    floor\n    sfAvailable\n    spaceUse\n    rent\n    serviceType\n    spaceForLeaseId\n    title\n    __typename\n  }\n  __typename\n}"
    },
    {
        "operationName": "PropertyForLeaseHighlights_Info",
        "variables": {
            "propertyId": 5545083
        },
        "query": "query PropertyForLeaseHighlights_Info($propertyId: Int!) {\n  propertyDetail {\n    propertyForLeaseHighlights(propertyId: $propertyId) {\n      header\n      highlights\n      propertyId\n      __typename\n    }\n    __typename\n  }\n}"
    },
    {
        "operationName": "PropertyContacts_Info",
        "variables": {
            "propertyId": 5545083,
            "detailContext": {
                "propertyTypeId": 5,
                "countryCode": "USA",
                "forSaleId": null,
                "listingId": null,
                "latitude": 33.630019,
                "longitude": -117.730936,
                "tenXListingId": null,
                "fundKey": null,
                "isNoteAuction": null
            }
        },
        "query": "query PropertyContacts_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    propertyContacts_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...propertyContactsICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment propertyContactsICFields on PropertyContacts_Info {\n  trueOwner\n  hotelOperator\n  recordedOwner\n  ownerType\n  developer\n  propertyManager\n  architect\n  primaryLeasing\n  leasingCompany\n  sublet\n  saleBroker\n  parentCompany\n  freeHolder\n  __typename\n}"
    }
]



newwwww

{
    "operationName": "LoanICContainerOverview",
    "variables": {
        "propertyId": 280576
    },
    "query": "query LoanICContainerOverview($propertyId: Int!) {\n  propertyDetail {\n    loanOverview(propertyId: $propertyId) {\n      ...LoanOverviewFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment LoanOverviewFields on loanOverview {\n  activeLoans {\n    key\n    propertyLoanId\n    propertyLoanCollateralId\n    originationDate\n    __typename\n  }\n  historyCount\n  notesCount\n  hasRecentCMBSLoan\n  hasRecentNonCMBSLoan\n  hasNonCMBSHistory\n  __typename\n}"
}

{
    "operationName": "CMBSFinancials_Loans_Info",
    "variables": {
        "request": {
            "propertyId": 280576,
            "getMarketFinancials": false,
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
                "useNewDetailPage": null,
                "selectedCultureGlobalized": "en-US",
                "currencyCode": "USD",
                "lengthUnit": "FT",
                "distanceUnit": "MI",
                "countryInGlobal": "USA"
            }
        }
    },
    "query": "query CMBSFinancials_Loans_Info($request: FinancialDataRequest) {\n  propertyDetail {\n    cmbs_financial_info_loans(request: $request) {\n      propertyType\n      perAreaDataAvailable\n      countryCode\n      geographyName\n      loanInfo {\n        updatedDate\n        __typename\n      }\n      marketStatementYears\n      marketFinancialData {\n        financialAccount\n        accountData {\n          endDate\n          financialType\n          amountType\n          account\n          category\n          amount\n          amountPerArea\n          __typename\n        }\n        __typename\n      }\n      loans {\n        id\n        originationDate\n        statementYears\n        financialData {\n          financialAccount\n          accountData {\n            endDate\n            financialType\n            amountType\n            account\n            category\n            amount\n            amountPerArea\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}"
}
{
    "operationName": "Tenants_Info",
    "variables": {
        "propertyId": 280576
    },
    "query": "query Tenants_Info($propertyId: Int!) {\n  propertyDetail {\n    tenants_Info(propertyId: $propertyId, maxNumberOfTenants: 5) {\n      ...tenantICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment tenantICFields on Tenants_Info {\n  totalTenants\n  numberOfAnchorTenants\n  tenants {\n    tenantId\n    tenantKey\n    tenantName\n    leaseExpirationDate {\n      display\n      raw\n      __typename\n    }\n    areaOccupied {\n      display\n      fullDisplay\n      raw\n      uom\n      __typename\n    }\n    isAnchor\n    __typename\n  }\n  __typename\n}"
}{
    "operationName": "Transit_Info",
    "variables": {
        "propertyId": 280576
    },
    "query": "query Transit_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    transit_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...transitICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment transitICFields on Transit_Info {\n  airports {\n    name\n    transitType\n    distance {\n      value\n      code\n      raw\n      __typename\n    }\n    driveTime {\n      value\n      code\n      raw\n      __typename\n    }\n    walkTime {\n      value\n      code\n      raw\n      __typename\n    }\n    __typename\n  }\n  commuterRail {\n    name\n    transitType\n    distance {\n      value\n      code\n      raw\n      __typename\n    }\n    driveTime {\n      value\n      code\n      raw\n      __typename\n    }\n    walkTime {\n      value\n      code\n      raw\n      __typename\n    }\n    __typename\n  }\n  railTerminals {\n    name\n    transitType\n    transitType\n    distance {\n      value\n      code\n      raw\n      __typename\n    }\n    driveTime {\n      value\n      code\n      raw\n      __typename\n    }\n    walkTime {\n      value\n      code\n      raw\n      __typename\n    }\n    __typename\n  }\n  seaports {\n    name\n    transitType\n    distance {\n      value\n      code\n      raw\n      __typename\n    }\n    driveTime {\n      value\n      code\n      raw\n      __typename\n    }\n    walkTime {\n      value\n      code\n      raw\n      __typename\n    }\n    __typename\n  }\n  subways {\n    name\n    transitType\n    distance {\n      value\n      code\n      raw\n      __typename\n    }\n    driveTime {\n      value\n      code\n      raw\n      __typename\n    }\n    walkTime {\n      value\n      code\n      raw\n      __typename\n    }\n    __typename\n  }\n  __typename\n}"
}

{
    "operationName": "LeasingActivity_Info",
    "variables": {
        "propertyId": 280576,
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
    },
    "query": "query LeasingActivity_Info($propertyId: Int!, $detailContext: PropertyDetailContext) {\n  propertyDetail {\n    leasingActivity_Info(propertyId: $propertyId, detailContext: $detailContext) {\n      ...leasingActivityICFields\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment leasingActivityICFields on LeasingActivity_Info {\n  total\n  leaseDeals {\n    signDate\n    areaLeased\n    rent\n    serviceType\n    rentType\n    spaceUse\n    leaseDealId\n    leaseCompSource\n    __typename\n  }\n  propertyId\n  __typename\n}"
}