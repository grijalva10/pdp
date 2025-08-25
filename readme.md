
  Market Intelligence & Lead Generation

  Build Proprietary Deal Pipeline:
  - Monitor forSale.schemas.details for new listings before they hit public markets
  - Track price changes, days on market, and seller motivation indicators
  - Identify off-market opportunities through ownership change patterns

  Tenant Rep Goldmine:
  - Use leaseComps.schemas.* to build comprehensive rent comps database
  - Track lease expirations 12-18 months out for proactive outreach
  - Identify tenants expanding/contracting based on space changes

  Competitive Intelligence

  Market Positioning:
  - Analyze comparable broker performance through propertyContacts_Info
  - Track which brokers are winning deals in specific submarkets
  - Identify underperforming listings to approach sellers

  Investment Analysis:
  - Build automated cap rate and NOI tracking from assessment.schemas.parcel
  - Create market trend reports showing price per SF movements
  - Identify value-add opportunities through building data mismatches

  Client Services & Retention

  Automated Market Reports:
  - Generate custom property reports combining all schema data
  - Create "neighborhood watch" alerts for client properties
  - Track nearby comparable sales/leases automatically

  Prospecting Automation:
  - Identify property owners nearing refinancing based on loan data
  - Find expanding tenants needing more space
  - Target developers through permit and construction data


## Search for lease deals and get data

  Step 1: Login to CoStar
  - Open browser, fill credentials, wait for QR code scan

  Step 2: Search for lease deals
  - POST to /pds/leasedeal/search with Irvine, CA criteria
  - Extract lease deal IDs from response

  Step 3: Get lease deal details
  - For each ID: GET /pds/leaseDeals/{id}
  - Save individual lease deal data

  Step 4: Get contacts
  - For each ID: GET /pds/leaseDeals/{id}/contacts
  - Save individual contact data

  Step 5: Save & cleanup
  - Create summary files, print statistics, close browser


## Search for ForLease properties

1. https://product.costar.com/bff2/property/search/list-spaces
payload
{
    "0": {
        "criteria": {
            "BoundingBox": {
                "UpperLeft": {
                    "Latitude": 33.85799585839351,
                    "Longitude": -118.05148749443354
                },
                "LowerRight": {
                    "Latitude": 33.51919609693295,
                    "Longitude": -117.49187140556636
                }
            },
            "Geography": {
                "Filter": {
                    "FilterType": 3,
                    "Ids": [
                        25931
                    ]
                }
            },
            "Property": {
                "PropertyTypes": [
                    5
                ]
            },
            "Lease": {
                "ForLease": {
                    "SpaceTypes": [
                        2,
                        4,
                        1,
                        3
                    ],
                    "SpaceUses": [
                        1
                    ]
                }
            },
            "ListingType": 1
        },
        "pageSize": 20,
        "pageNumber": 1,
        "preferences": {
            "RateBasis": "month",
            "CurrencyCode": "USD",
            "BuildingAreaUnit": "SF",
            "secondaryAreaUnit": "SF",
            "AreaUom": "AC",
            "lengthUnit": "FT"
        },
        "spacePreferences": {
            "rateBasis": "month",
            "areaUnit": "AC",
            "reletSpaceName": "Direct"
        },
        "spaces": []
    },
    "1": false,
    "2": null
}

response has a dict with the key: rows
rows is a list of dicts containing spaces. we are going extract the data and we need to have the value of the key PropertyId to do the next search

2. https://product.costar.com/graphql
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

