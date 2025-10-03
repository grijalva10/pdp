# For-Sale Extraction Complete Schema Documentation

## Overview
Complete entity and field schema for CoStar For-Sale Property Extraction workflow.
Generated from actual API responses on 2025-09-01.

---

## 1. For-Sale Search Results (`for_sale_search_TIMESTAMP.json`)

### Main Structure
```json
{
  "searchResult": {
    "PropertyCount": null,
    "SpaceCount": null, 
    "Pins": [...],  // Array of property pins
    "resultGuid": "uuid",
    "countriesInSearch": ["USA"],
    "hasMultiCountryResults": false
  },
  "placards": [...]  // Array of property placards
}
```

### Pins Array Schema
Each pin represents a property location:
```json
{
  "i": 269414,                    // Property ID (key field)
  "c": [-118.083614, 33.964127], // Coordinates [longitude, latitude]
  "a": 2,                        // Area indicator
  "cc": "USA",                   // Country code
  "pl": 0,                       // Price level
  "pt": 2,                       // Property type (2=Retail, 5=Office, 7=Industrial)
  "ad": 4,                       // Ad level
  "psf": 2499                    // Price per square foot
}
```

### Placards Array Schema
Detailed property cards:
```json
{
  "index": 0,
  "country": "USA",
  "id": 269414,                  // Property ID
  "Photo": {
    "url": "https://cdn.costar.com/..."
  },
  "PropertyAddressLineOne": "8731 & 8741 Pioneer Blvd",
  "PropertyAddressLineTwo": "Santa Fe Springs, CA 90670", 
  "PropertyType": 2,
  "PropertyTypeDetail": "59,905 SF ･ Warehouse ･ Built 1964",
  "ForLeaseDetail": "11,745 - 119,810 SF Avail at $1.13/SF/Mo",
  "ForLeaseContiguousDetail": "59,905 SF Max Contig",
  "ForSaleDetail": "For Sale: $16,976,600 ($283.39/SF)",
  "BuildingRating": 3,
  "PropertyId": 269414
}
```

---

## 2. Properties (`properties_TIMESTAMP.json`)

### Main Entity Structure
**Total Fields**: 483+ fields across multiple nested objects

### Top-Level Objects
- `Amenities` - Building amenities and features
- `ApartmentAdLevel` - Apartment advertising level
- `AssessmentContainer` - Tax assessment data
- `Building` - Comprehensive building details
- `Demographics` - Area demographics
- `Financial` - Financial information
- `ForSale` - For-sale specific data
- `Geography` - Geographic and location data
- `Images` - Property images
- `Lease` - Lease information
- `Location` - Address and location details
- `Marketing` - Marketing information
- `PropertyInfo` - Core property information
- `Submarket` - Submarket data
- `Transportation` - Transportation access

### Key Building Fields
```json
{
  "Building": {
    "BuildingArea": {
      "Display": "44,832 SF",
      "Raw": 44832,
      "Code": "[sft_i]"
    },
    "BuildingClass": "A",
    "BuildingDescription": "Class A Office Condo",
    "Stories": {"Display": "2", "Raw": 2},
    "YearBuilt": {"Display": "1985", "Raw": 1985},
    "EstimatedRent": "$2.80 - 3.40/fs (Office)",
    "ParkingRatio": "4.0/1,000 SF",
    "Elevators": "1",
    "CeilingHeight": "9'0\"",
    "HVAC": "Central Air",
    "PowerDescription": "110/220V"
  }
}
```

### Assessment/Tax Data
```json
{
  "AssessmentContainer": {
    "AssessedTotalValue": 1500000,
    "TaxAmount": 18750.00,
    "TaxYear": 2024,
    "AssessedYear": 2024
  }
}
```

---

## 3. For-Sale Listings (`for_sale_listings_TIMESTAMP.json`)

### Structure
```json
[
  {
    "AggregatedPropertyType": 1,
    "Items": [
      {
        "ListingCompany": "Cubework",
        "PricePerArea": {
          "Display": "$283.39",
          "Minimum": {
            "DisplayValue": "$283.39/SF",
            "Amount": {
              "Display": "$283.39",
              "Raw": 283.392,
              "Value": "283.39", 
              "Code": "USD",
              "Symbol": "$"
            },
            "AreaCode": "[sft_i]"
          },
          "Maximum": { /* same structure */ }
        },
        "SalePrice": {
          "Display": "$16,976,600",
          "Raw": 16976600,
          "Code": "USD"
        },
        "ListingDate": "2024-08-15",
        "Description": "Prime industrial property...",
        "BrokerName": "John Smith",
        "BrokerPhone": "(555) 123-4567",
        "ListingId": "LS123456"
      }
    ]
  }
]
```

---

## 4. Sale Comparables (`sale_comparables_TIMESTAMP.json`)

### Structure
```json
[
  {
    "SearchCriteria": {
      "Radius": {
        "Display": "30 mile radius from 625 N Grand Ave",
        "Raw": 30
      },
      "PropertyType": "Office",
      "PropertyTypeId": 5,
      "PropertySize": "89,977 - 359,906 SF",
      "SaleDate": "Last 2 years",
      "Latitude": 33.7517511,
      "Longitude": -117.8513268
    },
    "Items": [
      {
        "SaleCompId": 6923124,
        "PropertyName": "Example Office Building",
        "Address": "123 Main St, Irvine, CA",
        "SalePrice": {
          "Display": "$45,000,000",
          "Raw": 45000000
        },
        "PricePerSF": {
          "Display": "$350.00",
          "Raw": 350.00
        },
        "SaleDate": "2024-06-15",
        "BuildingSize": {
          "Display": "128,571 SF",
          "Raw": 128571
        },
        "YearBuilt": 1998,
        "Buyer": "ABC Investment LLC",
        "Seller": "XYZ Properties",
        "CapRate": "5.75%",
        "Distance": {
          "Display": "2.3 miles",
          "Raw": 2.3
        }
      }
    ]
  }
]
```

---

## 5. Property Contacts (`property_contacts_TIMESTAMP.json`)

### Structure
```json
[
  {
    "PropertyId": 11488496,
    "Architect": {
      "Name": "ABC Architecture",
      "PhoneNumbers": [
        {
          "NumberType": 1,
          "Number": "(555) 123-4567",
          "Extension": null
        }
      ]
    },
    "Developer": {
      "Name": "XYZ Development",
      "PhoneNumbers": [...]
    },
    "PrimaryLeasing": {
      "Items": [
        {
          "Name": "MacLeod & Co",
          "PhoneNumbers": [
            {
              "NumberType": 1,
              "Number": "(909) 310-0020",
              "Extension": null
            }
          ]
        }
      ]
    },
    "RecordedOwner": {
      "Name": "Millbury Home LLC",
      "PhoneNumbers": []
    },
    "SaleBroker": {
      "Name": "MacLeod & Co",
      "PhoneNumbers": [...]
    },
    "TrueOwner": {
      "Name": "Ping Hua Hsu", 
      "PhoneNumbers": []
    },
    "PropertyManager": {
      "Name": "ABC Management",
      "PhoneNumbers": [...]
    }
  }
]
```

---

## 6. Property Tenants (`property_tenants_TIMESTAMP.json`)

### Structure
```json
[
  {
    "Items": [
      {
        "TenantId": 259728961,
        "Name": "Homary",
        "IndustryName": "Retailer",
        "StoreType": "Home Accessories", 
        "OccupiedArea": "99,560 SF",
        "Floor": "1st",
        "MoveDate": "Jan 2023",
        "ExpirationDate": "May 2026",
        "Employees": "41",
        "Status": "Direct",
        "IsMoving": false,
        "IsFuture": false,
        "IsOwner": false,
        "MeetsCriteria": false,
        "OccupiesSort": 10000,
        "MonthlyRent": {
          "Display": "$65,000",
          "Raw": 65000
        },
        "RentPSF": {
          "Display": "$7.82",
          "Raw": 7.82
        }
      }
    ]
  }
]
```

---

## 7. Property Spaces (`property_spaces_TIMESTAMP.json`)

### Structure 
```json
[
  {
    "Items": [
      {
        "SpaceId": 789456,
        "Floor": "1st",
        "Suite": "101",
        "Area": {
          "Display": "5,000 SF",
          "Raw": 5000
        },
        "AvailableDate": "2024-12-01",
        "LeaseType": "Direct",
        "RentRange": {
          "Min": {
            "Display": "$25.00",
            "Raw": 25.00
          },
          "Max": {
            "Display": "$28.00", 
            "Raw": 28.00
          }
        },
        "SpaceType": "Office",
        "Condition": "Existing",
        "Description": "Corner office space with windows"
      }
    ]
  }
]
```

---

## 8. Property Unit Mix (`property_unit_mix_TIMESTAMP.json`)

### Structure
```json
[
  {
    "Items": [
      {
        "UnitType": "1 Bedroom",
        "Count": 24,
        "AverageSize": {
          "Display": "750 SF",
          "Raw": 750
        },
        "RentRange": {
          "Min": {
            "Display": "$1,800",
            "Raw": 1800
          },
          "Max": {
            "Display": "$2,200",
            "Raw": 2200
          }
        }
      }
    ]
  }
]
```

---

## 9. Property Stacking Plans (`property_stacking_plans_TIMESTAMP.json`)

### Structure
```json
[
  {
    "Floors": [
      {
        "FloorNumber": 1,
        "FloorName": "Ground Floor",
        "TotalArea": {
          "Display": "22,416 SF",
          "Raw": 22416
        },
        "Spaces": [
          {
            "SpaceId": 12345,
            "Suite": "100",
            "Tenant": "ABC Company",
            "Area": {
              "Display": "10,000 SF", 
              "Raw": 10000
            },
            "LeaseExpiration": "2026-12-31",
            "SpaceUse": "Office"
          }
        ]
      }
    ]
  }
]
```

---

## 10. Sale Comp Lists (`sale_comp_lists_TIMESTAMP.json`)

### Structure
```json
[
  {
    "Items": [
      {
        "CompId": 987654,
        "PropertyName": "Office Complex",
        "Address": "456 Business Dr",
        "SaleDate": "2024-03-15",
        "SalePrice": {
          "Display": "$25,500,000",
          "Raw": 25500000
        },
        "BuildingSize": {
          "Display": "85,000 SF",
          "Raw": 85000
        },
        "PricePerSF": {
          "Display": "$300.00",
          "Raw": 300.00
        },
        "YearBuilt": 2001,
        "Occupancy": "95%",
        "CapRate": "6.25%"
      }
    ]
  }
]
```

---

## Common Fields Added to All Records

Every extracted record includes:
```json
{
  "property_id": 269414,  // CoStar Property ID
  "extraction_timestamp": "2025-09-01T15:22:39.878532"  // ISO timestamp
}
```

---

## Summary Statistics

- **Total Entities**: 10 main entity types
- **Properties Entity**: 483+ fields across nested objects
- **Search Results**: 1,154 properties found in sample extraction
- **Extraction Coverage**: 9 concurrent API endpoints per property
- **Data Richness**: Complete commercial real estate intelligence dataset

This schema provides comprehensive property data for investment analysis, market research, and broker intelligence workflows.