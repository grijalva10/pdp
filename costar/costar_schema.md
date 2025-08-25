define("saleType", ["saleTypes"], function(n) {
    "use strict";
    return function(t, i) {
        t = t || [];
        i = i || [];
        var r = t.length
          , u = i.length;
        return r > 0 && u > 0 ? n.PropertyCondoPortfolio : r > 1 ? n.PropertyPortfolio : u > 1 ? n.CondoPortfolio : 1 === r ? n.IndividualProperty : n.IndividualCondo
    }
});
define("saleTypes", function() {
    "use strict";
    return {
        IndividualProperty: 1,
        IndividualCondo: 2,
        CondoPortfolio: 3,
        PropertyPortfolio: 4,
        PropertyCondoPortfolio: 5
    }
});
define("assessment.schemas.parcel", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            SaleLoanDetail: {
                OwnerName: "sample",
                AdditionalOwnerName1: "sample",
                AdditionalOwnerName2: "sample",
                AddressLineOne: "sample",
                AddressLineTwo: "sample",
                OwnerPhone: {
                    NumberType: 1,
                    Number: "sample",
                    Desc: "sample"
                },
                SellerName: "sample",
                SaleDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                RecordedDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                DocumentNumber: "sample",
                ExciseNumber: "sample",
                SalePrice: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                DeedType: "sample",
                TitleCompanyName: "sample",
                LenderName: "sample",
                FirstLoanAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                SecondLoanAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PropertyDetail: {
                AddressLineOne: "sample",
                AddressLineTwo: "sample",
                LotNumber: "sample",
                County: "sample",
                AlternateParcelNumber: "sample",
                BuildingArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                LowPrecisionLandArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Stories: {
                    Display: "sample",
                    Raw: {}
                },
                YearBuilt: "sample",
                EffectiveYearBuilt: "sample",
                TaxCodeArea: "sample",
                Latitude: {
                    Display: "sample",
                    Raw: 3.2
                },
                Longitude: {
                    Display: "sample",
                    Raw: 3.2
                },
                Census: "sample",
                LegalDescription: "sample",
                NumberOfBuildings: {
                    Display: "sample",
                    Raw: {}
                },
                Units: {
                    Display: "sample",
                    Raw: {}
                },
                Rooms: {
                    Display: "sample",
                    Raw: {}
                },
                Baths: {
                    Display: "sample",
                    Raw: 3.2
                },
                FirstFloorArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                BasementArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                GarageArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                RoofType: "sample",
                ConstructionType: "sample",
                ParkingType: "sample",
                ParkingSpaces: {
                    Display: "sample",
                    Raw: {}
                },
                Pool: "sample",
                LotWidth: {
                    Display: "sample",
                    Raw: 1
                },
                LotLength: {
                    Display: "sample",
                    Raw: 1
                },
                LandUse: "sample",
                StateUse: "sample",
                CountyUse: "sample",
                FloodZone: "sample",
                Zoning: "sample",
                SubdivisionName: "sample",
                SubdivisionPlatBook: "sample",
                SubdivisionPlatPage: "sample",
                SubdivisionTractNumber: "sample",
                Section: "sample",
                QuarterSection: "sample",
                Municipality: "sample",
                Township: "sample",
                Range: "sample"
            },
            OwnershipHistory: [{
                SaleDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                OwnerName: "sample",
                SellerName: "sample",
                SalePrice: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                FirstLoanAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                SecondLoanAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                LenderName: "sample",
                DeedType: "sample"
            }],
            AssessmentHistory: [{
                AssessedImprovedValue: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AssessedImprovedValueRate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                AssessedLandValue: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AssessedLandValueRate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                AssessedTotalValue: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AssessedTotalValueRate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                AssessedPercentage: {
                    Display: "sample",
                    Raw: {}
                },
                PercentImproved: {
                    Display: "sample",
                    Raw: {}
                },
                AssessedYear: "sample",
                TaxYear: "sample",
                TaxAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                TaxCodeArea: "sample"
            }],
            ParcelNumber: "sample",
            FipsCode: "sample",
            Sequence: "sample"
        }]
    })
});
define("common.schemas.walkscore", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        WalkScoreStatus: 1,
        WalkScore: 0,
        WalkScoreDescription: "sample",
        SnappedLatitude: 3.2,
        SnappedLongitude: 3.2,
        WalkScoreLink: "sample",
        WalkScoreLogoUrl: "sample",
        WalkScoreHelpLink: "sample",
        TransitScoreStatus: 1,
        TransitScore: 0,
        TransitScoreSummary: "sample",
        TransitScoreDescription: "sample",
        TransitScoreLink: "sample",
        TransitScoreLogoUrl: "sample",
        TransitScoreHelpLink: "sample"
    })
});
define("escrow.schemas.contacts", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            MatchId: 1,
            CompanyId: 1,
            Address: "sample",
            CompanyName: "sample",
            CountryCode: "sample",
            DisplayText: "sample",
            FullName: "sample",
            MatchType: "Unknown",
            PhoneNumber: "sample",
            EmailAddress: "sample"
        }]
    })
});
define("escrow.schemas.uecs", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            DateEscrowed: "sample",
            LocationId: 1,
            ContactId: 1,
            ContactName: "sample",
            LeaseCompsCount: 1,
            TeamCount: 1
        }]
    })
});
define("escrow.schemas.userRoles", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            Id: 1
        }]
    })
});
define("forSale.schemas.details", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        ForSaleTypeId: 1,
        AggregatedPropertyType: 1,
        DetailSummary: {
            Price: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PricePerArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            HighPrecisionLandPricePerArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            LowPrecisionLandPricePerArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            PricePerUnit: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PricePerRoom: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            CapRate: {
                Display: "sample",
                Raw: {}
            },
            GrossRentMultiplier: {
                Display: "sample",
                Raw: {}
            },
            SaleType: "sample",
            ForSaleId: 1,
            Status: "sample",
            TimeOnMarket: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            Conditions: ["sample"],
            Tenure: "sample",
            PortfolioName: "sample",
            NumberOfProperties: {
                Display: "sample",
                Raw: {}
            },
            NumberOfCondos: {
                Display: "sample",
                Raw: {}
            },
            NumberOfPropertiesAndCondos: {
                Display: "sample",
                Raw: {}
            },
            Size: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }
        },
        IncomeAndExpenses: {
            Items: [{
                IncomeAndExpenseId: 1,
                IncomeAndExpensesType: 1,
                Header: "sample",
                Year: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                GrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsGrossIncomeApproximate: !0,
                GrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OtherIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOtherIncomeApproximate: !0,
                OtherIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Vacancy: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsVacancyApproximate: !0,
                VacancyRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                VacancyPercentage: {
                    Display: "sample",
                    Raw: {}
                },
                EffectiveGrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsEffectiveGrossIncomeApproximate: !0,
                EffectiveGrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OperatingExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOperatingExpensesApproximate: !0,
                OperatingExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Taxes: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTaxesApproximate: !0,
                TaxesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                TotalExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTotalExpensesApproximate: !0,
                TotalExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                NetOperatingIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsNetOperatingIncomeApproximate: !0,
                NetOperatingIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CapitalExpenditures: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCapitalExpendituresApproximate: !0,
                CapitalExpendituresRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                DebtService: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsDebtServiceApproximate: !0,
                DebtServiceRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CashFlow: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCashFlowApproximate: !0,
                CashFlowRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                PropertyTypeId: 1
            }]
        },
        Properties: [{
            PropertyId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyType: {
                Display: "sample",
                Raw: 1
            },
            Size: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Rating: 1,
            YearBuiltRenovated: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            }
        }],
        Condos: [{
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyId: 1,
            PropertyAddress: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Rating: 1,
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }
        }],
        Contacts: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }],
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: [{
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    PhoneNumbers: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }],
                    EmailAddress: "sample",
                    SortOrder: 1,
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    ContactMethods: [{
                        Method: "InstantMessaging",
                        ProtocolId: "sample"
                    }]
                }],
                ContactsList: {
                    Items: [{
                        ContactId: 1,
                        CompanyId: 1,
                        FullName: "sample",
                        Title: "sample",
                        Phone: "sample",
                        PhoneRaw: "sample",
                        Extension: "sample",
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        DisplayText: "sample",
                        CompanyName: "sample",
                        EmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        }
                    }]
                },
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                SICId: {},
                NAICId: {},
                IndustryTypeId: {}
            }]
        },
        Notes: "sample",
        IndividualCondo: {
            CondoId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyId: 1,
            PropertyAddress: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "MOCK: 12, Sample Building, A, Sample Street",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Rating: 1,
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Breakdown: [{
                Area: "sample",
                BreakdownType: "sample",
                BreakdownTypeId: "string",
                Floor: "sample"
            }],
            CondoUnits: {
                DisplayValue: "sample",
                Items: ["sample"]
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RecordedOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Preferred",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            },
                            TimeInRole: "sample"
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    }
                }]
            },
            TrueOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Preferred",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            },
                            TimeInRole: "sample"
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    }
                }]
            }
        },
        Header: {
            DetailLine1: "sample",
            DetailLine2: "sample",
            DetailLine3: "sample",
            DetailLine4: "sample",
            DetailLine5: "sample",
            CountryCode: "sample",
            IsBREEAMCertified: !0,
            IsEnergyStarCertified: !0,
            IsLeedCertified: !0,
            StarRating: 1,
            Website: "http://www.costar.com"
        },
        UpdateInfo: {
            ResearcherId: 1,
            ResearcherEmail: "sample",
            ResearcherManagerId: 1,
            ResearcherManagerEmail: "sample",
            MostRecentUpdatedDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            }
        }
    })
});
define("leaseComps.schemas.contacts", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Landlord: [{
            CompanyId: 1,
            Name: "sample",
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: [{
                NumberType: "Preferred",
                Number: "sample",
                Desc: "sample"
            }],
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: [{
                Company: {
                    CompanyId: 0,
                    Name: "KLNB Retail",
                    DisplayAddress: {
                        Lines: [],
                        Location: {
                            Latitude: 0,
                            Longitude: 0
                        }
                    },
                    PhoneNumbers: [{
                        NumberType: 3,
                        Number: "(703) 288-2999",
                        Desc: "(f)"
                    }],
                    Website: {
                        Uri: "",
                        HostName: "www.klnb.com"
                    },
                    Contacts: null,
                    SortOrder: 0,
                    LogoImage: {
                        Width: 236,
                        Height: 85,
                        AttachmentMasterId: 945907,
                        Uri: "",
                        ContentType: "image/jpeg",
                        AttachmentType: 15,
                        AttachmentTypeDescription: "Logo",
                        Description: "Logo",
                        FileExtension: "JPG",
                        EncryptedUri: !0
                    },
                    SICId: null,
                    NAICId: null,
                    IndustryTypeId: null
                },
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                PhoneNumbers: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }],
                EmailAddress: "sample",
                SortOrder: 1,
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                ContactMethods: [{
                    Method: "InstantMessaging",
                    ProtocolId: "sample"
                }]
            }],
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            },
            SICId: {},
            NAICId: {},
            IndustryTypeId: {}
        }],
        LeasingRep: [{
            CompanyId: 1,
            Name: "sample",
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: [{
                NumberType: "Preferred",
                Number: "sample",
                Desc: "sample"
            }],
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: [{
                Company: {
                    CompanyId: 0,
                    Name: "KLNB Retail",
                    DisplayAddress: {
                        Lines: [],
                        Location: {
                            Latitude: 0,
                            Longitude: 0
                        }
                    },
                    PhoneNumbers: [{
                        NumberType: 3,
                        Number: "(703) 288-2999",
                        Desc: "(f)"
                    }],
                    Website: {
                        Uri: "",
                        HostName: "www.klnb.com"
                    },
                    Contacts: null,
                    SortOrder: 0,
                    LogoImage: {
                        Width: 236,
                        Height: 85,
                        AttachmentMasterId: 945907,
                        Uri: "",
                        ContentType: "image/jpeg",
                        AttachmentType: 15,
                        AttachmentTypeDescription: "Logo",
                        Description: "Logo",
                        FileExtension: "JPG",
                        EncryptedUri: !0
                    },
                    SICId: null,
                    NAICId: null,
                    IndustryTypeId: null
                },
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                PhoneNumbers: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }],
                EmailAddress: "sample",
                SortOrder: 1,
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                ContactMethods: [{
                    Method: "InstantMessaging",
                    ProtocolId: "sample"
                }]
            }],
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            },
            SICId: {},
            NAICId: {},
            IndustryTypeId: {}
        }],
        Tenant: [{
            CompanyId: 1,
            Name: "sample",
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: [{
                NumberType: "Preferred",
                Number: "sample",
                Desc: "sample"
            }],
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: [{
                Company: {
                    CompanyId: 0,
                    Name: "KLNB Retail",
                    DisplayAddress: {
                        Lines: [],
                        Location: {
                            Latitude: 0,
                            Longitude: 0
                        }
                    },
                    PhoneNumbers: [{
                        NumberType: 3,
                        Number: "(703) 288-2999",
                        Desc: "(f)"
                    }],
                    Website: {
                        Uri: "",
                        HostName: "www.klnb.com"
                    },
                    Contacts: null,
                    SortOrder: 0,
                    LogoImage: {
                        Width: 236,
                        Height: 85,
                        AttachmentMasterId: 945907,
                        Uri: "",
                        ContentType: "image/jpeg",
                        AttachmentType: 15,
                        AttachmentTypeDescription: "Logo",
                        Description: "Logo",
                        FileExtension: "JPG",
                        EncryptedUri: !0
                    },
                    SICId: null,
                    NAICId: null,
                    IndustryTypeId: null
                },
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                PhoneNumbers: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }],
                EmailAddress: "sample",
                SortOrder: 1,
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                ContactMethods: [{
                    Method: "InstantMessaging",
                    ProtocolId: "sample"
                }]
            }],
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            },
            SICId: {},
            NAICId: {},
            IndustryTypeId: {}
        }],
        TenantRep: [{
            CompanyId: 1,
            Name: "sample",
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: [{
                NumberType: "Preferred",
                Number: "sample",
                Desc: "sample"
            }],
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: [{
                Company: {
                    CompanyId: 0,
                    Name: "KLNB Retail",
                    DisplayAddress: {
                        Lines: [],
                        Location: {
                            Latitude: 0,
                            Longitude: 0
                        }
                    },
                    PhoneNumbers: [{
                        NumberType: 3,
                        Number: "(703) 288-2999",
                        Desc: "(f)"
                    }],
                    Website: {
                        Uri: "",
                        HostName: "www.klnb.com"
                    },
                    Contacts: null,
                    SortOrder: 0,
                    LogoImage: {
                        Width: 236,
                        Height: 85,
                        AttachmentMasterId: 945907,
                        Uri: "",
                        ContentType: "image/jpeg",
                        AttachmentType: 15,
                        AttachmentTypeDescription: "Logo",
                        Description: "Logo",
                        FileExtension: "JPG",
                        EncryptedUri: !0
                    },
                    SICId: null,
                    NAICId: null,
                    IndustryTypeId: null
                },
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                PhoneNumbers: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }],
                EmailAddress: "sample",
                SortOrder: 1,
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                ContactMethods: [{
                    Method: "InstantMessaging",
                    ProtocolId: "sample"
                }]
            }],
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            },
            SICId: {},
            NAICId: {},
            IndustryTypeId: {}
        }]
    })
});
define("leaseComps.schemas.detailPageContext", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CountryCode: "sample",
        LeaseDealId: 1,
        SignDate: "sample",
        PropertyId: 1,
        PropertyTypeId: 1,
        SpaceUseId: 1,
        ResearchMarketId: 1,
        TenantLocationId: 1,
        AddressOneLine: "sample",
        LeaseDealEntitySourceTypeId: 1,
        HasCoStarOriginLeaseDeal: !1,
        CoStarOriginLeaseDealId: null
    })
});
define("leaseComps.schemas.header", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        DetailLine1: "sample",
        DetailLine2: "sample",
        DetailLine3: "sample",
        DetailLine4: "sample",
        CountryCode: "sample",
        IsBREEAMCertified: !0,
        IsEnergyStarCertified: !0,
        IsLeedCertified: !0,
        StarRating: 1
    })
});
define("leaseComps.schemas.leaseAnalysisInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        IsComputed: !1,
        LastUpdateDate: "sample",
        LeaseDcfId: 1
    })
});
define("leaseComps.schemas.leaseCompsList", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CriteriaErrors: {
            Items: [{
                Result: "sample"
            }]
        },
        Items: [{
            LeaseCompId: 1
        }]
    })
});
define("leaseComps.schemas.leaseCompsSimplified", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        FirstRecord: 1,
        LastRecord: 1,
        TotalRecords: 1,
        CriteriaErrors: {
            Items: [{
                Result: "sample"
            }]
        },
        Items: [{
            RecordIndex: 1,
            TenantName: "sample",
            FormattedAddress: "sample",
            FormattedAreaLeased: "sample",
            FormattedLeaseTermInfo: "sample",
            FormattedRent: "sample",
            PrimaryPhotoURL: "sample",
            PropertyTypeId: 1,
            LeaseCompId: 1
        }]
    })
});
define("leaseComps.schemas.leaseDeal", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        LeaseDealId: 1,
        Location: {
            DeliveryAddress: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            SecondaryAddress: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Location: {
                Latitude: 3.2,
                Longitude: 3.2
            },
            CBSA: "sample",
            DMA: "sample",
            MapPage: "sample",
            Market: "sample",
            MarketId: 1,
            Submarket: "sample",
            SubmarketId: 1,
            SubmarketCluster: "sample",
            CountryCode: "sample",
            RetailLocation: "sample"
        },
        PropertyId: 1,
        Suite: "sample",
        IsShared: !0,
        IsVerified: !0,
        IsConfidential: !0,
        LeaseOriginId: 1,
        LeaseDealSourceTypeId: "string",
        DateAvailable: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        ExpirationDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        IsMonthToMonth: "sample",
        MoveInDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        SignDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        StartDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        Term: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        TimeOnMarket: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        TimeVacant: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        CreatedDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        LastUpdated: "sample",
        LastUpdatedByName: "sample",
        AskingRent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            }
        },
        BestAvailableRent: {
            DisplayValue: "sample",
            Rate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Services: "sample"
        },
        BestAvailableRentType: "sample",
        RentPlus: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        GrossRent: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        BusinessRates: {
            Display: "sample",
            Raw: {},
            Value: "sample",
            Code: "sample",
            Symbol: "sample"
        },
        EffectiveRent: {
            DisplayValue: "sample",
            Rate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Services: "sample"
        },
        FirstYearCashFlow: {
            Display: "sample",
            Raw: {},
            Value: "sample",
            Code: "sample",
            Symbol: "sample"
        },
        RentDiscount: {
            Display: "sample",
            Raw: {}
        },
        StartingRent: {
            DisplayValue: "sample",
            Rate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Services: "sample"
        },
        ServiceRate: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        TotalCashFlow: {
            Display: "sample",
            Raw: {},
            Value: "sample",
            Code: "sample",
            Symbol: "sample"
        },
        ZoneARent: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        LandAreaSmallUnits: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        LandAreaLargeUnits: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        LeasedArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        UseableArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        MainSalesArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        OtherSalesArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        AncillarySalesArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        CeilingHeight: "sample",
        OfficeInUnit: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        UnitDriveIns: "sample",
        HasUnitDriveIns: !0,
        NumberofUnitDriveIns: 1,
        UnitDocks: "sample",
        HasUnitDocks: !0,
        ExternalUnitDocks: 1,
        InternalUnitDocks: 1,
        Condition: "sample",
        BuildOutConditionId: 1,
        LeedInteriors: "sample",
        LeedTypeId: 1,
        DealType: "sample",
        LeaseDealTypeId: "string",
        LeaseStatus: "sample",
        LeaseDealStatusId: {},
        LeaseType: "sample",
        LeaseTypeId: 1,
        ServiceType: {
            DisplayValue: "sample",
            DisplayShortValue: "sample"
        },
        SpaceType: "sample",
        SpaceUse: "sample",
        UseClass: "sample",
        UseClassId: "string",
        OwnerContactName: "sample",
        LandlordRepresentative: "sample",
        TenantName: "sample",
        ResearcherCompanyContact: {
            CompanyId: 1,
            Name: "sample",
            Address: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            SortableAddress: {
                ViewModel: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: {
                Items: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }]
            },
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: {
                Items: [{
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                }]
            },
            IndustryTypeId: {},
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            }
        },
        OwnerCompanyContact: {
            CompanyId: 1,
            Name: "sample",
            Address: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            SortableAddress: {
                ViewModel: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            DisplayAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            },
            PhoneNumbers: {
                Items: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }]
            },
            Website: {
                Uri: "http://www.costar.com",
                HostName: "sample"
            },
            Contacts: {
                Items: [{
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                }]
            },
            IndustryTypeId: {},
            SortOrder: 1,
            LogoImage: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            }
        },
        BuildOut: "sample",
        BuildOutId: 1,
        BuildOutStatus: "sample",
        BuildOutStatusId: 1,
        Layout: "sample",
        SpaceLayoutId: 1,
        EpcRating: "sample",
        AclId: 1,
        OwnerContactId: 1,
        CanEdit: !0,
        CanDelete: !0,
        IndustryTypeId: {},
        ExternalNote: "sample",
        InternalNote: "sample",
        Features: {
            Summary: "sample",
            Items: [{
                Name: "sample"
            }]
        },
        LandlordConcessions: {
            Summary: "sample",
            Items: [{}]
        },
        Floors: {
            Summary: "sample",
            SpacePositionSummary: "sample",
            Items: [{
                Floor: "sample",
                FloorNameId: {},
                FullFloor: !0,
                FloorSortOrder: 1,
                FloorCoverage: "sample",
                SpacePosition: "sample"
            }]
        },
        FreeRents: {
            MonthsFree: {
                Display: "sample",
                Raw: {}
            },
            Summary: "sample",
            Items: [{
                LeaseMonth: {
                    Display: "sample",
                    Raw: {}
                },
                CalendarYear: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 1
                },
                CalendarMonth: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 1
                },
                FreeRentPercent: {
                    Display: "sample",
                    Raw: {}
                },
                IntervalMonthCount: {
                    Display: "sample",
                    Raw: {}
                }
            }]
        },
        Reviews: {
            Summary: "sample",
            Items: [{
                ReviewDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                }
            }]
        },
        LeaseBreaks: {
            Summary: "sample",
            Items: [{
                BreakDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                BreakType: "sample"
            }]
        },
        LeaseTermOptions: {
            Items: [{
                OptionType: "sample",
                OptionDetailDesc: "sample"
            }]
        },
        PropertyOperatingExpenses: {
            OperatingExpense: "sample",
            Taxes: "sample",
            Summary: "sample",
            Items: [{
                ExpenseYear: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 1
                },
                ExpenseMonth: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 1
                },
                MonthlyExpense: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                GrossBuildingArea: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                AnnualizedRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            }]
        },
        LeaseDealOperatingExpenses: {
            TotalOperatingExpenses: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HasVariableRateOperatingExpenses: !0,
            Items: [{}]
        },
        RentEscalations: {
            EscalationTypes: "sample",
            Summary: "sample",
            Items: [{
                EscalationType: "sample",
                EscalationAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                EscalationPercent: {
                    Display: "sample",
                    Raw: {}
                },
                FromLeaseMonth: {
                    Display: "sample",
                    Raw: {}
                },
                ToLeaseMonth: {
                    Display: "sample",
                    Raw: {}
                },
                EscalationAmountType: "sample",
                DisplayValue: "sample",
                IsRepeatToEnd: 1,
                IntervalMonthCount: 1
            }]
        },
        TenantImprovements: {
            Allowance: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AllowanceRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Items: [{
                CostAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CostRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            }]
        },
        SourceGroupTypes: {
            Items: [{
                SortOrder: 1,
                SourceGroup: "sample",
                SourceType: "sample"
            }]
        }
    })
});
define("leaseComps.schemas.leaseDealInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        IsShared: !0,
        OwnerContactName: "sample",
        LeaseOriginId: 1,
        DateOnMarket: "sample",
        DateOffMarket: "sample",
        Rent: "sample",
        RentType: "sample",
        Floors: "sample",
        FloorSortOrder: 1,
        Suite: "sample",
        LeaseType: "sample",
        MonthToMonth: "sample",
        Term: "sample",
        LeaseDealId: 1,
        MoveInDate: "sample",
        OccupancyType: "sample",
        PropertyId: 1,
        SignDate: "sample",
        ExpirationDate: "sample",
        SortableSignDate: "sample",
        StartDate: "sample",
        SpaceTypeId: "string",
        SpaceUse: "sample",
        UseClass: "sample",
        SpaceType: "sample",
        LeaseStatus: "sample",
        TenantName: "sample",
        LandlordRepresentative: "sample",
        TransactionArea: "sample",
        TransactionAreaText: "sample",
        LandAreaLeased: "sample",
        LandAreaLeasedText: "sample",
        UsableArea: "sample",
        AskingRent: "sample",
        StartingRent: "sample",
        EffectiveRent: "sample",
        CalculatedEffectiveRent: "sample",
        ZoneARent: "sample",
        TaxRates: "sample",
        ServiceChargeAmount: "sample",
        ServiceType: "sample",
        RentDiscount: "sample",
        Year1CashFlow: "sample",
        TotalCashFlow: "sample",
        TimeOnMarket: "sample",
        EscalationAmountTypes: "sample",
        Escalations: "sample",
        EscalationSchedule: [{
            EscalationType: "sample",
            EscalationAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            EscalationPercent: {
                Display: "sample",
                Raw: {}
            },
            FromLeaseMonth: {
                Display: "sample",
                Raw: {}
            },
            ToLeaseMonth: {
                Display: "sample",
                Raw: {}
            },
            EscalationAmountType: "sample",
            DisplayValue: "sample"
        }],
        FreeRent: "sample",
        FreeRentText: "sample",
        FreeRentSchedule: [{
            LeaseMonth: {
                Display: "sample",
                Raw: {}
            },
            CalendarYear: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            CalendarMonth: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            FreeRentPercent: {
                Display: "sample",
                Raw: {}
            },
            IntervalMonthCount: {
                Display: "sample",
                Raw: {}
            }
        }],
        LeaseDealType: "sample",
        TenantImprovementAllowance: "sample",
        TenantImprovementAllowanceRate: "sample",
        TenantImprovementSchedule: [{
            CostAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            CostRate: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            }
        }],
        OperatingExpense: "sample",
        OperatingExpenseSchedule: [{
            ExpenseYear: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            ExpenseMonth: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            MonthlyExpense: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            GrossBuildingArea: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AnnualizedRate: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            }
        }],
        Concession: "sample",
        ConcessionSchedule: [{
            ConcessionType: "sample",
            TotalConcessionAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            }
        }],
        Reviews: "sample",
        Breaks: "sample",
        LeaseTermOptions: [{
            OptionType: "sample",
            OptionDetailDesc: "sample"
        }],
        InternalNote: "sample",
        ExternalNote: "sample",
        IsVerified: !0,
        IsConfidential: !0
    })
});
define("leaseComps.schemas.leaseOrigin", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        LeaseDealId: 0,
        LeaseOriginId: 0,
        OwnerContactName: "",
        IsShared: !1,
        CanEdit: !1,
        CanDelete: !1
    })
});
define("leaseComps.schemas.navigationContextInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CurrentRecord: 1,
        FirstRecord: 1,
        LastRecord: 1,
        TotalRecords: 1,
        CriteriaErrors: {
            Items: []
        },
        Items: []
    })
});
define("leaseComps.schemas.pendingAttachments", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Pending: !1
    })
});
define("leaseComps.schemas.resultList", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        SearchGuid: {},
        CurrentPage: 1,
        TotalPages: 1,
        FirstRecord: 1,
        LastRecord: 1,
        TotalRecords: 1,
        CriteriaErrors: {
            Items: [{
                Result: "sample"
            }]
        },
        Items: [{
            LeaseCompId: 1,
            AclId: 1,
            AncillarySalesArea: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            AreaLeased: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            AskingRent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            AskingRentYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            BreakDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            BreakType: "sample",
            BuildOut: "sample",
            BuildOutStatus: "sample",
            BusinessRate: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            BusinessRatesYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            IsConfidential: {
                DisplayValue: "sample",
                RawValue: !0
            },
            IsVerified: {
                DisplayValue: "sample",
                RawValue: !0
            },
            DealType: "sample",
            EffectiveRent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            EffectiveRentYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            EPCRating: {
                DisplayValue: "sample",
                RawValue: 1
            },
            EscalationAmountType: "sample",
            RentEscalations: {
                Summary: "sample"
            },
            ExpirationDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            Floor: "sample",
            FreeMonths: {
                DisplayValue: "sample",
                RawValue: 1
            },
            InfoDocs: "None",
            IsFullFloor: {
                DisplayValue: "sample",
                RawValue: !0
            },
            LandlordCompany: {
                CompanyId: 1,
                Name: "sample"
            },
            LandlordContact: {
                ContactId: 1,
                Name: "sample",
                PhoneNumber: "sample"
            },
            LeaseOrigin: "sample",
            LeaseOriginId: 1,
            LeaseSource: "sample",
            LeaseStatus: "sample",
            LeaseTerm: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            LeaseType: "sample",
            LeasingRepCompany: {
                CompanyId: 1,
                Name: "sample"
            },
            LeasingRepContact: {
                ContactId: 1,
                Name: "sample",
                PhoneNumber: "sample"
            },
            LeedInteriors: {
                DisplayValue: "sample",
                RawValue: 1
            },
            MainSalesArea: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            MonthsOnMarket: {
                DisplayValue: "sample",
                RawValue: 1
            },
            IsMonthToMonth: {
                DisplayValue: "sample",
                RawValue: !0
            },
            MoveInDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            NotesExternal: "sample",
            NotesInternal: "sample",
            OfficeArea: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            OperatingExpenses: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            OtherSalesArea: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            OwnerContactId: 1,
            OwnerContactFullName: "sample",
            RateYearly: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            Rent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            RentType: "sample",
            RentYearly: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            TotalRentYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            ReviewDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            ServiceCharge: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            ServiceChargeYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            Services: "sample",
            SignDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            SpaceCondition: "sample",
            SpaceFeatures: "sample",
            SpaceLayout: "sample",
            SpacePosition: "sample",
            SpaceUse: "sample",
            StartDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            StartingRent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            StartingRentYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            Suite: "sample",
            Tenant: {
                CompanyId: 1,
                Name: "sample"
            },
            TenantContact: {
                ContactId: 1,
                Name: "sample",
                PhoneNumber: "sample"
            },
            TenantImprovementAllowance: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            TenantImprovementAllowanceRate: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            TenantIndustry: "sample",
            TenantNAICS: "sample",
            TenantNumberOfEmployees: {
                DisplayValue: "sample",
                RawValue: 1
            },
            TenantRepCompany: {
                CompanyId: 1,
                Name: "sample"
            },
            TenantRepContact: {
                ContactId: 1,
                Name: "sample",
                PhoneNumber: "sample"
            },
            TenantSICId: "sample",
            CeilingHeight: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            Docks: {
                ViewModel: {
                    DisplayValue: "sample",
                    RawValue: 1
                },
                IsPresent: !0
            },
            DriveIns: {
                ViewModel: {
                    DisplayValue: "sample",
                    RawValue: 1
                },
                IsPresent: !0
            },
            UseableArea: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            UseClass: "sample",
            ZoneARent: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            RentPlus: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            GrossRent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            IsShared: !0,
            Address: {
                Country: "sample",
                County: "sample",
                DeliveryAddress: "sample",
                Locality: "sample",
                PostalCode: "sample",
                RegionName: "sample",
                Subdivision: "sample"
            },
            Market: "sample",
            PropertyId: 1,
            Submarket: "sample"
        }]
    })
});
define("leaseComps.schemas.spacesAvailable", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            Floor: {
                Display: "sample",
                Raw: 1
            },
            SpaceUseId: 1,
            SpaceUse: "sample",
            SpaceType: "sample",
            AvailableArea: {
                Display: "sample",
                Minimum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            FloorContiguous: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            BuildingContiguous: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RentArea: {
                Display: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            RentPA: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            Occupancy: "sample",
            ListingCompany: "sample"
        }]
    })
});
define("leaseComps.schemas.tenant", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        BuildingType: "sample",
        Name: "sample",
        PhoneNumber: "sample",
        TelephonePreferenceService: "sample",
        ContactName: "sample",
        ContactPhoneNumber: "sample",
        AreaPerEmployee: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        LocationType: "sample",
        YearEstablished: "sample",
        EmployeeCount: {
            Display: "sample",
            Raw: {}
        },
        SIC: {
            Summary: "sample",
            Code: "sample",
            CodeVersion: "sample",
            Text: "sample",
            Id: {}
        },
        NAICS: {
            Summary: "sample",
            Code: "sample",
            CodeVersion: "sample",
            Text: "sample",
            Id: {}
        },
        Company: {
            Industry: "sample",
            CompanyType: "sample",
            Stock: {
                Summary: "sample",
                Exchange: "sample",
                Symbol: "sample"
            },
            Territory: "sample",
            Structure: "sample",
            Headquartered: "sample",
            YearEstablished: "sample",
            LocationCount: {
                Display: "sample",
                Raw: {}
            },
            EmployeeCount: {
                Display: "sample",
                Raw: {}
            },
            TotalAreaOccupied: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AverageAreaOccupied: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }
        }
    })
});
define("leaseComps.schemas.tenantLeaseHistory", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            TransactionDate: {
                Display: "sample",
                Raw: "sample"
            },
            SignDate: {
                Display: "sample",
                Raw: "sample"
            },
            Activity: "sample",
            Submarket: "sample",
            ExpirationDate: {
                Display: "sample",
                Raw: "sample"
            },
            AreaChange: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            OccupiedArea: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Address: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            }
        }]
    })
});
define("leaseCompsImporter.schemas.allBatch", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CurrentPage: 1,
        FirstRecord: 1,
        Items: [{
            Id: "50905221-0C00-E511-9CBB-001018940137",
            Name: "sample",
            CultureCode: "sample",
            CountryCode: "sample",
            Status: "sample",
            CreatedDate: "6/30/2015",
            ImportedRecordCount: 1,
            SourceRecordCount: 1,
            FailedLeaseCompCount: 1,
            UnmatchedPropertyCount: 1,
            RentFrequency: 1,
            SourceTableId: 1,
            ClientCode: "sample"
        }],
        LastRecord: 6,
        TotalPages: 18,
        TotalRecords: 108
    })
});
define("leaseCompsImporter.schemas.batchStatistics", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        BatchId: "50905221-0C00-E511-9CBB-001018940111",
        CompsCreated: "200",
        NoOfRowsinFile: "382",
        UnableToImport: "100",
        Unmatched: "82"
    })
});
define("leaseCompsImporter.schemas.createBatch", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Id: "50905221-0C00-E511-9CBB-001018940137",
        Name: "sample",
        CultureCode: "sample",
        CountryCode: "sample",
        RentFrequency: 1,
        SourceTableId: 1
    })
});
define("leaseCompsImporter.schemas.deleteBatch", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.getBatch", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Id: "50905221-0C00-E511-9CBB-001018940137",
        Name: "sample",
        CultureCode: "sample",
        CountryCode: "sample",
        Status: "sample",
        CreatedDate: "6/30/2015",
        ImportedRecordCount: 1,
        SourceRecordCount: 1,
        FailedLeaseCompCount: 1,
        UnmatchedPropertyCount: 1,
        RentFrequency: 1,
        SourceTableId: 1,
        ClientCode: "sample"
    })
});
define("leaseCompsImporter.schemas.getBatchStatus", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Status: "sample"
    })
});
define("leaseCompsImporter.schemas.getCostarColumns", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            Label: "Property Address",
            Fields: [{
                Id: 105,
                Label: "Full Address",
                IsRequired: !1
            }]
        }]
    })
});
define("leaseCompsImporter.schemas.getMyColumns", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            Id: "00001",
            BatchId: "50905221-0C00-E511-9CBB-001018940111",
            SourceColumnId: "11",
            SourceColumnName: "RowID",
            DestinationColumnId: "50905221-0C00-E511-9CBB-001018940001"
        }]
    })
});
define("leaseCompsImporter.schemas.getSourceRecordCount", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Count: 1
    })
});
define("leaseCompsImporter.schemas.header", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        DetailLine: "sample"
    })
});
define("leaseCompsImporter.schemas.leaseCompsImporter", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Id: 1,
        CultureCode: "sample",
        Name: "sample"
    })
});
define("leaseCompsImporter.schemas.leaseCompsImporterContext", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Id: "50905221-0C00-E511-9CBB-001018940111",
        Name: "sample",
        CountryCode: "sample",
        CultureCode: "sample"
    })
});
define("leaseCompsImporter.schemas.mapFields", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.matchAddresses", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CurrentPage: 1,
        FirstRecord: 1,
        Items: [{
            Id: "sample",
            BatchId: "sample",
            Address: "sample",
            RelatedRecordCount: "sample",
            CoStarPropertyId: "sample"
        }],
        LastRecord: 6,
        TotalPages: 18,
        TotalRecords: 108
    })
});
define("leaseCompsImporter.schemas.requiredFieldErrors", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        CurrentPage: 1,
        FirstRecord: 1,
        Items: [{
            Id: "50905221-0C00-E511-9CBB-001018940137",
            BatchId: "50905221-0C00-E511-9CBB-001018940137",
            Address: "8910 University Center Ln.",
            Suite: "250",
            Tenant: "Caliber Home Loans, Inc.",
            Message: "test",
            RentableSF: "100",
            ConvertedRentableSF: "100",
            RentableSFIsInvalid: !0,
            SignDate: "",
            ConvertedSignDate: "",
            SignDateIsInvalid: !0,
            SpaceUse: "Office",
            ConvertedSpaceUse: "Office",
            SpaceUseIsInvalid: !1,
            SourceCompId: "sample"
        }],
        LastRecord: 6,
        TotalPages: 18,
        TotalRecords: 108
    })
});
define("leaseCompsImporter.schemas.updateBatch", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.updateMatchAddresses", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.updateRentableSF", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.updateRequiredFieldErrors", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.updateSignDate", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.updateSpaceUse", ["utility.objects"], function() {
    "use strict";
    return 1
});
define("leaseCompsImporter.schemas.uploadFile", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            SourceTableId: "00000000-0000-0000-0000-000000000000",
            SheetName: "sample",
            BatchId: "00000000-0000-0000-0000-000000000000"
        }]
    })
});
define("leaseDealSuppression.schemas.getSuppressions", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        SearchGuid: {},
        CurrentPage: 1,
        TotalPages: 1,
        FirstRecord: 1,
        LastRecord: 1,
        TotalRecords: 1,
        CriteriaErrors: {
            Items: [{
                Result: "sample"
            }]
        },
        Items: [{
            LeaseCompId: 111,
            AreaLeased: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            AskingRent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            AskingRentYearly: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            Floor: "sample",
            LeaseStatus: "sample",
            LeaseTerm: {
                DisplayValue: "sample",
                RawValue: 3.2,
                Code: "sample"
            },
            LeaseType: "sample",
            LeasingRepCompany: {
                CompanyId: 1,
                Name: "sample"
            },
            Rent: {
                DisplayValue: "sample",
                Amount: {
                    DisplayValue: "sample",
                    RawValue: 3.2,
                    Code: "sample"
                },
                AreaCode: "sample"
            },
            RentType: "sample",
            SpaceUse: "sample",
            SignDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            StartDate: {
                DisplayValue: "sample",
                RawValue: "sample"
            },
            Address: {
                Country: "sample",
                County: "sample",
                DeliveryAddress: "sample",
                Locality: "sample",
                PostalCode: "sample",
                RegionName: "sample",
                Subdivision: "sample"
            },
            Services: "sample",
            Suite: "sample",
            Tenant: {
                CompanyId: 1,
                Name: "sample"
            },
            TenantContact: {
                ContactId: 1,
                Name: "sample",
                PhoneNumber: "sample"
            }
        }]
    })
});
define("myData.schemas.note", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        ProductId: 1,
        EntityTypeId: 1,
        EntityId: 1,
        Notes: "sample"
    })
});
define("property.schemas.assessmentHistorySummary", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            AssessedImprovedValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedImprovedValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedLandValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedLandValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedTotalValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedTotalValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedPercentage: {
                Display: "sample",
                Raw: {}
            },
            PercentImproved: {
                Display: "sample",
                Raw: {}
            },
            AssessedYear: "sample",
            TaxYear: "sample",
            TaxAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            TaxCodeArea: "sample"
        }]
    })
});
define("property.schemas.buildingInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        AverageDailyPricePerRoom: "sample",
        AverageOccupancy: "sample",
        AverageRoomSize: "sample",
        BuildingArea: "sample",
        BuildingClass: "sample",
        BuildingDescription: "sample",
        BuildingFloorAreaRatio: "sample",
        BuildingParkName: "sample",
        CeilingHeight: "sample",
        ColumnSpacing: "sample",
        CoreFactor: "sample",
        DriveIns: "sample",
        ElevatorDescription: "sample",
        FrontageFirstLine: "sample",
        FrontageSecondLine: "sample",
        FurnitureFixtureEquipmentValue: "sample",
        HighPrecisionLandArea: "sample",
        HotelArea: "sample",
        HotelBrand: "sample",
        HotelCompany: "sample",
        IndustrialArea: "sample",
        LotType: "sample",
        LowPrecisionLandArea: "sample",
        LoadingDocks: "sample",
        NumberOfRooms: "sample",
        OfficeArea: "sample",
        ParkingRatio: "sample",
        ParkingSpaces: "sample",
        ParkingSpacesPerRoom: "sample",
        RetailArea: "sample",
        RevenuePerAvailableRoom: "sample",
        Sprinklers: "sample",
        Stories: "sample",
        Tenancy: "sample",
        TrafficCountDescription: "sample",
        TypicalFloorArea: "sample",
        YearBuilt: "sample",
        YearRenovated: "sample",
        Zoning: "sample"
    })
});
define("property.schemas.contactsDetails", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        PropertyId: 1,
        CoStarResearchContact: {
            PersonId: 1,
            Name: "sample",
            Title: "sample",
            Role: "sample",
            AvailableInProfessionalDirectory: !0,
            ExistsInEnterprise: !0,
            IsBestLeasingContact: !0,
            IsDedicatedRealEstateContact: !0,
            PhoneNumbers: {
                Items: [{
                    NumberType: "Preferred",
                    Number: "sample",
                    Desc: "sample"
                }]
            },
            SortablePhoneNumbers: {
                Items: [{
                    ViewModel: {
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                }]
            },
            EmailAddress: "sample",
            ManagerEmailAddress: "sample",
            Thumbnail: {
                Width: 1,
                Height: 1,
                AttachmentMasterId: 1,
                Uri: "sample",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0
            },
            SortOrder: 1,
            ContactMethods: {
                Items: [{
                    Method: "InstantMessaging",
                    ProtocolId: "sample"
                }]
            }
        },
        PrimaryLeasingCompany: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        LeasingCompany: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        SubletCompany: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        CoWorkingCompany: {
            Items: [{
                CompanyId: 1,
                Name: "Servcorp Executive Suites",
                RoleId: 0,
                Address: {
                    BuildingNumber: null,
                    BuildingName: null,
                    BuildingPark: null,
                    Building: null,
                    CityName: "Washington",
                    DeliveryAddress: "1155 F St NW",
                    Subaddress: null,
                    CrossStreetDescription: "12th St NW",
                    OneLine: "1155 F St NW, Washington, DC 20004",
                    AllLines: ["1155 F St NW", "Washington, DC 20004"],
                    Locality: "Washington, DC",
                    PostalCode: "20004",
                    LocalityAndPostalCode: "Washington, DC 20004",
                    LocalityAndFullPostalCode: "Washington, DC 20004-1312",
                    PostalCodeAndLocality: "20004, Washington, DC",
                    CountryCode: "US",
                    CountryName: "United States",
                    Subdivision: null,
                    SubdivisionCode: "DC",
                    SubdivisionDescription: "District of Columbia",
                    RegionName: null,
                    CountyName: "District of Columbia"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: null,
                        BuildingName: null,
                        BuildingPark: null,
                        Building: null,
                        CityName: "Washington",
                        DeliveryAddress: "1155 F St NW",
                        Subaddress: null,
                        CrossStreetDescription: "12th St NW",
                        OneLine: "1155 F St NW, Washington, DC 20004",
                        AllLines: ["1155 F St NW", "Washington, DC 20004"],
                        Locality: "Washington, DC",
                        PostalCode: "20004",
                        LocalityAndPostalCode: "Washington, DC 20004",
                        LocalityAndFullPostalCode: "Washington, DC 20004-1312",
                        PostalCodeAndLocality: "20004, Washington, DC",
                        CountryCode: "US",
                        CountryName: "United States",
                        Subdivision: null,
                        SubdivisionCode: "DC",
                        SubdivisionDescription: "District of Columbia",
                        RegionName: null,
                        CountyName: "District of Columbia"
                    },
                    SortingAscendingValue: null,
                    SortingDescendingValue: null
                },
                DisplayAddress: null,
                PhoneNumbers: {
                    Items: [{
                        NumberType: 1,
                        Number: "(202) 559-8700",
                        Desc: "(p)"
                    }]
                },
                Website: {
                    Uri: "http://www.servcorp.com",
                    HostName: "www.servcorp.com"
                },
                Contacts: {
                    Items: [{
                        PersonId: 43094251,
                        Name: "Mela Lane",
                        Title: null,
                        Role: null,
                        RoleId: 0,
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !1,
                        IsDedicatedRealEstateContact: !1,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: 1,
                                Number: "(202) 559-8700",
                                Desc: "(p)"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: 1,
                                    Number: "(202) 559-8700",
                                    Desc: "(p)"
                                },
                                SortingAscendingValue: "2025598700",
                                SortingDescendingValue: "2025598700"
                            }]
                        },
                        EmailAddress: "mela.lane@servcorp.com",
                        FaceTimeId: null,
                        ManagerEmailAddress: null,
                        Thumbnail: null,
                        SortOrder: 1,
                        ContactMethods: {
                            Items: []
                        }
                    }]
                },
                InCoStarRealEstate: !1,
                IndustryTypeId: null,
                SortOrder: 0,
                LogoImage: {
                    Width: 1024,
                    Height: 192,
                    AttachmentMasterId: 50238830,
                    Uri: "https://ahtstcdn1.costar.com/i2/89uTJk5Bds6MolTK1HK7d4IYXfUUpD9bwVAhyh9EObI/114/image.jpg",
                    ContentType: "image/jpeg",
                    AttachmentType: 15,
                    AttachmentTypeDescription: "Logo",
                    Description: "Logo",
                    FileExtension: "JPG",
                    EncryptedUri: !0
                },
                CoStarResearchContact: null,
                DateAssumedRole: null,
                Suite: "1050",
                BuyerOrSellerType: null,
                PreviousActivity: null,
                ExistsInEnterprise: !0
            }]
        },
        SalesCompany: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        RecordedOwner: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        TrueOwner: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        AssetManager: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        PropertyManager: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        PreviousRecordedOwner: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        PreviousTrueOwner: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        Developer: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        },
        Architect: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample"
            }]
        }
    })
});
define("property.schemas.demographics", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            LabelLeftPad: 0,
            LabelFont: "size1",
            BackgroundColor: "#FFFFFF",
            DataFont: "size1",
            PercentType: null,
            IsHeader: !1,
            Label: "",
            Items: [{
                DisplayValue: "sample",
                RawValue: 0
            }]
        }]
    })
});
define("property.schemas.demographicsShoppingCenter", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        range: {
            populationGrowth: "sample",
            householdGrowth: "sample"
        },
        items: [{
            radius: "sample",
            data: {
                population: "sample",
                households: "sample",
                averageAge: "sample",
                medianHHIncome: "sample",
                daytimeEmployees: "sample",
                populationGrowth: {
                    value: "sample",
                    indicator: "sample"
                },
                householdGrowth: {
                    value: "sample",
                    indicator: "sample"
                }
            }
        }]
    })
});
define("property.schemas.forSaleList", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        AggregatedPropertyType: 1,
        Items: [{
            ListingCompany: "sample",
            PricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            LowPrecisionLandPricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            HighPrecisionLandPricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Price: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PricePerRoom: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PricePerUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            Size: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfBeds: {
                Display: "sample",
                Raw: {}
            },
            ForSaleId: 1,
            ForSaleType: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Floor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Unit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoType: "sample",
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            CondoUnitId: 1,
            Address: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            PortfolioType: {
                Display: "sample",
                Raw: 1
            }
        }]
    })
});
define("property.schemas.landForLease", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            SpaceId: 1,
            PropertyId: 1,
            AvailableSquareFoot: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            AvailableAcres: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            LeaseTerm: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {}
                },
                Maximum: {
                    Display: "sample",
                    Raw: {}
                }
            },
            Rent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            IsOutparcel: "sample",
            LeaseNotes: "sample",
            LeaseTermUnit: "sample",
            LeaseTermUnitRawValue: 1,
            Contacts: [{
                ContactId: 1,
                FirstName: "sample",
                LastName: "sample",
                LocationName: "sample",
                PhoneNumber: {
                    NumberType: 1,
                    Number: "sample",
                    Desc: "sample"
                }
            }],
            PropertyPrimaryAddress: "sample",
            PropertySecondaryAddress: "sample"
        }]
    })
});
define("property.schemas.leaseComps", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        TotalLeaseComps: 1,
        AllLeaseCompIds: [],
        Items: [{
            LeaseDealId: 1,
            AreaLeased: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SignDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            ExpirationDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            SpaceUse: "sample",
            Rent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            SortableRent: {
                ViewModel: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    }
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            RentType: "sample",
            SortableFloor: {
                ViewModel: {
                    Display: "sample",
                    Raw: 1
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            AdditionalRent: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            GrossRent: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: 1,
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "[sample]"
            },
            ServiceType: "sample",
            LeaseType: "sample",
            TenantName: "sample",
            LeaseNotes: "sample",
            ListingCompany: ["sample"],
            SortableLeaseTerm: {
                ViewModel: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 1
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            InfoDocs: "sample",
            LCSource: "sample",
            AclId: 1,
            OwnerContactId: 1,
            LeaseOriginId: 1
        }]
    })
});
define("property.schemas.parcelList", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            ParcelNumber: "sample",
            FipsCode: "sample",
            Sequence: "sample"
        }]
    })
});
define("property.schemas.property", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        PropertyId: 1,
        PropertyDescription: "sample",
        Name: "sample",
        Type: "sample",
        Subtype: "sample",
        PropertyTypeId: 1,
        Rating: "string",
        BuildingPark: "sample",
        InstitutionName: "sample",
        isOpportunityZone: !1,
        LocationType: "sample",
        Location: {
            DeliveryAddress: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            SecondaryAddress: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Location: {
                Latitude: 3.2,
                Longitude: 3.2
            },
            CBSA: "sample",
            CBSADisplayName: "sample",
            CoreBasedStatisticalAreaId: 1,
            DMA: "sample",
            MapPage: "sample",
            Market: "sample",
            MarketId: 1,
            Submarket: "sample",
            SubmarketId: 1,
            SubmarketCluster: "sample",
            SubmarketClusterId: 1,
            CountryCode: "sample",
            RetailLocation: "sample"
        },
        Building: {
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            CoreFactor: {
                Display: "sample",
                Raw: {}
            },
            BuildingHeight: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            TypicalFloor: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SlabDistance: "sample",
            CeilingHeight: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            FloorThickness: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            FAR: "sample",
            BuildingClass: "sample",
            BuildingDescription: "sample",
            Rooms: {
                Display: "sample",
                Raw: {}
            },
            Units: {
                Display: "sample",
                Raw: {}
            },
            NumberOfBeds: {
                Display: "sample",
                Raw: {}
            },
            BathBedRatio: "sample",
            AverageUnitSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            ColumnSpacing: "sample",
            Cranes: "sample",
            Docks: "sample",
            CrossDocks: "sample",
            DriveIns: "sample",
            RailSpots: "sample",
            RailLine: "sample",
            Levelators: "sample",
            Power: "sample",
            RoomInformation: {
                Items: [{
                    RoomType: "sample",
                    NumberOfRooms: {
                        Display: "sample",
                        Raw: {}
                    },
                    AverageRoomSize: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    }
                }]
            },
            AverageRoomSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HotelBrand: "sample",
            HotelChain: "sample",
            Elevators: "sample",
            ElevatorBanks: "sample",
            PassengerElevators: {
                Display: "sample",
                Raw: {}
            },
            FreightElevators: {
                Display: "sample",
                Raw: {}
            },
            Stories: {
                Display: "sample",
                Raw: {}
            },
            Sprinklers: "sample",
            FloorLoad: "sample",
            ParkingDescription: "sample",
            ParkingDescriptionAlternate: "sample",
            ParkingRatio: "sample",
            BuildingVacancy: "sample",
            OwnerOccupied: "sample",
            Tenancy: "sample",
            Construction: "sample",
            ConstructionStatus: "sample",
            YearBuilt: "sample",
            YearRenovated: "sample",
            YearBuiltAndOrRenovated: "sample",
            RenovationScope: ["sample"],
            Notes: "sample",
            NotesUrl: "sample",
            TruckWells: "sample",
            TruckPerWell: {
                Display: "sample",
                Raw: {}
            },
            TruckCourt: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Utilities: "sample",
            AreaTypes: {
                Items: [{
                    Name: "sample",
                    Area: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    },
                    Percentage: {
                        Display: "sample",
                        Raw: {}
                    }
                }]
            },
            BREEAMRating: "sample",
            IsLeedCertified: !0,
            IsEnergyStarCertified: !0,
            AffordableUnits: {
                Display: "sample",
                Raw: {}
            },
            Buildings: {
                Display: "sample",
                Raw: {}
            },
            MarketSegment: "sample",
            ApartmentRentType: "sample",
            AffordableRentSubtype: "sample",
            Metering: "sample",
            Roof: "sample",
            Siding: "sample",
            Walkup: "sample",
            UnitsPerLargeLandAreaUnits: {
                Display: "sample",
                Raw: {}
            },
            ApartmentOwnershipType: "sample",
            UnitAmenities: {
                Summary: "sample",
                Items: [{
                    Name: "sample"
                }]
            },
            UnitMix: {
                Items: [{
                    NumberOfBeds: {
                        Display: "sample",
                        Raw: {}
                    },
                    NumberOfUnits: {
                        Display: "sample",
                        Raw: {}
                    },
                    AverageUnitSize: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    },
                    AskingRentPerUnit: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AskingRentPerArea: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Concessions: {
                        Display: "sample",
                        Raw: {}
                    },
                    UpdatedDate: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    }
                }]
            },
            Center: "sample",
            CenterType: "sample",
            BuildingDepth: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            NumberOfStoresInCenter: {
                Display: "sample",
                Raw: {}
            },
            EstimatedRent: "sample"
        },
        Amenities: {
            Summary: "sample",
            Items: [{
                Name: "sample"
            }]
        },
        AssessmentContainer: {
            AssessedImprovedValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedImprovedValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedLandValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedLandValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedTotalValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedTotalValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedPercentage: {
                Display: "sample",
                Raw: {}
            },
            PercentImproved: {
                Display: "sample",
                Raw: {}
            },
            AssessedYear: "sample",
            TaxYear: "sample",
            TaxAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            TaxCodeArea: "sample"
        },
        Land: {
            Type: "sample",
            CornerLot: "sample",
            Dimensions: "sample",
            Frontage: {
                Items: [{
                    Display: "sample"
                }]
            },
            MinDivisibleArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Lots: {
                Display: "sample",
                Raw: {}
            },
            OnsiteImprovement: "sample",
            Parcel: "sample",
            ProposedUse: "sample",
            Topography: "sample",
            Zoning: "sample",
            LowPrecisionGrossArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionGrossArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            LowPrecisionNetArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionNetArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            DensityAllowed: "sample",
            MaxNumberOfResidentialUnits: {
                Display: "sample",
                Raw: {}
            },
            ResidentialUnitsPerLandArea: {
                Display: "sample",
                Raw: {}
            },
            OffsiteImprovement: "sample",
            CurrentUse: "sample",
            CurrentImprovements: "sample",
            Approvals: "sample"
        },
        ForLeaseSummary: {
            TotalAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            VacantArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            PercentLeased: {
                Display: "sample",
                Raw: {}
            },
            MaxContiguousArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SmallestAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AskingRentRange: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            NumberOfSpaces: {
                Display: "sample",
                Raw: {}
            },
            AdditionalRent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            ServiceCharge: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            SpaceUseSummary: {
                Items: [{
                    SpaceUseId: 1,
                    SpaceUseName: "sample",
                    SpaceUseDescription: "sample",
                    AvailableArea: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    }
                }]
            }
        },
        ForSaleSummary: {
            CapitalizationRate: {
                Display: "sample",
                Raw: {}
            },
            ForSaleDescription: "sample",
            ForSaleDetailedDescription: "sample",
            SaleContacts: ["sample"],
            PropertyCount: {
                Display: "sample",
                Raw: {}
            },
            CondoCount: {
                Display: "sample",
                Raw: {}
            },
            IncludesPortfolio: !0,
            IncludesProperty: !0,
            IncludesCondoUnit: !0,
            SaleStatus: "sample",
            SaleType: "sample"
        },
        RecentSaleCompSummary: {
            SoldDescription: "sample",
            SoldDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            CapitalizationRate: {
                Display: "sample",
                Raw: {}
            },
            SaleType: "sample",
            Financing: ["sample"],
            EntityCount: {
                Display: "sample",
                Raw: {}
            },
            LastSale: "sample"
        },
        Expenses: {
            Taxes: "sample",
            OperatingExpenses: "sample",
            TotalExpenses: "sample",
            AlternateExpenses: {
                Taxes: "sample",
                OperatingExpenses: "sample",
                TotalExpenses: "sample"
            }
        },
        Header: {
            DetailLine1: "sample",
            DetailLine2: "sample",
            DetailLine3: "sample",
            DetailLine4: "sample",
            DetailLine5: "sample",
            CountryCode: "sample",
            IsBREEAMCertified: !0,
            IsEnergyStarCertified: !0,
            IsLeedCertified: !0,
            StarRating: 1,
            Website: "sample"
        },
        DetailHeader: {
            DetailLine1: "sample",
            DetailLine2: "sample",
            DetailLine3: "sample",
            DetailLine4: "sample",
            DetailLine5: "sample",
            CountryCode: "sample",
            IsBREEAMCertified: !0,
            IsEnergyStarCertified: !0,
            IsLeedCertified: !0,
            StarRating: 1,
            Website: "sample"
        },
        Fees: {
            Items: [{
                FeeType: "string",
                FeeDescription: "sample",
                Amount: "sample"
            }]
        },
        MonthlyFees: {
            Items: [{
                FeeDescription: "sample",
                Amount: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        RawValue: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        RawValue: "sample"
                    }
                }
            }]
        },
        OnetimeFees: {
            Items: [{
                FeeDescription: "sample",
                Amount: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        RawValue: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        RawValue: "sample"
                    }
                }
            }]
        },
        PetTolerance: 1,
        PetPolicies: {
            Items: [{
                PetType: "sample",
                PetPolicyDescription: "sample",
                Deposit: "sample",
                MonthlyRent: "sample",
                Fee: "sample",
                MaximumWeight: "sample",
                MaximumCount: 1,
                IsSpayedNeuteredRequired: !0,
                IsDeclawedRequired: !0,
                IsPetInterviewRequired: !0,
                Restrictions: "sample",
                Comments: "sample"
            }]
        }
    })
});
define("property.schemas.propertyShoppingCenter", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        centerType: "sample",
        GLA: "sample",
        anchorGLA: "sample",
        retailSFAvail: "sample",
        availableSpaces: 1,
        percentLeased: "sample",
        anchorTenant: "sample",
        parking: "sample",
        features: "sample",
        frontage: "sample",
        landArea: "sample",
        numOfProperties: 1,
        yearBuiltRenovated: "sample",
        floors: "sample",
        website: "sample",
        webURL: "sample",
        propertyCountry: "sample",
        walkScore: "sample",
        transitScore: "sample",
        locationScore: 1,
        yearBuiltRenovatedShort: "sample",
        landAreaSF: "sample",
        landAreaAC: "sample"
    })
});
define("property.schemas.saleCompList", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        AggregatedPropertyType: 1,
        Items: [{
            SaleCompId: 1,
            SaleCompEntityId: 1,
            SaleDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            SaleCompType: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Size: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Price: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerRoom: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            LowPrecisionLandPricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HighPrecisionLandPricePerArea: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            CapitalizationRate: {
                Display: "sample",
                Raw: {}
            },
            BuyerName: "sample",
            SellerName: "sample",
            NonArmsLengthComp: !0
        }]
    })
});
define("property.schemas.saleComparables", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        SearchCriteria: {
            Radius: {
                Display: "sample",
                Raw: 1
            },
            PropertyType: "sample",
            PropertySubtype: "sample",
            CondoType: "sample",
            BuildingStatus: "sample",
            PropertySize: "sample",
            CoStarRating: "sample",
            SaleDate: "sample",
            ExcludeAll: ["sample"]
        },
        Items: [{
            SaleCompId: 1,
            SaleCompEntityId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyType: "sample",
            PropertyName: "sample",
            Rating: 1,
            Size: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            YearBuiltRenovated: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            PercentLeased: {
                Display: "sample",
                Raw: {}
            },
            SoldDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            SoldPrice: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            CondoPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerUnit: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerRoom: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            LowPrecisionLandPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HighPrecisionLandPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            CapitalizationRate: {
                Display: "sample",
                Raw: {}
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Distance: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SubmarketName: "sample",
            InstitutionName: "sample",
            NumberOfBeds: {
                Display: "sample",
                Raw: 441
            }
        }]
    })
});
define("property.schemas.simpleProperty", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        PropertyId: 130713,
        PropertyTypeId: 5,
        CountryCode: "US",
        DisplayAddress: {
            Lines: ["2 Bethesda Metro Ctr - Francis G. Newlands Building", "Bethesda/Chevy Chase Submarket, Bethesda, MD 20814"],
            Location: {
                Latitude: 38.9837984,
                Longitude: -77.0958035
            }
        },
        Rating: 4,
        Details: ["290,318 SF Class A Office Bldg Built in 1999", "3,121 - 54,776 SF Avail"],
        Certifications: 2,
        IsLeedCertified: !0,
        IsEnergyStarCertified: !1,
        AdType: 0,
        ResearchContact: {
            PersonId: 6066942,
            Name: "Jessica Bisacquino",
            Title: "Property Research Analyst",
            PhoneNumbers: [{
                NumberType: 1,
                Number: "(888) 640-4877",
                Desc: "(p)"
            }, {
                NumberType: 3,
                Number: "(888) 300-2592",
                Desc: "(f)"
            }],
            EmailAddress: "jbisacquino@costar.com",
            SortOrder: 1,
            Thumbnail: {
                Width: 570,
                Height: 720,
                AttachmentMasterId: 20352805,
                Uri: "sample",
                ContentType: "image/jpeg",
                AttachmentType: 14,
                AttachmentTypeDescription: "Primary Contact Photo",
                Description: "Primary Contact Photo",
                FileExtension: "JPG",
                EncryptedUri: !0
            },
            ContactMethods: [{
                Method: "InstantMessaging",
                ProtocolId: "sample"
            }]
        },
        ResearchContactsManager: {
            PersonId: 5202458,
            Name: "Kirstie Boatright",
            Title: "Research Manager",
            PhoneNumbers: [{
                NumberType: 1,
                Number: "(800) 218-8506",
                Desc: "(p)"
            }, {
                NumberType: 3,
                Number: "(866) 221-5775",
                Desc: "(f)"
            }],
            EmailAddress: "kboatright@costar.com",
            SortOrder: 1,
            Thumbnail: {
                Width: 754,
                Height: 900,
                AttachmentMasterId: 12213703,
                Uri: "sample",
                ContentType: "image/jpeg",
                AttachmentType: 14,
                AttachmentTypeDescription: "Primary Contact Photo",
                Description: "Primary Contact Photo",
                FileExtension: "JPG",
                EncryptedUri: !0
            },
            ContactMethods: [{
                Method: "InstantMessaging",
                ProtocolId: "sample"
            }]
        }
    })
});
define("property.schemas.space", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        SpaceDescription: "sample",
        UpdatedDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        AvailableArea: "sample",
        ContiguousFloorArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        MaxContiguousArea: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        ExecutiveSuite: "sample",
        Occupancy: "sample",
        LeaseStatus: "sample",
        AreaPending: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        Listed: "sample",
        Rent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            }
        },
        GrossRent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            }
        },
        EstimatedRent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: 1.79,
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: 1.96,
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            }
        },
        RentPerMonth: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            Maximum: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            }
        },
        Services: "sample",
        ServiceCharge: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        TaxExpenseStop: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        OperatingExpenseStop: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        TotalExpenseStop: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        AdditionalRent: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        BusinessRate: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        LeaseType: "sample",
        LeaseTerm: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                Display: "sample",
                Raw: {}
            },
            Maximum: {
                Display: "sample",
                Raw: {}
            }
        },
        RentEscalations: {
            EscalationTypes: "sample",
            Summary: "sample",
            Items: [{
                EscalationType: "sample",
                EscalationAmount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                EscalationPercent: {
                    Display: "sample",
                    Raw: {}
                },
                FromLeaseMonth: {
                    Display: "sample",
                    Raw: {}
                },
                ToLeaseMonth: {
                    Display: "sample",
                    Raw: {}
                },
                EscalationAmountType: "sample",
                DisplayValue: "sample",
                IsRepeatToEnd: 1,
                IntervalMonthCount: 1
            }]
        },
        LeasingRep: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: 1,
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: 1,
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample"
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: 1,
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: 1,
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample"
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: 1,
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: 1,
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample"
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: 1,
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        SaleRep: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: 1,
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: 1,
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample"
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: 1,
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: 1,
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample"
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: 1,
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: 1,
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample"
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: 1,
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        Amenities: {
            Summary: "sample",
            Items: [{
                Name: "sample"
            }]
        },
        BuildOut: {
            Allowance: "sample",
            Condition: "sample",
            Amount: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            }
        },
        SpaceNotes: "sample",
        ForSale: {
            SalePrice: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            SalePricePerArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            CapitalizationRate: {
                Display: "sample",
                Raw: {}
            },
            SaleConditions: "sample",
            SaleType: "sample",
            SaleStatus: "sample",
            DaysOnMarket: {
                Display: "sample",
                Raw: {}
            },
            AverageUnitSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SpaceUse: "sample",
            Floor: "sample",
            CondoType: "sample",
            Notes: "sample"
        },
        Docks: {
            Display: "sample",
            Raw: {}
        },
        DriveIns: {
            Display: "sample",
            Raw: {}
        },
        UseClass: "sample",
        Address: "sample",
        Suite: "sample",
        MainSalesArea: {
            Items: [{
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }]
        },
        OtherSalesArea: {
            Items: [{
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }]
        },
        AncillarySalesArea: {
            Items: [{
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }]
        },
        Width: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        RetailLocation: "sample",
        SpacePosition: "sample",
        VacatingTenants: {
            Items: [{
                Name: "sample",
                IndustryType: "sample",
                SIC: {
                    Summary: "sample",
                    Code: "sample",
                    CodeVersion: "sample",
                    Text: "sample",
                    Id: {}
                },
                NAICS: {
                    Summary: "sample",
                    Code: "sample",
                    CodeVersion: "sample",
                    Text: "sample",
                    Id: {}
                },
                LocationType: "sample",
                Structure: "sample",
                Territory: "sample",
                YearEstablished: "sample",
                EmployeeCount: {
                    Display: "sample",
                    Raw: {}
                },
                AreaPerEmployee: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                LeaseStartDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                MoveDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Rent: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    }
                },
                RentType: "sample",
                TimeAtLocation: "sample"
            }]
        },
        PriorTenants: {
            Items: [{
                Name: "sample",
                IndustryType: "sample",
                SIC: {
                    Summary: "sample",
                    Code: "sample",
                    CodeVersion: "sample",
                    Text: "sample",
                    Id: {}
                },
                NAICS: {
                    Summary: "sample",
                    Code: "sample",
                    CodeVersion: "sample",
                    Text: "sample",
                    Id: {}
                },
                LocationType: "sample",
                Structure: "sample",
                Territory: "sample",
                YearEstablished: "sample",
                EmployeeCount: {
                    Display: "sample",
                    Raw: {}
                },
                AreaPerEmployee: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                LeaseStartDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                MoveDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Rent: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    }
                },
                RentType: "sample",
                TimeAtLocation: "sample"
            }]
        },
        OfficeSpaceBreakdown: "sample",
        SpaceUseId: 1,
        PropertyId: 1,
        PropertyPrimaryAddress: "sample",
        PropertySecondaryAddress: "sample",
        ResearcherEmail: "sample",
        ResearcherManagerEmail: "sample",
        BuildOutAs: "sample",
        Layout: "sample",
        CeilingHeight: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Maximum: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }
        }
    })
});
define("property.schemas.spacesAtDate", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            SpaceId: 1,
            Floor: {
                Display: "sample",
                Raw: 1
            },
            SpaceUseId: 1,
            SpaceUse: "sample",
            SpaceType: "sample",
            AvailableArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    AlternateDisplay: "sample",
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            FloorContiguous: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            BuildingContiguous: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RentArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            RentPA: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            OccupancyDate: {
                Display: "sample",
                Raw: 1
            },
            ListingCompany: "sample",
            Suite: "sample",
            MarketingAddressId: 1,
            MarketingAddress: {
                Lines: ["sample"],
                Location: {
                    Latitude: 3.2,
                    Longitude: 3.2
                }
            }
        }]
    })
});
define("property.schemas.spacesForLease", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        TotalSpaces: 1,
        PropertyEstimatedRent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            }
        },
        AllSpaceForLeaseIds: [1],
        AllSpaceForLeaseInformation: [{
            SpaceForLeaseId: 1,
            SpaceUseId: 1
        }],
        Items: [{
            SpaceForLeaseId: 1,
            FloorPlanHeader: "sampple",
            GrossRent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            SortableAskingRent: {
                ViewModel: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        Rate: {
                            DisplayValue: "sample",
                            Amount: {
                                Display: "sample",
                                Raw: {},
                                Value: "sample",
                                Code: "sample",
                                Symbol: "sample"
                            },
                            AreaCode: "sample"
                        },
                        Services: "sample"
                    }
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            AskingRentYearly: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AvailableArea: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                },
                Maximum: {
                    Display: "sample",
                    Value: "sample",
                    Code: "sample",
                    Raw: 3.2
                }
            },
            OfficeArea: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SortableFloor: {
                ViewModel: {
                    Display: "sample",
                    Raw: 1
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            SpaceUse: "sample",
            Status: "sample",
            Suite: {
                ViewModel: {
                    DisplayValue: "sample",
                    RawValue: "sample"
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            MarketingAddress: {
                ViewModel: {
                    DisplayValue: "sample",
                    RawValue: "sample"
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            InfoDocs: "None",
            SpaceNote: "sample",
            SpaceType: "sample",
            FloorContiguous: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            BuildingContiguous: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            ForSalePrice: {
                ViewModel: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    Maximum: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    }
                },
                IsPresent: !0
            },
            Occupancy: {
                ViewModel: {
                    DisplayValue: "sample",
                    RawValue: "sample"
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            ListingCompany: ["sample"],
            AdditionalRent: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            EstimatedRent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            }
        }]
    })
});
define("property.schemas.spacesForLeaseThatMeetsCriteria", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        s: [{
            p: 1,
            s: 1
        }]
    })
});
define("property.schemas.stackingPlan", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        UserHasTenantAuthorization: !0,
        Items: [{
            SortableFloor: {
                ViewModel: {
                    Display: "sample",
                    Raw: 1
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            GrossFloorArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            IsBelowGround: !0,
            TenantDescription: "sample",
            Spaces: {
                SpaceIds: [1],
                AvailableArea: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 1
                    },
                    Maximum: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 1
                    }
                },
                AskingRent: {
                    Display: "sample",
                    AlternateDisplay: "sample",
                    Minimum: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: 1,
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Maximum: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: 1,
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    }
                }
            },
            Tenants: {
                Items: [{
                    TenantId: 1,
                    TenantName: "sample",
                    LeaseExpirationDate: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    SpaceOccupied: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 1
                    },
                    IsMoveOut: !0,
                    IsMoveIn: !0,
                    DataSource: "sample",
                    AclId: 1,
                    OwnerContactId: 1,
                    OwnerContactName: "sample",
                    LeaseOriginId: 1
                }]
            },
            IsDataAvailable: !0
        }]
    })
});
define("property.schemas.tenant", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        About: "sample",
        AreaOccupied: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        AreaPerEmployee: {
            AlternateDisplay: "sample",
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 3.2
        },
        DUNS: "sample",
        Employees: {
            Display: "sample",
            Raw: 1
        },
        Established: {
            Display: "sample",
            Raw: 1
        },
        Floors: "sample",
        Industry: "sample",
        LeaseBreaks: {
            Summary: "sample",
            Items: [{
                BreakDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                BreakType: "sample"
            }]
        },
        LeaseExpires: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        LocationType: "sample",
        MoveDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        LeaseBeganDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        NAICS: {
            Summary: "sample",
            Code: "sample",
            CodeVersion: "sample",
            Text: "sample",
            Id: {}
        },
        PreviousAddress: {
            BuildingNumber: "sample",
            BuildingName: "sample",
            BuildingPark: "sample",
            Building: "sample",
            CityName: "sample",
            DeliveryAddress: "sample",
            Subaddress: "sample",
            CrossStreetDescription: "sample",
            OneLine: "sample",
            AllLines: ["sample"],
            Locality: "sample",
            PostalCode: "sample",
            LocalityAndPostalCode: "sample",
            LocalityAndFullPostalCode: "sample",
            PostalCodeAndLocality: "sample",
            CountryCode: "sample",
            CountryName: "sample",
            Subdivision: "sample",
            SubdivisionCode: "sample",
            SubdivisionDescription: "sample",
            RegionName: "sample",
            CountyName: "sample"
        },
        PreviousArea: "sample",
        Rent: {
            Display: "sample",
            AlternateDisplay: "sample",
            Minimum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            },
            Maximum: {
                DisplayValue: "sample",
                Rate: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Services: "sample"
            }
        },
        RentType: "sample",
        Reviews: {
            Summary: "sample",
            Items: [{
                ReviewDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                }
            }]
        },
        ServiceRates: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        ServiceType: {
            DisplayValue: "sample",
            DisplayShortValue: "sample"
        },
        SpaceUse: ["sample"],
        SpaceUseIds: ["string"],
        SIC: {
            Summary: "sample",
            Code: "sample",
            CodeVersion: "sample",
            Text: "sample",
            Id: {}
        },
        Status: "sample",
        StorePosition: "sample",
        StoreType: "sample",
        Suite: "sample",
        TaxRates: {
            DisplayValue: "sample",
            Amount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AreaCode: "sample"
        },
        TenantCardHeader: ["sample"],
        TenantId: 1,
        TenantName: "sample",
        Term: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        TimeAtLocation: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        TimeRemaining: {
            Display: "sample",
            Value: "sample",
            Code: "sample",
            Raw: 1
        },
        TenantContacts: {
            TotalOfTenantContacts: 1,
            Items: [{
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                Role: "sample",
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                SortablePhoneNumbers: {
                    Items: [{
                        ViewModel: {
                            NumberType: "Preferred",
                            Number: "sample",
                            Desc: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    }]
                },
                EmailAddress: "sample",
                IsDedicatedRealEstateContact: !1,
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                SortOrder: 1,
                ContactMethods: {
                    Items: [{
                        Method: "InstantMessaging",
                        ProtocolId: "sample"
                    }]
                }
            }]
        },
        TenantContactsFull: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        IsDedicatedRealEstateContact: !1,
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                }
            }]
        },
        BestLeasingContact: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        IsDedicatedRealEstateContact: !1,
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                }
            }]
        },
        LastTenantRep: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                }
            }]
        },
        LastTenantRepFull: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Preferred",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Preferred",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Preferred",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                }
            }]
        },
        CompanyDetail: {
            Established: {
                Display: "sample",
                Raw: 1
            },
            Territory: "sample",
            CompanyStructure: "sample",
            StockSymbol: "sample",
            CompanyGrowth: "sample",
            NumberOfEmployees: {
                Display: "sample",
                Raw: 1
            },
            AverageAreaPerEmployee: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfLocations: {
                Display: "sample",
                Raw: 1
            },
            TotalAreaOccupied: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AverageSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AverageTerm: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            AverageOccupancyTerm: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            HeadquartersAddress: "sample",
            AlsoKnownAs: ["sample"]
        },
        LeaseDealId: 1,
        Logo: {
            Width: 1,
            Height: 1,
            AttachmentMasterId: 1,
            Uri: "sample",
            ContentType: "sample",
            AttachmentType: "Unknown",
            AttachmentTypeDescription: "sample",
            Description: "sample",
            FileExtension: "sample",
            EncryptedUri: !0
        },
        Notes: "sample",
        TenantVerification: {
            FirstVerified: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            LastUpdated: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            }
        },
        DataSource: "sample",
        AclId: 1,
        OwnerContactId: 1,
        OwnerContactName: "sample",
        LeaseOriginId: 1
    })
});
define("property.schemas.tenantSummary", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        TotalTenants: 1,
        AllTenantIds: [1],
        UserHasTenantAuthorization: !0,
        Items: [{
            TenantId: 1,
            TenantFullName: "sample",
            IndustryType: "sample",
            StoreType: "sample",
            MoveStatus: "sample",
            Employees: {
                Display: "sample",
                Raw: 1
            },
            AreaOccupied: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            MoveDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            ExpirationDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            IsAnchor: !0,
            SortableFloor: {
                ViewModel: {
                    Display: "sample",
                    Raw: 1
                },
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            LCSource: "sample",
            AclId: 1
        }]
    })
});
define("property.schemas.ukAssessments", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        LocalAuthority: "sample",
        ValuationOffice: "sample",
        Items: [{
            RatingYear: "sample",
            Total: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            Items: [{
                OfficeName: "sample",
                RateableValue: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                EffectiveDate: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                AssessmentNumber: "sample",
                AssessmentDescription: "sample",
                Owner: "sample"
            }]
        }]
    })
});
define("property.schemas.ukOwnership", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        propertyId: "sample",
        freeholds: [{
            titleNo: "sample",
            ownershipHistory: [{
                startDate: {
                    year: "sample",
                    month: "sample",
                    full: "sample",
                    raw: "sample"
                },
                endDate: {
                    year: "sample",
                    month: "sample",
                    full: "sample",
                    raw: "sample"
                },
                price: {
                    display: "sample",
                    raw: "sample",
                    value: "sample",
                    code: "sample",
                    symbol: "sample"
                },
                buyers: [{
                    address: "sample",
                    incorporationDate: {
                        year: "sample",
                        month: "sample",
                        full: "sample",
                        raw: "sample"
                    },
                    parent: {
                        address: "sample",
                        name: "sample",
                        registrationNo: "sample"
                    },
                    name: "sample",
                    registrationNo: "sample",
                    status: "sample",
                    type: "sample",
                    sic: []
                }],
                sellers: [{
                    address: "sample",
                    incorporationDate: {
                        year: "sample",
                        month: "sample",
                        full: "sample",
                        raw: "sample"
                    },
                    parent: {
                        address: "sample",
                        name: "sample",
                        registrationNo: "sample"
                    },
                    name: "sample",
                    registrationNo: "sample",
                    status: "sample",
                    type: "sample",
                    sic: []
                }]
            }]
        }],
        leaseholds: [{
            titleNo: "sample",
            ownershipHistory: [{
                startDate: {
                    year: "sample",
                    month: "sample",
                    full: "sample",
                    raw: "sample"
                },
                endDate: {
                    year: "sample",
                    month: "sample",
                    full: "sample",
                    raw: "sample"
                },
                price: {
                    display: "sample",
                    raw: "sample",
                    value: "sample",
                    code: "sample",
                    symbol: "sample"
                },
                buyers: [{
                    address: "sample",
                    incorporationDate: {
                        year: "sample",
                        month: "sample",
                        full: "sample",
                        raw: "sample"
                    },
                    parent: {
                        address: "sample",
                        name: "sample",
                        registrationNo: "sample"
                    },
                    name: "sample",
                    registrationNo: "sample",
                    status: "sample",
                    type: "sample",
                    sic: []
                }],
                sellers: [{
                    address: "sample",
                    incorporationDate: {
                        year: "sample",
                        month: "sample",
                        full: "sample",
                        raw: "sample"
                    },
                    parent: {
                        address: "sample",
                        name: "sample",
                        registrationNo: "sample"
                    },
                    name: "sample",
                    registrationNo: "sample",
                    status: "sample",
                    type: "sample",
                    sic: []
                }]
            }]
        }]
    })
});
define("property.schemas.unitMixInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        UpdatedDate: {
            Year: "sample",
            Month: "sample",
            Full: "sample",
            Raw: "sample"
        },
        DailyPricing: !1
    })
});
define("saleComp.schemas.child", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Header: {
            DetailLine1: "sample",
            DetailLine2: "sample",
            DetailLine3: "sample",
            DetailLine4: "sample",
            DetailLine5: "sample",
            CountryCode: "sample",
            IsBREEAMCertified: !0,
            IsEnergyStarCertified: !0,
            IsLeedCertified: !0,
            StarRating: 1,
            Website: "sample"
        },
        SaleCompId: 1,
        SaleCompEntityId: 1,
        CondoId: 1,
        PropertyId: 1,
        IsCondo: !0,
        TransactionDetails: {
            SaleDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            SalePrice: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerUnit: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerRoom: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PriceStatus: "sample",
            AskingPrice: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PriceDiscount: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Percentage: {
                    Display: "sample",
                    Raw: {}
                }
            },
            HasNumberOfUnitsChanged: !0,
            ActualCapRate: {
                Display: "sample",
                Raw: {}
            },
            ProFormaCapRate: {
                Display: "sample",
                Raw: {}
            },
            GrossRentMultiplier: {
                Display: "sample",
                Raw: {}
            },
            GrossIncomeMultiplier: {
                Display: "sample",
                Raw: {}
            },
            OnMarket: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            EscrowLength: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            CompStatus: "sample",
            LeasedAtSale: {
                Display: "sample",
                Raw: {}
            },
            VacancyAtSale: {
                Display: "sample",
                Raw: {}
            },
            AverageRentAtSale: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            LowPrecisionPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HighPrecisionPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HoldTimeMonths: "sample",
            TransferTax: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            RecordingDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            DocumentNumber: "sample",
            SaleType: "sample",
            Tenure: "sample",
            SaleCondition: ["sample"],
            NonArmsLength: ["sample"],
            Financing: ["sample"]
        },
        AssessmentAtSale: {
            AssessedImprovedValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedImprovedValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedLandValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedLandValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedTotalValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedTotalValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedPercentage: {
                Display: "sample",
                Raw: {}
            },
            PercentImproved: {
                Display: "sample",
                Raw: {}
            },
            AssessedYear: "sample",
            TaxYear: "sample",
            TaxAmount: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            TaxCodeArea: "sample"
        },
        IncomeAndExpenses: {
            Items: [{
                IncomeAndExpenseId: 1,
                IncomeAndExpensesType: 1,
                Header: "sample",
                Year: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                GrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsGrossIncomeApproximate: !0,
                GrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OtherIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOtherIncomeApproximate: !0,
                OtherIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Vacancy: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsVacancyApproximate: !0,
                VacancyRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                VacancyPercentage: {
                    Display: "sample",
                    Raw: {}
                },
                EffectiveGrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsEffectiveGrossIncomeApproximate: !0,
                EffectiveGrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OperatingExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOperatingExpensesApproximate: !0,
                OperatingExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Taxes: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTaxesApproximate: !0,
                TaxesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                TotalExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTotalExpensesApproximate: !0,
                TotalExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                NetOperatingIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsNetOperatingIncomeApproximate: !0,
                NetOperatingIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CapitalExpenditures: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCapitalExpendituresApproximate: !0,
                CapitalExpendituresRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                DebtService: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsDebtServiceApproximate: !0,
                DebtServiceRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CashFlow: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCashFlowApproximate: !0,
                CashFlowRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                PropertyTypeId: 1
            }]
        },
        IndividualCondo: {
            SoldPrice: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PriceStatus: "sample",
            CondoId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyId: 1,
            PropertyType: {
                Display: "sample",
                Raw: 1
            },
            PropertyAddress: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Rating: 1,
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Breakdown: [{
                Area: "sample",
                BreakdownType: "sample",
                BreakdownTypeId: "string",
                Floor: "sample"
            }],
            CondoUnits: {
                DisplayValue: "sample",
                Items: ["sample"]
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RecordedOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: 1,
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: 1,
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: 1,
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample"
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: 1,
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: 1,
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample"
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: 1,
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample"
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: 1,
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            },
            TrueOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: 1,
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: 1,
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: 1,
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample"
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: 1,
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: 1,
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample"
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: 1,
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: 1,
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: 1,
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample"
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: 1,
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            }
        },
        ForLeaseAtSale: {
            TotalAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            VacantArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            PercentLeased: {
                Display: "sample",
                Raw: {}
            },
            MaxContiguousArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SmallestAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AskingRentRange: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            NumberOfSpaces: {
                Display: "sample",
                Raw: {}
            },
            AdditionalRent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            ServiceCharge: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            SpaceUseSummary: {
                Items: [{
                    SpaceUseId: 1,
                    SpaceUseName: "sample",
                    SpaceUseDescription: "sample",
                    AvailableArea: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    }
                }]
            }
        }
    })
});
define("saleComp.schemas.details", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Header: {
            DetailLine1: "sample",
            DetailLine2: "sample",
            DetailLine3: "sample",
            DetailLine4: "sample",
            DetailLine5: "sample",
            CountryCode: "sample",
            IsBREEAMCertified: !0,
            IsEnergyStarCertified: !0,
            IsLeedCertified: !0,
            StarRating: 1,
            Website: "sample"
        },
        RecordedBuyers: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        TransactionDetails: {
            SaleDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            SalePrice: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerUnit: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerRoom: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PriceStatus: "sample",
            AskingPrice: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Maximum: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                }
            },
            PriceDiscount: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Percentage: {
                    Display: "sample",
                    Raw: {}
                }
            },
            HasNumberOfUnitsChanged: !0,
            ActualCapRate: {
                Display: "sample",
                Raw: {}
            },
            ProFormaCapRate: {
                Display: "sample",
                Raw: {}
            },
            GrossRentMultiplier: {
                Display: "sample",
                Raw: {}
            },
            GrossIncomeMultiplier: {
                Display: "sample",
                Raw: {}
            },
            OnMarket: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            EscrowLength: {
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 1
            },
            CompStatus: "sample",
            LeasedAtSale: {
                Display: "sample",
                Raw: {}
            },
            VacancyAtSale: {
                Display: "sample",
                Raw: {}
            },
            AverageRentAtSale: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            LowPrecisionPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HighPrecisionPricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            HoldTimeMonths: "sample",
            TransferTax: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            RecordingDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            DocumentNumber: "sample",
            SaleType: "sample",
            Tenure: "sample",
            SaleCondition: ["sample"],
            NonArmsLength: ["sample"],
            Financing: ["sample"]
        },
        AssessmentAtSale: {
            AssessedImprovedValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedImprovedValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedLandValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedLandValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedTotalValue: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            AssessedTotalValueRate: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            AssessedPercentage: {
                Display: "sample",
                Raw: {}
            },
            AssessedYear: "sample"
        },
        TrueBuyers: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        RecordedSellers: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        TrueSellers: {
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        BuyerBrokers: {
            HasNoBrokerOnDeal: !0,
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        ListingBrokers: {
            HasNoBrokerOnDeal: !0,
            Items: [{
                CompanyId: 1,
                Name: "sample",
                Address: {
                    BuildingNumber: "sample",
                    BuildingName: "sample",
                    BuildingPark: "sample",
                    Building: "sample",
                    CityName: "sample",
                    DeliveryAddress: "sample",
                    Subaddress: "sample",
                    CrossStreetDescription: "sample",
                    OneLine: "sample",
                    AllLines: ["sample"],
                    Locality: "sample",
                    PostalCode: "sample",
                    LocalityAndPostalCode: "sample",
                    LocalityAndFullPostalCode: "sample",
                    PostalCodeAndLocality: "sample",
                    CountryCode: "sample",
                    CountryName: "sample",
                    Subdivision: "sample",
                    SubdivisionCode: "sample",
                    SubdivisionDescription: "sample",
                    RegionName: "sample",
                    CountyName: "sample"
                },
                AvailableInProfessionalDirectory: !0,
                SortableAddress: {
                    ViewModel: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    SortingAscendingValue: "sample",
                    SortingDescendingValue: "sample"
                },
                DisplayAddress: {
                    Lines: ["sample"],
                    Location: {
                        Latitude: 3.2,
                        Longitude: 3.2
                    }
                },
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                Website: {
                    Uri: "http://www.costar.com",
                    HostName: "sample"
                },
                Contacts: {
                    Items: [{
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    }]
                },
                InCoStarRealEstate: !0,
                IndustryTypeId: {},
                SortOrder: 1,
                LogoImage: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                CoStarResearchContact: {
                    PersonId: 1,
                    Name: "sample",
                    Title: "sample",
                    Role: "sample",
                    AvailableInProfessionalDirectory: !0,
                    ExistsInEnterprise: !0,
                    IsBestLeasingContact: !0,
                    IsDedicatedRealEstateContact: !0,
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    SortablePhoneNumbers: {
                        Items: [{
                            ViewModel: {
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            },
                            SortingAscendingValue: "sample",
                            SortingDescendingValue: "sample"
                        }]
                    },
                    EmailAddress: "sample",
                    ManagerEmailAddress: "sample",
                    Thumbnail: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    SortOrder: 1,
                    ContactMethods: {
                        Items: [{
                            Method: "InstantMessaging",
                            ProtocolId: "sample"
                        }]
                    }
                },
                DateAssumedRole: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                Suite: "sample",
                BuyerOrSellerType: "sample",
                OwnerSuperType: "sample",
                OriginCountry: "sample",
                OriginType: "sample",
                PreviousActivity: "sample",
                ExistsInEnterprise: !0
            }]
        },
        LenderNames: ["sample"],
        TitleCompanyName: "sample",
        Properties: [{
            SoldPrice: {
                Display: "sample",
                Raw: 1.2,
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: 1.2,
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerAreaLand: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: 1.2,
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PricePerAcreLand: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: 1.2,
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PercentageLeased: {
                Display: "sample",
                Raw: 1.2
            },
            PriceStatus: "sample",
            PricePerRoom: {
                Display: "sample",
                Raw: 1.1,
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerUnit: {
                Display: "sample",
                Raw: 1.2,
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PropertyId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyType: {
                Display: "sample",
                Raw: 1
            },
            Size: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            },
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: 1
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: 1
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            Rating: 1,
            YearBuiltRenovated: {
                DisplayValue: "sample",
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample"
            }
        }],
        Condos: [{
            SoldPrice: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PriceStatus: "sample",
            CondoId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyId: 1,
            PropertyType: {
                Display: "sample",
                Raw: 1
            },
            PropertyAddress: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Rating: 1,
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Breakdown: [{
                Area: "sample",
                BreakdownType: "sample",
                BreakdownTypeId: "string",
                Floor: "sample"
            }],
            CondoUnits: {
                DisplayValue: "sample",
                Items: ["sample"]
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RecordedOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Office",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    OriginType: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            },
            TrueOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Office",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    OriginType: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            }
        }],
        Notes: "sample",
        IncomeAndExpenses: {
            Items: [{
                IncomeAndExpenseId: 1,
                IncomeAndExpensesType: 1,
                Header: "sample",
                Year: {
                    Year: "sample",
                    Month: "sample",
                    Full: "sample",
                    Raw: "sample"
                },
                GrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsGrossIncomeApproximate: !0,
                GrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OtherIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOtherIncomeApproximate: !0,
                OtherIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Vacancy: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsVacancyApproximate: !0,
                VacancyRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                VacancyPercentage: {
                    Display: "sample",
                    Raw: {}
                },
                EffectiveGrossIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsEffectiveGrossIncomeApproximate: !0,
                EffectiveGrossIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                OperatingExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsOperatingExpensesApproximate: !0,
                OperatingExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                Taxes: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTaxesApproximate: !0,
                TaxesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                TotalExpenses: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsTotalExpensesApproximate: !0,
                TotalExpensesRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                NetOperatingIncome: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsNetOperatingIncomeApproximate: !0,
                NetOperatingIncomeRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CapitalExpenditures: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCapitalExpendituresApproximate: !0,
                CapitalExpendituresRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                DebtService: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsDebtServiceApproximate: !0,
                DebtServiceRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                CashFlow: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                IsCashFlowApproximate: !0,
                CashFlowRate: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                PropertyTypeId: 1
            }]
        },
        ForLeaseAtSale: {
            TotalAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            VacantArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            PercentLeased: {
                Display: "sample",
                Raw: {}
            },
            MaxContiguousArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            SmallestAvailableArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            AskingRentRange: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Rate: {
                        DisplayValue: "sample",
                        Amount: {
                            Display: "sample",
                            Raw: {},
                            Value: "sample",
                            Code: "sample",
                            Symbol: "sample"
                        },
                        AreaCode: "sample"
                    },
                    Services: "sample"
                }
            },
            NumberOfSpaces: {
                Display: "sample",
                Raw: {}
            },
            AdditionalRent: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            ServiceCharge: {
                Display: "sample",
                AlternateDisplay: "sample",
                Minimum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                },
                Maximum: {
                    DisplayValue: "sample",
                    Amount: {
                        Display: "sample",
                        Raw: {},
                        Value: "sample",
                        Code: "sample",
                        Symbol: "sample"
                    },
                    AreaCode: "sample"
                }
            },
            SpaceUseSummary: {
                Items: [{
                    SpaceUseId: 1,
                    SpaceUseName: "sample",
                    SpaceUseDescription: "sample",
                    AvailableArea: {
                        AlternateDisplay: "sample",
                        Display: "sample",
                        Value: "sample",
                        Code: "sample",
                        Raw: 3.2
                    }
                }]
            }
        },
        IndividualCondo: {
            SoldPrice: {
                Display: "sample",
                Raw: {},
                Value: "sample",
                Code: "sample",
                Symbol: "sample"
            },
            PricePerArea: {
                DisplayValue: "sample",
                Amount: {
                    Display: "sample",
                    Raw: {},
                    Value: "sample",
                    Code: "sample",
                    Symbol: "sample"
                },
                AreaCode: "sample"
            },
            PriceStatus: "sample",
            CondoId: 1,
            Address: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            PropertyName: "sample",
            PropertyId: 1,
            PropertyType: {
                Display: "sample",
                Raw: 1
            },
            PropertyAddress: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            Rating: 1,
            CondoType: "sample",
            CondoFloor: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            CondoUnit: {
                SortingAscendingValue: "sample",
                SortingDescendingValue: "sample",
                Display: "sample",
                Raw: 1
            },
            Breakdown: [{
                Area: "sample",
                BreakdownType: "sample",
                BreakdownTypeId: "string",
                Floor: "sample"
            }],
            CondoUnits: {
                DisplayValue: "sample",
                Items: ["sample"]
            },
            CondoSize: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            RecordedOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Office",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    OriginType: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            },
            TrueOwner: {
                Items: [{
                    CompanyId: 1,
                    Name: "sample",
                    Address: {
                        BuildingNumber: "sample",
                        BuildingName: "sample",
                        BuildingPark: "sample",
                        Building: "sample",
                        CityName: "sample",
                        DeliveryAddress: "sample",
                        Subaddress: "sample",
                        CrossStreetDescription: "sample",
                        OneLine: "sample",
                        AllLines: ["sample"],
                        Locality: "sample",
                        PostalCode: "sample",
                        LocalityAndPostalCode: "sample",
                        LocalityAndFullPostalCode: "sample",
                        PostalCodeAndLocality: "sample",
                        CountryCode: "sample",
                        CountryName: "sample",
                        Subdivision: "sample",
                        SubdivisionCode: "sample",
                        SubdivisionDescription: "sample",
                        RegionName: "sample",
                        CountyName: "sample"
                    },
                    AvailableInProfessionalDirectory: !0,
                    SortableAddress: {
                        ViewModel: {
                            BuildingNumber: "sample",
                            BuildingName: "sample",
                            BuildingPark: "sample",
                            Building: "sample",
                            CityName: "sample",
                            DeliveryAddress: "sample",
                            Subaddress: "sample",
                            CrossStreetDescription: "sample",
                            OneLine: "sample",
                            AllLines: ["sample"],
                            Locality: "sample",
                            PostalCode: "sample",
                            LocalityAndPostalCode: "sample",
                            LocalityAndFullPostalCode: "sample",
                            PostalCodeAndLocality: "sample",
                            CountryCode: "sample",
                            CountryName: "sample",
                            Subdivision: "sample",
                            SubdivisionCode: "sample",
                            SubdivisionDescription: "sample",
                            RegionName: "sample",
                            CountyName: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    },
                    DisplayAddress: {
                        Lines: ["sample"],
                        Location: {
                            Latitude: 3.2,
                            Longitude: 3.2
                        }
                    },
                    PhoneNumbers: {
                        Items: [{
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        }]
                    },
                    Website: {
                        Uri: "http://www.costar.com",
                        HostName: "sample"
                    },
                    Contacts: {
                        Items: [{
                            PersonId: 1,
                            Name: "sample",
                            Title: "sample",
                            Role: "sample",
                            AvailableInProfessionalDirectory: !0,
                            ExistsInEnterprise: !0,
                            IsBestLeasingContact: !0,
                            IsDedicatedRealEstateContact: !0,
                            PhoneNumbers: {
                                Items: [{
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                }]
                            },
                            SortablePhoneNumbers: {
                                Items: [{
                                    ViewModel: {
                                        NumberType: "Office",
                                        Number: "sample",
                                        Desc: "sample"
                                    },
                                    SortingAscendingValue: "sample",
                                    SortingDescendingValue: "sample"
                                }]
                            },
                            EmailAddress: "sample",
                            ManagerEmailAddress: "sample",
                            Thumbnail: {
                                Width: 1,
                                Height: 1,
                                AttachmentMasterId: 1,
                                Uri: "sample",
                                ContentType: "sample",
                                AttachmentType: "Unknown",
                                AttachmentTypeDescription: "sample",
                                Description: "sample",
                                FileExtension: "sample",
                                EncryptedUri: !0
                            },
                            SortOrder: 1,
                            ContactMethods: {
                                Items: [{
                                    Method: "InstantMessaging",
                                    ProtocolId: "sample"
                                }]
                            }
                        }]
                    },
                    InCoStarRealEstate: !0,
                    IndustryTypeId: {},
                    SortOrder: 1,
                    LogoImage: {
                        Width: 1,
                        Height: 1,
                        AttachmentMasterId: 1,
                        Uri: "sample",
                        ContentType: "sample",
                        AttachmentType: "Unknown",
                        AttachmentTypeDescription: "sample",
                        Description: "sample",
                        FileExtension: "sample",
                        EncryptedUri: !0
                    },
                    CoStarResearchContact: {
                        PersonId: 1,
                        Name: "sample",
                        Title: "sample",
                        Role: "sample",
                        AvailableInProfessionalDirectory: !0,
                        ExistsInEnterprise: !0,
                        IsBestLeasingContact: !0,
                        IsDedicatedRealEstateContact: !0,
                        PhoneNumbers: {
                            Items: [{
                                NumberType: "Office",
                                Number: "sample",
                                Desc: "sample"
                            }]
                        },
                        SortablePhoneNumbers: {
                            Items: [{
                                ViewModel: {
                                    NumberType: "Office",
                                    Number: "sample",
                                    Desc: "sample"
                                },
                                SortingAscendingValue: "sample",
                                SortingDescendingValue: "sample"
                            }]
                        },
                        EmailAddress: "sample",
                        ManagerEmailAddress: "sample",
                        Thumbnail: {
                            Width: 1,
                            Height: 1,
                            AttachmentMasterId: 1,
                            Uri: "sample",
                            ContentType: "sample",
                            AttachmentType: "Unknown",
                            AttachmentTypeDescription: "sample",
                            Description: "sample",
                            FileExtension: "sample",
                            EncryptedUri: !0
                        },
                        SortOrder: 1,
                        ContactMethods: {
                            Items: [{
                                Method: "InstantMessaging",
                                ProtocolId: "sample"
                            }]
                        }
                    },
                    DateAssumedRole: {
                        Year: "sample",
                        Month: "sample",
                        Full: "sample",
                        Raw: "sample"
                    },
                    Suite: "sample",
                    BuyerOrSellerType: "sample",
                    OwnerSuperType: "sample",
                    OriginCountry: "sample",
                    OriginType: "sample",
                    PreviousActivity: "sample",
                    ExistsInEnterprise: !0
                }]
            }
        },
        Portfolio: {
            Name: "sample",
            NumberOfProperties: {
                Display: "sample",
                Raw: {}
            },
            NumberOfCondos: {
                Display: "sample",
                Raw: {}
            },
            NumberOfPropertiesAndCondos: {
                Display: "sample",
                Raw: {}
            },
            Size: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            NumberOfUnits: {
                Display: "sample",
                Raw: {}
            },
            NumberOfRooms: {
                Display: "sample",
                Raw: {}
            },
            BuildingArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            LowPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            HighPrecisionLandArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            IsShoppingCenter: !0
        },
        SourcesAndResearch: {
            LastUpdatedDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            PublicationDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            Sources: ["sample"],
            Researcher: {
                PersonId: 1,
                Name: "sample",
                Title: "sample",
                Role: "sample",
                AvailableInProfessionalDirectory: !0,
                ExistsInEnterprise: !0,
                IsBestLeasingContact: !0,
                IsDedicatedRealEstateContact: !0,
                PhoneNumbers: {
                    Items: [{
                        NumberType: "Office",
                        Number: "sample",
                        Desc: "sample"
                    }]
                },
                SortablePhoneNumbers: {
                    Items: [{
                        ViewModel: {
                            NumberType: "Office",
                            Number: "sample",
                            Desc: "sample"
                        },
                        SortingAscendingValue: "sample",
                        SortingDescendingValue: "sample"
                    }]
                },
                EmailAddress: "sample",
                ManagerEmailAddress: "sample",
                Thumbnail: {
                    Width: 1,
                    Height: 1,
                    AttachmentMasterId: 1,
                    Uri: "sample",
                    ContentType: "sample",
                    AttachmentType: "Unknown",
                    AttachmentTypeDescription: "sample",
                    Description: "sample",
                    FileExtension: "sample",
                    EncryptedUri: !0
                },
                SortOrder: 1,
                ContactMethods: {
                    Items: [{
                        Method: "InstantMessaging",
                        ProtocolId: "sample"
                    }]
                }
            }
        }
    })
});
define("saleComp.schemas.header", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        DetailLine1: "sample",
        DetailLine2: "sample",
        DetailLine3: "sample",
        DetailLine4: "sample",
        DetailLine5: "sample",
        CountryCode: "sample",
        IsBREEAMCertified: !0,
        IsEnergyStarCertified: !0,
        IsLeedCertified: !0,
        StarRating: 1,
        Website: "sample"
    })
});
define("saleComp.schemas.unitMix", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        PropertyId: 1,
        DetailSection: {
            Items: [{
                BedAndBath: "sample",
                MinimumAskingRentPerUnit: "sample",
                MaximumAskingRentPerUnit: "sample",
                MinimumAskingRentPerArea: "sample",
                MaximumAskingRentPerArea: "sample",
                MinimumEffectiveRentPerUnit: "sample",
                MaximumEffectiveRentPerUnit: "sample",
                MinimumEffectiveRentPerArea: "sample",
                MaximumEffectiveRentPerArea: "sample",
                AskingRentPerArea: "sample",
                AskingRentPerBed: "sample",
                AskingRentPerUnit: "sample",
                AverageArea: "sample",
                Bath: "sample",
                Bedroom: "sample",
                Concessions: "sample",
                EffectiveRentPerArea: "sample",
                EffectiveRentPerUnit: "sample",
                Totals: "sample",
                UnitMixNumberOfBeds: "sample",
                UnitMixPercentage: "sample",
                UnitMixUnits: "sample",
                VacancyRate: "sample",
                VacantUnits: "sample"
            }]
        },
        SummarySection: {
            Items: [{
                BedAndBath: "sample",
                MinimumAskingRentPerUnit: "sample",
                MaximumAskingRentPerUnit: "sample",
                MinimumAskingRentPerArea: "sample",
                MaximumAskingRentPerArea: "sample",
                MinimumEffectiveRentPerUnit: "sample",
                MaximumEffectiveRentPerUnit: "sample",
                MinimumEffectiveRentPerArea: "sample",
                MaximumEffectiveRentPerArea: "sample",
                AskingRentPerArea: "sample",
                AskingRentPerBed: "sample",
                AskingRentPerUnit: "sample",
                AverageArea: "sample",
                Bath: "sample",
                Bedroom: "sample",
                Concessions: "sample",
                EffectiveRentPerArea: "sample",
                EffectiveRentPerUnit: "sample",
                Totals: "sample",
                UnitMixNumberOfBeds: "sample",
                UnitMixPercentage: "sample",
                UnitMixUnits: "sample",
                VacancyRate: "sample",
                VacantUnits: "sample"
            }]
        },
        ExtraData: {
            UpdatedDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            DailyPricing: !0
        }
    })
});
define("surveys.schemas.survey", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        ClientName: "sample",
        CreatedDate: "sample",
        ApplicableCountries: ["sample"],
        ClientId: 0,
        Criteria: {},
        ErrorMessage: {},
        IsAlert: !1,
        Name: "sample",
        Notes: "sample",
        Product: 1,
        QueryCategory: 1,
        QueryType: 1,
        SearchType: "sample",
        SurveyId: 1
    })
});
define("surveys.schemas.surveyId", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Value: 1
    })
});
define("surveys.schemas.surveys", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            ApplicableCountries: ["sample"],
            ClientFolder: {
                ClientId: 1,
                ClientName: "sample"
            },
            IsAlert: !0,
            Notes: "sample",
            Product: "sample",
            ProductId: 1,
            QueryCategory: 1,
            QueryType: 1,
            ReadableInProductDataServices: !0,
            ReasonForNonReadability: "sample",
            FileId: 1,
            Name: "sample",
            Date: "sample",
            DateSortValue: 1
        }]
    })
});
define("tenant.schemas.fullTransactionList", ["utility.objects"], function(n) {
    "use strict";
    return n.clear({
        MoveLead: {
            PropertyId: 1,
            TransactionDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            ActivityDescription: "sample",
            ActivityId: 1,
            Address: {
                BuildingNumber: "sample",
                BuildingName: "sample",
                BuildingPark: "sample",
                Building: "sample",
                CityName: "sample",
                DeliveryAddress: "sample",
                Subaddress: "sample",
                CrossStreetDescription: "sample",
                OneLine: "sample",
                AllLines: ["sample"],
                Locality: "sample",
                PostalCode: "sample",
                LocalityAndPostalCode: "sample",
                LocalityAndFullPostalCode: "sample",
                PostalCodeAndLocality: "sample",
                CountryCode: "sample",
                CountryName: "sample",
                Subdivision: "sample",
                SubdivisionCode: "sample",
                SubdivisionDescription: "sample",
                RegionName: "sample",
                CountyName: "sample"
            },
            AreaChange: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            OccupiedArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            ImageUrl: "http://www.costar.com"
        },
        AllLeaseDealIds: [1],
        Items: [{
            LeaseDealId: 1,
            TransactionDate: {
                Year: "sample",
                Month: "sample",
                Full: "sample",
                Raw: "sample"
            },
            Activity: "sample",
            Building: "sample",
            AreaChange: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            },
            OccupiedArea: {
                AlternateDisplay: "sample",
                Display: "sample",
                Value: "sample",
                Code: "sample",
                Raw: 3.2
            }
        }]
    })
});
define("user.schemas.userInfo", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        IsAuthenticated: !0,
        UserId: 1,
        ContactId: 1,
        IsCoStarEmployee: !0,
        FullName: "sample",
        CompanyId: 1,
        RootCompanyId: 1,
        CompanyName: "sample",
        EmailAddress: "sample"
    })
});
define("user.schemas.userNote", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        MyNotes: {
            Items: [{
                EntityId: 1,
                FieldNo: 0,
                FieldValue: "sample"
            }]
        }
    })
});
define("user.schemas.userRoles", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            Id: 1
        }]
    })
});
define("schemas.attachments", ["utility.objects"], function(n) {
    "use strict";
    return n.convertToSchema({
        Items: [{
            EntityType: "CondoUnit",
            Items: [{
                Height: 1,
                Width: 1,
                AttachmentMasterId: 1,
                EntityId: 1,
                EntityType: "CondoUnit",
                Uri: "http://www.costar.com",
                ContentType: "sample",
                AttachmentType: "Unknown",
                AttachmentTypeDescription: "sample",
                Description: "sample",
                FileExtension: "sample",
                EncryptedUri: !0,
                ExternalReferences: {
                    Items: [{
                        Key: "UGQ5_Df5A",
                        Uri: "http://s.lnimg.com/video/play/UGQ5_Df5A"
                    }]
                }
            }]
        }]
    })
});