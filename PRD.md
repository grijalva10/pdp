1. login into costar
2. get surveys [list] filter by pds folder
3. get an individual survey --> give us BoundingBox which we need for the other searches



## Lease comps - these will be used to find spaces that are expiring within a certain timeframe by city

  - lookup 'Irvine, CA' to get BoundingBox
  - 


  lease deals search
  https://product.costar.com/pds/leasedeal/search - requires payload

  lease comps search
  https://product.costar.com/pds/leaseComp/result/list/leaseComps - requires payload
  

- looku
https://product.costar.com/pds/properties/281232/tenantList

payload: {
    "MaxNumberOfTenantsToReturn": 10000000,
    "SortOptions": {
        "Items": [
            {
                "SortField": "AreaOccupied",
                "Order": "Ascending"
            }
        ]
    },
    "IncludeFutureTenants": true,
    "SnapshotDate": "2025-08-22"
}
response: 
AllTenantIds [...]
Items [{
    "TenantId": 34895447,
    "TenantFullName": "Sunny Fresh Cleaners",
    "IndustryType": "Services",
    "StoreType": "Cleaners",
    "MoveStatus": null,
    "Employees": {
        "Display": "18",
        "Raw": 18
    },
    "AreaOccupied": {
        "AlternateDisplay": "3,000",
        "Display": "3,000 SF",
        "Value": "3,000",
        "Code": "[sft_i]",
        "Raw": 3000
    },
    "MoveDate": {
        "Year": "2013",
        "Month": "5",
        "Full": "May 2013",
        "Raw": "2013-05-23"
    },
    "ExpirationDate": null,
    "IsAnchor": false,
    "SortableFloor": {
        "ViewModel": {
            "Display": "1st",
            "Raw": 10000
        },
        "SortingAscendingValue": "b00000010000",
        "SortingDescendingValue": "b00000010000"
    },
    "PropertyId": 281232,
    "LCSource": "CoStar",
    "LeaseCompId": 212977641,
    "AclId": 0,
    "OwnerContactId": null,
    "LeaseOriginId": 1,
    "IndustryTypeEnum": 13
}]

https://product.costar.com/pds/properties/281232/forSaleList
https://product.costar.com/pds/properties/281232/stackingPlan


https://product.costar.com/pds/location/33.66242/-117.872888/walkscore


https://product.costar.com/pds/properties/281232


https://product.costar.com/pds/leaseDeals/273534451/contacts

https://product.costar.com/pds/leaseDeals/273534451


https://product.costar.com/pds/attachments --> dont need this yet

costar notes:


https://product.costar.com/pds/leaseComp/result/context/leaseComps



get surveys

https://product.costar.com/bff2/saved-searches/surveys

get survey

https://product.costar.com/bff2/search/saved-survey/1_f13276d8-9f10-4ab0-af27-83d9ac3ec7d2/1



these gets location filter - in this example its irvine - we will probably have to save each city individually

- https://product.costar.com/bff2/search/filters/3

payload: {
    "1": [
        25931
    ],
    "2": 1
}

response: {
    "Items": [
        {
            "Id": 25931,
            "BoundingBox": {
                "UpperLeft": {
                    "Latitude": 33.786309,
                    "Longitude": -117.8689399
                },
                "LowerRight": {
                    "Latitude": 33.591106,
                    "Longitude": -117.674419
                }
            },
            "CityId": 25931,
            "Name": "Irvine, CA"
        }
    ]
}



https://product.costar.com/pds/leaseComp/result/list/leaseComps

{
    "SearchCriteria": {
        "Lease": {
            "LeaseDeal": {
                "ExcludeSuppressedLeaseComp": true,
                "SpaceUses": [
                    1
                ],
                "LeaseExpirationDate": {
                    "Minimum": "2025/08/22",
                    "Maximum": "2026/02/22"
                }
            }
        },
        "BoundingBox": {
            "UpperLeft": {
                "Latitude": 33.75086081571709,
                "Longitude": -118.0251221599121
            },
            "LowerRight": {
                "Latitude": 33.560820264578545,
                "Longitude": -117.71098184008788
            }
        },
        "Resolution": {
            "MapHeight": 665,
            "MapWidth": 915
        },
        "Geography": {
            "CountryCode": "US"
        },
        "SearchGuid": "94b39713-3352-43f1-add3-e0e9c344f652"
    },
    "SortOptions": {
        "Items": []
    },
    "PageSize": 100,
    "PageNumber": 1
}


https://product.costar.com/pds/search/filters/mesa -- dont really need this