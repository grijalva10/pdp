# CoStar Data Model

This document outlines the complete database schema for CoStar's commercial real estate intelligence platform, based on analysis of API responses and business logic requirements.

## Company

Core company/organization entity storing business information and corporate data.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| companyId | INT PRIMARY KEY | Unique company identifier |
| companyKey | VARCHAR(100) UNIQUE | Company slug/identifier |
| companyName | VARCHAR(255) | Official legal company name |
| name | VARCHAR(255) | Display name |
| industryTypeId | INT | Industry classification reference |
| sicId | INT | SIC code reference |
| naicsId | INT | NAICS code reference |
| tickerSymbol | VARCHAR(10) | Stock ticker symbol |
| creditRating | VARCHAR(20) | Credit assessment |
| revenue | VARCHAR(50) | Annual revenue |
| yearEstablished | VARCHAR(4) | Founded year |
| numberOfEmployees | VARCHAR(50) | Employee count |
| numberOfLocations | VARCHAR(50) | Location count |
| parentCompanyId | INT | Parent company reference |
| primaryAddressId | INT | Primary address reference |
| website | VARCHAR(500) | Company website |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | industries | industryTypeId | Company industry classification |
| Many-to-One | sic_codes | sicId | SIC industry code |
| Many-to-One | naics_codes | naicsId | NAICS industry code |
| Many-to-One | addresses | primaryAddressId | Primary business address |
| Self-Reference | companies | parentCompanyId | Corporate hierarchy |
| One-to-Many | company_addresses | companyId | Multiple company locations |
| One-to-Many | company_contacts | companyId | Company personnel |
| One-to-Many | company_properties | companyId | Owned/managed properties |

## Contact

Individual people associated with companies, properties, and transactions.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| contactId | INT PRIMARY KEY | Unique contact identifier |
| contactKey | VARCHAR(100) UNIQUE | Contact slug/identifier |
| firstName | VARCHAR(100) | First name |
| lastName | VARCHAR(100) | Last name |
| fullName | VARCHAR(255) | Complete name |
| title | VARCHAR(100) | Job title |
| companyId | INT | Associated company |
| primaryAddressId | INT | Primary address reference |
| bio | TEXT | Contact biography |
| linkedInUrl | VARCHAR(500) | LinkedIn profile |
| photoUrl | VARCHAR(500) | Profile photo URL |
| isActive | BOOLEAN | Contact status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | companies | companyId | Associated company |
| Many-to-One | addresses | primaryAddressId | Primary contact address |
| One-to-Many | contact_phone_numbers | contactId | Contact phone numbers |
| One-to-Many | contact_email_addresses | contactId | Contact email addresses |
| Many-to-Many | lease_deals | contact_lease_deals | Deal involvement |
| Many-to-Many | sale_transactions | contact_sale_transactions | Transaction involvement |

## Address

Normalized address entity for all location data across the platform.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| addressId | INT PRIMARY KEY | Unique address identifier |
| addressKey | VARCHAR(100) UNIQUE | Address slug/identifier |
| streetNumber | VARCHAR(20) | Street number |
| streetNumberEnd | VARCHAR(20) | Ending number for ranges |
| streetDirection | VARCHAR(10) | Direction (N, S, E, W) |
| streetName | VARCHAR(255) | Street name |
| streetType | VARCHAR(20) | Street type (Ave, St, Blvd) |
| unit | VARCHAR(50) | Unit/suite number |
| city | VARCHAR(100) | City name |
| state | VARCHAR(50) | State/province |
| postalCode | VARCHAR(20) | ZIP/postal code |
| country | VARCHAR(100) | Country |
| countyId | INT | County reference |
| latitude | DECIMAL(10,8) | Latitude coordinate |
| longitude | DECIMAL(11,8) | Longitude coordinate |
| marketId | INT | Market reference |
| submarketId | INT | Submarket reference |
| oneLineAddress | VARCHAR(500) | Formatted single line address |
| isValidated | BOOLEAN | Address validation status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | counties | countyId | County classification |
| Many-to-One | markets | marketId | Market classification |
| Many-to-One | submarkets | submarketId | Submarket classification |
| One-to-Many | company_addresses | addressId | Company locations |
| One-to-Many | properties | addressId | Property locations |
| One-to-Many | contacts | primaryAddressId | Contact addresses |

## Phone_Number

Phone number entity with type classification and formatting.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| phoneId | INT PRIMARY KEY | Unique phone identifier |
| phoneNumber | VARCHAR(50) | Formatted phone number |
| phoneNumberRaw | VARCHAR(20) | Raw digits only |
| numberType | INT | Type (1=phone, 2=mobile, 3=fax) |
| extension | VARCHAR(10) | Phone extension |
| countryCode | VARCHAR(5) | International country code |
| description | VARCHAR(20) | Description (p, m, f) |
| isActive | BOOLEAN | Phone status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Number Type

| ID | Label |
|----|-------|
| 1 | Phone |
| 2 | Mobile |
| 3 | Fax |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | contact_phone_numbers | phoneId | Contact phone associations |
| One-to-Many | company_phone_numbers | phoneId | Company phone associations |

## Email_Address

Email address entity for contacts and companies.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| emailId | INT PRIMARY KEY | Unique email identifier |
| emailAddress | VARCHAR(255) | Email address |
| emailType | VARCHAR(50) | Type (business, personal) |
| isActive | BOOLEAN | Email status |
| isVerified | BOOLEAN | Verification status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | contact_email_addresses | emailId | Contact email associations |
| One-to-Many | company_email_addresses | emailId | Company email associations |

## Property

Core property entity representing real estate assets.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| propertyId | INT PRIMARY KEY | Unique property identifier |
| propertyKey | VARCHAR(100) UNIQUE | Property slug/identifier |
| propertyName | VARCHAR(255) | Property name |
| addressId | INT | Property address |
| propertyTypeId | INT | Property type classification |
| propertyClassId | INT | Property class (A, B, C) |
| buildingId | INT | Associated building |
| totalSqFt | INT | Total square footage |
| lotSize | DECIMAL(10,2) | Lot size in acres |
| yearBuilt | INT | Construction year |
| yearRenovated | INT | Last renovation year |
| stories | INT | Number of stories |
| parkingSpaces | INT | Number of parking spaces |
| parkingRatio | DECIMAL(4,2) | Parking ratio per 1000 SF |
| occupancyRate | DECIMAL(5,2) | Current occupancy percentage |
| ownerCompanyId | INT | Property owner |
| managementCompanyId | INT | Property management company |
| isActive | BOOLEAN | Property status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | addresses | addressId | Property location |
| Many-to-One | property_types | propertyTypeId | Property type |
| Many-to-One | property_classes | propertyClassId | Property class |
| Many-to-One | buildings | buildingId | Building association |
| Many-to-One | companies | ownerCompanyId | Property owner |
| Many-to-One | companies | managementCompanyId | Management company |
| One-to-Many | spaces | propertyId | Property spaces/units |
| One-to-Many | lease_deals | propertyId | Property lease deals |
| One-to-Many | sale_transactions | propertyId | Property sales |

## Space

Individual leasable spaces/units within properties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| spaceId | INT PRIMARY KEY | Unique space identifier |
| spaceKey | VARCHAR(100) UNIQUE | Space slug/identifier |
| propertyId | INT | Parent property |
| suite | VARCHAR(50) | Suite/unit number |
| floor | VARCHAR(20) | Floor number |
| spaceSqFt | INT | Space square footage |
| spaceUseId | INT | Space use classification |
| occupancyStatus | VARCHAR(50) | Occupancy status |
| rentPerSqFt | DECIMAL(8,2) | Current rent per SF |
| leaseExpirationDate | DATE | Current lease expiration |
| tenantCompanyId | INT | Current tenant |
| availableDate | DATE | Availability date |
| condition | VARCHAR(100) | Space condition |
| buildoutStatus | VARCHAR(100) | Buildout status |
| isActive | BOOLEAN | Space status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Occupancy Status

| Label |
|-------|
| Vacant |
| Occupied |
| Available |
| Pre-Leased |
| Owner Occupied |

### Enum Values - Space Condition

| Label |
|-------|
| Excellent |
| Good |
| Average |
| Fair |
| Poor |
| Unknown |

### Enum Values - Buildout Status

| Label |
|-------|
| Vanilla Shell |
| Warm Shell |
| Cold Shell |
| Built Out |
| Partial Build Out |
| Full Build Out |
| Spec Suite |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Parent property |
| Many-to-One | space_uses | spaceUseId | Space use type |
| Many-to-One | companies | tenantCompanyId | Current tenant |
| One-to-Many | lease_deals | spaceId | Space lease deals |

## Building

Building entity for multi-property complexes or detailed building data.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| buildingId | INT PRIMARY KEY | Unique building identifier |
| buildingKey | VARCHAR(100) UNIQUE | Building slug/identifier |
| buildingName | VARCHAR(255) | Building name |
| addressId | INT | Building address |
| buildingClassId | INT | Building class |
| totalSqFt | INT | Total building square footage |
| yearBuilt | INT | Construction year |
| yearRenovated | INT | Last renovation year |
| stories | INT | Number of stories |
| elevators | INT | Number of elevators |
| parkingSpaces | INT | Total parking spaces |
| isActive | BOOLEAN | Building status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | addresses | addressId | Building location |
| Many-to-One | building_classes | buildingClassId | Building class |
| One-to-Many | properties | buildingId | Building properties |

## Lease_Deal

Lease transaction records with deal terms and parties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| leaseDealId | INT PRIMARY KEY | Unique lease deal identifier |
| leaseDealKey | VARCHAR(100) UNIQUE | Lease deal slug/identifier |
| propertyId | INT | Property reference |
| spaceId | INT | Space reference |
| tenantCompanyId | INT | Tenant company |
| landlordCompanyId | INT | Landlord company |
| tenantBrokerId | INT | Tenant representative |
| landlordBrokerId | INT | Landlord representative |
| leaseType | VARCHAR(50) | Lease type (new, renewal, expansion) |
| leasedSqFt | INT | Leased square footage |
| startDate | DATE | Lease start date |
| expirationDate | DATE | Lease expiration date |
| termMonths | INT | Lease term in months |
| rentPerSqFt | DECIMAL(8,2) | Starting rent per SF |
| effectiveRent | DECIMAL(8,2) | Effective rent per SF |
| escalationRate | DECIMAL(5,2) | Annual escalation rate |
| freeRentMonths | INT | Free rent period |
| tenantImprovements | DECIMAL(12,2) | TI allowance |
| signDate | DATE | Lease signing date |
| moveInDate | DATE | Tenant move-in date |
| dealSource | VARCHAR(100) | Data source |
| isVerified | BOOLEAN | Deal verification status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Leased property |
| Many-to-One | spaces | spaceId | Leased space |
| Many-to-One | companies | tenantCompanyId | Tenant company |
| Many-to-One | companies | landlordCompanyId | Landlord company |
| Many-to-One | contacts | tenantBrokerId | Tenant broker |
| Many-to-One | contacts | landlordBrokerId | Landlord broker |
| One-to-Many | lease_comparables | leaseDealId | Deal comparables |

## Sale_Transaction

Property sale transaction records.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| saleId | INT PRIMARY KEY | Unique sale identifier |
| saleKey | VARCHAR(100) UNIQUE | Sale slug/identifier |
| propertyId | INT | Property sold |
| buyerCompanyId | INT | Buyer company |
| sellerCompanyId | INT | Seller company |
| buyerBrokerId | INT | Buyer representative |
| sellerBrokerId | INT | Seller representative |
| salePrice | DECIMAL(15,2) | Sale price |
| pricePerSqFt | DECIMAL(8,2) | Price per square foot |
| capRate | DECIMAL(5,2) | Capitalization rate |
| saleDate | DATE | Sale closing date |
| recordingDate | DATE | Recording date |
| saleType | VARCHAR(50) | Type of sale |
| financing | VARCHAR(100) | Financing details |
| deedType | VARCHAR(50) | Deed type |
| documentNumber | VARCHAR(100) | Recording document number |
| isVerified | BOOLEAN | Sale verification status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Property sold |
| Many-to-One | companies | buyerCompanyId | Buyer company |
| Many-to-One | companies | sellerCompanyId | Seller company |
| Many-to-One | contacts | buyerBrokerId | Buyer broker |
| Many-to-One | contacts | sellerBrokerId | Seller broker |
| One-to-Many | sale_comparables | saleId | Sale comparables |

## Market

Geographic market classifications for properties and analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| marketId | INT PRIMARY KEY | Unique market identifier |
| marketKey | VARCHAR(100) UNIQUE | Market slug/identifier |
| marketName | VARCHAR(255) | Market name |
| marketType | VARCHAR(50) | Market type |
| stateId | INT | State reference |
| cbsaId | INT | CBSA reference |
| isActive | BOOLEAN | Market status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | states | stateId | Market state |
| Many-to-One | cbsa | cbsaId | CBSA classification |
| One-to-Many | submarkets | marketId | Market submarkets |
| One-to-Many | addresses | marketId | Market addresses |

## Submarket

Submarket classifications within markets.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| submarketId | INT PRIMARY KEY | Unique submarket identifier |
| submarketKey | VARCHAR(100) UNIQUE | Submarket slug/identifier |
| submarketName | VARCHAR(255) | Submarket name |
| marketId | INT | Parent market |
| isActive | BOOLEAN | Submarket status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | markets | marketId | Parent market |
| One-to-Many | addresses | submarketId | Submarket addresses |

## City

City reference data for addresses and geographic analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| cityId | INT PRIMARY KEY | Unique city identifier |
| cityName | VARCHAR(100) | City name |
| stateId | INT | State reference |
| countyId | INT | County reference |
| population | INT | City population |
| isActive | BOOLEAN | City status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | states | stateId | City state |
| Many-to-One | counties | countyId | City county |
| One-to-Many | addresses | city | City addresses (via name match) |

## State

State/province reference data.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| stateId | INT PRIMARY KEY | Unique state identifier |
| stateName | VARCHAR(100) | Full state name |
| stateCode | VARCHAR(5) | State abbreviation |
| countryCode | VARCHAR(5) | Country code |
| isActive | BOOLEAN | State status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | cities | stateId | State cities |
| One-to-Many | counties | stateId | State counties |
| One-to-Many | markets | stateId | State markets |

## County

County reference data for addresses and tax records.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| countyId | INT PRIMARY KEY | Unique county identifier |
| countyName | VARCHAR(100) | County name |
| stateId | INT | State reference |
| isActive | BOOLEAN | County status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | states | stateId | County state |
| One-to-Many | cities | countyId | County cities |
| One-to-Many | addresses | countyId | County addresses |

## Industry

Industry classification reference table.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| industryId | INT PRIMARY KEY | Unique industry identifier |
| industryName | VARCHAR(255) | Industry name |
| industryDescription | TEXT | Industry description |
| isActive | BOOLEAN | Industry status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | companies | industryTypeId | Company industries |

## Property_Type

Property type classifications (office, retail, industrial, etc.).

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| propertyTypeId | INT PRIMARY KEY | Unique property type identifier |
| propertyTypeName | VARCHAR(100) | Property type name |
| propertyTypeCode | VARCHAR(10) | Property type code |
| description | TEXT | Property type description |
| isActive | BOOLEAN | Property type status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | Hospitality |
| 2 | Industrial |
| 3 | Land |
| 5 | Office |
| 6 | Retail |
| 7 | Flex |
| 8 | Sports & Entertainment |
| 10 | Specialty |
| 11 | Multi-Family |
| 12 | Shopping Center |
| 13 | Health Care |
| 15 | Residential |
| 16 | Homes |
| 31 | Student |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | properties | propertyTypeId | Property type classification |

## Property_Class

Property class classifications (Class A, B, C).

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| propertyClassId | INT PRIMARY KEY | Unique property class identifier |
| className | VARCHAR(50) | Class name (A, B, C) |
| description | TEXT | Class description |
| isActive | BOOLEAN | Class status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | Class A |
| 2 | Class B |
| 3 | Class C |
| 4 | Class D |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | properties | propertyClassId | Property class |

## Space_Use

Space use classifications for different types of space usage.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| spaceUseId | INT PRIMARY KEY | Unique space use identifier |
| spaceUseName | VARCHAR(100) | Space use name |
| description | TEXT | Space use description |
| isActive | BOOLEAN | Space use status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | Office |
| 2 | Warehouse |
| 3 | Manufacturing |
| 4 | Showroom |
| 5 | Retail |
| 6 | Restaurant |
| 7 | Medical |
| 8 | Call Center |
| 9 | R&D |
| 10 | Data Center |
| 11 | Flex Space |
| 12 | Storage |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | spaces | spaceUseId | Space use classification |

## Building_Class

Building class classifications for building quality grades.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| buildingClassId | INT PRIMARY KEY | Unique building class identifier |
| className | VARCHAR(50) | Class name |
| description | TEXT | Class description |
| isActive | BOOLEAN | Class status |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | Class A |
| 2 | Class B |
| 3 | Class C |
| 4 | Trophy |
| 5 | Institutional |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | buildings | buildingClassId | Building class |

## Junction Tables

## Company_Address

Links companies to multiple addresses with address type classification.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| companyId | INT | Company reference |
| addressId | INT | Address reference |
| addressType | VARCHAR(50) | Address type (headquarters, branch, mailing) |
| isPrimary | BOOLEAN | Primary address flag |
| isActive | BOOLEAN | Relationship status |
| startDate | DATE | Relationship start date |
| endDate | DATE | Relationship end date |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | companies | companyId | Associated company |
| Many-to-One | addresses | addressId | Associated address |

## Company_Contact

Links companies to contacts with role classification.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| companyId | INT | Company reference |
| contactId | INT | Contact reference |
| role | VARCHAR(100) | Contact role at company |
| isPrimary | BOOLEAN | Primary contact flag |
| isActive | BOOLEAN | Relationship status |
| startDate | DATE | Role start date |
| endDate | DATE | Role end date |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | companies | companyId | Associated company |
| Many-to-One | contacts | contactId | Associated contact |

## Contact_Phone_Number

Links contacts to phone numbers.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| contactId | INT | Contact reference |
| phoneId | INT | Phone number reference |
| isPrimary | BOOLEAN | Primary phone flag |
| createdAt | TIMESTAMP | Record creation date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | contacts | contactId | Associated contact |
| Many-to-One | phone_numbers | phoneId | Associated phone number |

## Contact_Email_Address

Links contacts to email addresses.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| contactId | INT | Contact reference |
| emailId | INT | Email address reference |
| isPrimary | BOOLEAN | Primary email flag |
| createdAt | TIMESTAMP | Record creation date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | contacts | contactId | Associated contact |
| Many-to-One | email_addresses | emailId | Associated email address |

## SIC_Code

Standard Industrial Classification codes for company classification.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| sicId | INT PRIMARY KEY | Unique SIC identifier |
| sicCode | VARCHAR(10) | SIC code (e.g., "6512") |
| sicDescription | TEXT | Industry description |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | companies | sicId | Company SIC classification |

## NAICS_Code

North American Industry Classification System codes.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| naicsId | INT PRIMARY KEY | Unique NAICS identifier |
| naicsCode | VARCHAR(10) | NAICS code (e.g., "531120") |
| naicsDescription | TEXT | Industry description |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | companies | naicsId | Company NAICS classification |

## CBSA

Core Based Statistical Area reference data.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| cbsaId | INT PRIMARY KEY | Unique CBSA identifier |
| cbsaCode | VARCHAR(10) | CBSA code |
| cbsaName | VARCHAR(255) | CBSA name |
| cbsaType | VARCHAR(50) | Metropolitan/Micropolitan |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | markets | cbsaId | Market CBSA classification |
| One-to-Many | addresses | cbsaId | Address CBSA reference |

## Lease_Comparable

Lease comparable data for market analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| leaseCompId | INT PRIMARY KEY | Unique lease comp identifier |
| leaseDealId | INT | Reference lease deal |
| propertyId | INT | Property reference |
| compType | VARCHAR(50) | Comparable type |
| distance | DECIMAL(5,2) | Distance from subject |
| adjustmentFactor | DECIMAL(5,4) | Market adjustment factor |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | lease_deals | leaseDealId | Reference deal |
| Many-to-One | properties | propertyId | Comparable property |

## Sale_Comparable

Sale comparable data for valuation analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| saleCompId | INT PRIMARY KEY | Unique sale comp identifier |
| saleId | INT | Reference sale transaction |
| propertyId | INT | Property reference |
| compType | VARCHAR(50) | Comparable type |
| distance | DECIMAL(5,2) | Distance from subject |
| adjustmentFactor | DECIMAL(5,4) | Market adjustment factor |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | sale_transactions | saleId | Reference sale |
| Many-to-One | properties | propertyId | Comparable property |

## Property_Assessment

Property tax assessment records.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| assessmentId | INT PRIMARY KEY | Unique assessment identifier |
| propertyId | INT | Property reference |
| assessmentYear | INT | Assessment year |
| assessedTotalValue | DECIMAL(15,2) | Total assessed value |
| assessedLandValue | DECIMAL(15,2) | Land value |
| assessedImprovedValue | DECIMAL(15,2) | Improvement value |
| taxRate | DECIMAL(6,4) | Tax rate percentage |
| annualTaxes | DECIMAL(12,2) | Annual tax amount |
| parcelNumber | VARCHAR(100) | Tax parcel ID |
| assessmentDate | DATE | Assessment date |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Assessed property |

## Demographics

Demographic data for market analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| demographicId | INT PRIMARY KEY | Unique demographic identifier |
| addressId | INT | Location reference |
| radius | DECIMAL(5,2) | Radius in miles |
| population | INT | Total population |
| households | INT | Number of households |
| medianHouseholdIncome | DECIMAL(12,2) | Median HH income |
| averageHouseholdIncome | DECIMAL(12,2) | Average HH income |
| medianAge | DECIMAL(4,1) | Median age |
| collegeEducated | DECIMAL(5,2) | Percentage college educated |
| dataYear | INT | Data year |
| dataSource | VARCHAR(100) | Data source |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | addresses | addressId | Location reference |

## Employment_Data

Employment statistics for market analysis.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| employmentId | INT PRIMARY KEY | Unique employment identifier |
| addressId | INT | Location reference |
| radius | DECIMAL(5,2) | Radius in miles |
| totalEmployment | INT | Total employment |
| unemploymentRate | DECIMAL(5,2) | Unemployment rate percentage |
| laborForce | INT | Total labor force |
| majorEmployers | JSON | JSON array of major employers |
| dataYear | INT | Data year |
| dataSource | VARCHAR(100) | Data source |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | addresses | addressId | Location reference |

## Amenity

Property and building amenities.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| amenityId | INT PRIMARY KEY | Unique amenity identifier |
| amenityName | VARCHAR(100) | Amenity name |
| amenityType | VARCHAR(50) | Amenity category |
| description | TEXT | Amenity description |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Amenity Type

| Label |
|-------|
| Security |
| Parking |
| Transportation |
| Food Service |
| Recreation |
| Technology |
| Building Services |
| Environmental |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-Many | property_amenities | amenityId | Property amenity associations |

## Property_Amenity

Junction table linking properties to amenities.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| propertyId | INT | Property reference |
| amenityId | INT | Amenity reference |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Associated property |
| Many-to-One | amenities | amenityId | Associated amenity |

## Lease_Type

Lease type classifications.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| leaseTypeId | INT PRIMARY KEY | Unique lease type identifier |
| leaseTypeName | VARCHAR(100) | Lease type name |
| description | TEXT | Lease type description |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | New Lease |
| 2 | Renewal |
| 3 | Expansion |
| 4 | Contraction |
| 5 | Assignment |
| 6 | Sublease |
| 7 | Month-to-Month |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | lease_deals | leaseTypeId | Deal lease type |

## User_Role (for Supabase Auth)

User roles and permissions for the application.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| roleId | INT PRIMARY KEY | Unique role identifier |
| roleName | VARCHAR(50) | Role name |
| description | TEXT | Role description |
| permissions | JSON | JSON array of permissions |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values

| ID | Label |
|----|-------|
| 1 | Super Admin |
| 2 | Admin |
| 3 | Broker |
| 4 | Analyst |
| 5 | Viewer |
| 6 | Client |

## User_Profile (extends Supabase auth.users)

Extended user profile information.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| profileId | UUID PRIMARY KEY | Links to auth.users.id |
| firstName | VARCHAR(100) | First name |
| lastName | VARCHAR(100) | Last name |
| companyId | INT | Associated company |
| roleId | INT | User role |
| phone | VARCHAR(50) | Phone number |
| title | VARCHAR(100) | Job title |
| licenseNumber | VARCHAR(100) | Broker license number |
| profilePictureUrl | VARCHAR(500) | Profile picture URL |
| preferences | JSON | User preferences |
| isActive | BOOLEAN | Status flag |
| lastLoginAt | TIMESTAMP | Last login timestamp |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-One | auth.users | profileId | Supabase auth user |
| Many-to-One | companies | companyId | User's company |
| Many-to-One | user_roles | roleId | User role |

## Additional Junction Tables

## Company_Property

Links companies to properties they own or manage.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| companyId | INT | Company reference |
| propertyId | INT | Property reference |
| relationshipType | VARCHAR(50) | Relationship type |
| startDate | DATE | Relationship start |
| endDate | DATE | Relationship end |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |

### Enum Values - Relationship Type

| Label |
|-------|
| Owner |
| Manager |
| Landlord |
| Developer |
| Investor |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | companies | companyId | Associated company |
| Many-to-One | properties | propertyId | Associated property |

## Contact_Deal

Links contacts to transactions they were involved in.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| contactId | INT | Contact reference |
| dealId | INT | Deal reference (lease or sale) |
| dealType | VARCHAR(50) | Deal type |
| role | VARCHAR(50) | Contact role in deal |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |

### Enum Values - Deal Type

| Label |
|-------|
| Lease |
| Sale |

### Enum Values - Contact Role

| Label |
|-------|
| Tenant Broker |
| Landlord Broker |
| Buyer Broker |
| Seller Broker |
| Property Manager |
| Decision Maker |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | contacts | contactId | Associated contact |
| Many-to-One | lease_deals | dealId | Associated lease deal |
| Many-to-One | sale_transactions | dealId | Associated sale transaction |

## Property_Financial

Property financial performance and operating data.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| financialId | INT PRIMARY KEY | Unique financial record identifier |
| propertyId | INT | Property reference |
| financialYear | INT | Financial data year |
| grossIncome | DECIMAL(12,2) | Gross rental income |
| otherIncome | DECIMAL(12,2) | Other income sources |
| effectiveGrossIncome | DECIMAL(12,2) | Effective gross income |
| vacancyLoss | DECIMAL(12,2) | Vacancy and collection loss |
| operatingExpenses | DECIMAL(12,2) | Total operating expenses |
| taxes | DECIMAL(12,2) | Property taxes |
| insurance | DECIMAL(12,2) | Insurance costs |
| maintenance | DECIMAL(12,2) | Maintenance expenses |
| utilities | DECIMAL(12,2) | Utility expenses |
| management | DECIMAL(12,2) | Management fees |
| totalExpenses | DECIMAL(12,2) | Total expenses |
| netOperatingIncome | DECIMAL(12,2) | Net operating income |
| capitalExpenditures | DECIMAL(12,2) | Capital expenditures |
| debtService | DECIMAL(12,2) | Debt service payments |
| cashFlow | DECIMAL(12,2) | Net cash flow |
| capRate | DECIMAL(5,2) | Capitalization rate |
| dataSource | VARCHAR(100) | Financial data source |
| isEstimated | BOOLEAN | Whether data is estimated |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Associated property |

## Market_Analytics

Market performance metrics and trends by geography and property type.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| analyticsId | INT PRIMARY KEY | Unique analytics identifier |
| marketId | INT | Market reference |
| propertyTypeId | INT | Property type reference |
| quarterYear | VARCHAR(10) | Quarter and year (Q1-2024) |
| vacancyRate | DECIMAL(5,2) | Market vacancy rate percentage |
| absorptionSqFt | BIGINT | Net absorption in square feet |
| deliverySqFt | BIGINT | New delivery square footage |
| underConstructionSqFt | BIGINT | Under construction square footage |
| averageRentPsf | DECIMAL(8,2) | Average rent per square foot |
| effectiveRentPsf | DECIMAL(8,2) | Average effective rent per square foot |
| inventorySqFt | BIGINT | Total inventory square footage |
| leasingActivitySqFt | BIGINT | Leasing activity square footage |
| averageTermMonths | INT | Average lease term length |
| averageFreeRent | DECIMAL(4,1) | Average free rent in months |
| tenantImprovementPsf | DECIMAL(6,2) | Average TI allowance per SF |
| averageTimeOnMarket | INT | Average time on market in days |
| leasingProbability | DECIMAL(5,2) | 6-month leasing probability |
| dataSource | VARCHAR(100) | Analytics data source |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | markets | marketId | Market reference |
| Many-to-One | property_types | propertyTypeId | Property type reference |

## Construction_Project

Construction pipeline and development projects.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| constructionId | INT PRIMARY KEY | Unique construction identifier |
| propertyId | INT | Property reference |
| projectName | VARCHAR(255) | Construction project name |
| projectType | VARCHAR(50) | Project type |
| constructionStatus | VARCHAR(50) | Construction status |
| developerCompanyId | INT | Developer company |
| architectCompanyId | INT | Architect company |
| contractorCompanyId | INT | General contractor |
| plannedSqFt | INT | Planned square footage |
| estimatedCost | DECIMAL(15,2) | Estimated construction cost |
| groundBreakingDate | DATE | Construction start date |
| estimatedCompletionDate | DATE | Estimated completion date |
| actualCompletionDate | DATE | Actual completion date |
| percentComplete | DECIMAL(5,2) | Construction progress percentage |
| permitNumber | VARCHAR(100) | Building permit number |
| permitDate | DATE | Permit issue date |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Project Type

| Label |
|-------|
| New Construction |
| Renovation |
| Expansion |
| Demolition |
| Infrastructure |

### Enum Values - Construction Status

| Label |
|-------|
| Planned |
| Approved |
| Under Construction |
| Completed |
| On Hold |
| Cancelled |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Construction property |
| Many-to-One | companies | developerCompanyId | Developer |
| Many-to-One | companies | architectCompanyId | Architect |
| Many-to-One | companies | contractorCompanyId | General contractor |

## Tenant_Roster

Current and historical tenant information for properties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| tenantRosterId | INT PRIMARY KEY | Unique tenant roster identifier |
| propertyId | INT | Property reference |
| spaceId | INT | Space reference |
| tenantCompanyId | INT | Tenant company |
| suite | VARCHAR(50) | Suite/unit number |
| occupiedSqFt | INT | Occupied square footage |
| leaseExpirationDate | DATE | Lease expiration date |
| monthlyRent | DECIMAL(10,2) | Monthly rent amount |
| rentPsf | DECIMAL(8,2) | Rent per square foot |
| leaseStartDate | DATE | Lease start date |
| moveInDate | DATE | Tenant move-in date |
| moveOutDate | DATE | Tenant move-out date |
| isAnchorTenant | BOOLEAN | Anchor tenant status |
| tenantCategory | VARCHAR(100) | Tenant business category |
| occupancyStatus | VARCHAR(50) | Current occupancy status |
| expansionPotential | VARCHAR(50) | Expansion likelihood |
| renewalProbability | DECIMAL(5,2) | Renewal probability percentage |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Occupancy Status

| Label |
|-------|
| Current |
| Vacated |
| Future |
| Month-to-Month |
| Holdover |

### Enum Values - Expansion Potential

| Label |
|-------|
| High |
| Medium |
| Low |
| Contracting |
| Unknown |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Property reference |
| Many-to-One | spaces | spaceId | Space reference |
| Many-to-One | companies | tenantCompanyId | Tenant company |

## Broker_Performance

Broker deal activity and performance metrics.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| performanceId | INT PRIMARY KEY | Unique performance identifier |
| brokerId | INT | Broker contact reference |
| companyId | INT | Broker company reference |
| performanceYear | INT | Performance year |
| totalDeals | INT | Total deals closed |
| totalVolumeSqFt | BIGINT | Total square footage transacted |
| totalVolumeValue | DECIMAL(15,2) | Total transaction value |
| averageDealSize | DECIMAL(12,2) | Average deal size |
| leaseDeals | INT | Number of lease deals |
| saleDeals | INT | Number of sale deals |
| tenantRepDeals | INT | Tenant representation deals |
| landlordRepDeals | INT | Landlord representation deals |
| averageDaysToLease | INT | Average days to lease |
| marketShare | DECIMAL(5,2) | Market share percentage |
| commissionEarned | DECIMAL(12,2) | Total commission earned |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | contacts | brokerId | Broker contact |
| Many-to-One | companies | companyId | Broker company |

## Property_Document

Documents and media associated with properties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| documentId | INT PRIMARY KEY | Unique document identifier |
| propertyId | INT | Property reference |
| documentName | VARCHAR(255) | Document name |
| documentType | VARCHAR(50) | Document type |
| fileName | VARCHAR(255) | Original file name |
| fileUrl | VARCHAR(500) | File storage URL |
| fileSize | BIGINT | File size in bytes |
| mimeType | VARCHAR(100) | File MIME type |
| uploadedBy | UUID | User who uploaded |
| description | TEXT | Document description |
| isPublic | BOOLEAN | Public visibility |
| isActive | BOOLEAN | Status flag |
| uploadedAt | TIMESTAMP | Upload timestamp |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Document Type

| Label |
|-------|
| Floorplan |
| Photo |
| Marketing Brochure |
| Lease |
| Survey |
| Environmental Report |
| Financial Statement |
| Property Report |
| Site Map |
| Aerial Photo |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Associated property |
| Many-to-One | user_profile | uploadedBy | User who uploaded |

## Saved_Search

User saved searches and alerts.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| searchId | INT PRIMARY KEY | Unique search identifier |
| userId | UUID | User reference |
| searchName | VARCHAR(255) | Search name |
| searchType | VARCHAR(50) | Search type |
| criteria | JSON | Search criteria object |
| alertEnabled | BOOLEAN | Email alert status |
| alertFrequency | VARCHAR(50) | Alert frequency |
| lastRunAt | TIMESTAMP | Last search run |
| resultCount | INT | Last result count |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Search Type

| Label |
|-------|
| Property Search |
| Lease Deals |
| Sale Comps |
| For Lease |
| For Sale |
| Companies |
| Contacts |

### Enum Values - Alert Frequency

| Label |
|-------|
| Immediate |
| Daily |
| Weekly |
| Monthly |
| Never |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | user_profile | userId | Search owner |

## Zoning

Zoning classifications for properties and land.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| zoningId | INT PRIMARY KEY | Unique zoning identifier |
| zoningCode | VARCHAR(50) | Zoning code |
| zoningDescription | VARCHAR(255) | Zoning description |
| zoningType | VARCHAR(50) | Zoning type category |
| allowedUses | JSON | JSON array of allowed uses |
| maxFAR | DECIMAL(4,2) | Maximum floor area ratio |
| maxHeight | INT | Maximum building height |
| maxDensity | DECIMAL(6,2) | Maximum density allowed |
| jurisdictionId | INT | Jurisdiction reference |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Zoning Type

| Label |
|-------|
| Commercial |
| Industrial |
| Residential |
| Mixed Use |
| Agricultural |
| Institutional |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| One-to-Many | properties | zoningId | Property zoning |

## Property_Ownership_History

Historical ownership records for properties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| ownershipId | INT PRIMARY KEY | Unique ownership identifier |
| propertyId | INT | Property reference |
| ownerCompanyId | INT | Owner company |
| ownershipType | VARCHAR(50) | Type of ownership |
| acquisitionDate | DATE | Acquisition date |
| dispositionDate | DATE | Disposition date |
| acquisitionPrice | DECIMAL(15,2) | Purchase price |
| dispositionPrice | DECIMAL(15,2) | Sale price |
| ownershipPercentage | DECIMAL(5,2) | Ownership percentage |
| mortgageAmount | DECIMAL(15,2) | Mortgage amount |
| lenderCompanyId | INT | Lender company |
| isCurrentOwner | BOOLEAN | Current ownership flag |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Ownership Type

| Label |
|-------|
| Fee Simple |
| Leasehold |
| Joint Venture |
| Partnership |
| Trust |
| Government |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Property reference |
| Many-to-One | companies | ownerCompanyId | Owner company |
| Many-to-One | companies | lenderCompanyId | Lender company |

## Rent_Roll

Detailed rent roll data for properties.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| rentRollId | INT PRIMARY KEY | Unique rent roll identifier |
| propertyId | INT | Property reference |
| tenantCompanyId | INT | Tenant company |
| suite | VARCHAR(50) | Suite/unit |
| leasedSqFt | INT | Leased square footage |
| monthlyRent | DECIMAL(10,2) | Monthly base rent |
| additionalRent | DECIMAL(10,2) | Additional rent/CAM |
| totalMonthlyRent | DECIMAL(10,2) | Total monthly rent |
| rentPsf | DECIMAL(8,2) | Rent per square foot |
| leaseStartDate | DATE | Lease start date |
| leaseExpirationDate | DATE | Lease expiration date |
| renewalOptions | JSON | Renewal option details |
| escalationRate | DECIMAL(5,2) | Annual escalation rate |
| nextEscalationDate | DATE | Next escalation date |
| securityDeposit | DECIMAL(10,2) | Security deposit amount |
| percentageRent | DECIMAL(5,2) | Percentage rent rate |
| salesBreakpoint | DECIMAL(12,2) | Sales breakpoint for % rent |
| isTripleNet | BOOLEAN | Triple net lease flag |
| asOfDate | DATE | Rent roll as of date |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Property reference |
| Many-to-One | companies | tenantCompanyId | Tenant company |

## Land_Info

Detailed land information for properties and development sites.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| landId | INT PRIMARY KEY | Unique land identifier |
| propertyId | INT | Property reference |
| landType | VARCHAR(50) | Land type classification |
| locationType | VARCHAR(50) | Location type |
| zoningId | INT | Zoning reference |
| grossAcres | DECIMAL(8,2) | Gross land area in acres |
| netAcres | DECIMAL(8,2) | Net developable area |
| grossSqFt | BIGINT | Gross area in square feet |
| netSqFt | BIGINT | Net area in square feet |
| frontage | DECIMAL(8,2) | Street frontage in feet |
| depth | DECIMAL(8,2) | Lot depth in feet |
| topography | VARCHAR(50) | Topography description |
| soilType | VARCHAR(100) | Soil type |
| floodZone | VARCHAR(20) | FEMA flood zone |
| environmentalIssues | TEXT | Environmental concerns |
| utilities | JSON | Available utilities |
| accessRights | TEXT | Access and easement rights |
| developmentRights | JSON | Development rights and restrictions |
| maxDensity | DECIMAL(6,2) | Maximum allowed density |
| maxFAR | DECIMAL(4,2) | Maximum floor area ratio |
| maxHeight | INT | Maximum building height |
| isCornerLot | BOOLEAN | Corner lot flag |
| isOpportunityZone | BOOLEAN | Opportunity zone designation |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Land Type

| Label |
|-------|
| Vacant Land |
| Improved Land |
| Development Site |
| Redevelopment Site |
| Pad Site |

### Enum Values - Location Type

| Label |
|-------|
| Urban |
| Suburban |
| Rural |
| Highway |
| Downtown |
| Airport |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Associated property |
| Many-to-One | zoning | zoningId | Zoning classification |

## Property_Photo

Property photos and images with metadata.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| photoId | INT PRIMARY KEY | Unique photo identifier |
| propertyId | INT | Property reference |
| photoUrl | VARCHAR(500) | Photo storage URL |
| thumbnailUrl | VARCHAR(500) | Thumbnail URL |
| photoType | VARCHAR(50) | Photo type category |
| caption | TEXT | Photo caption |
| photographer | VARCHAR(255) | Photographer name |
| dateTaken | DATE | Photo date |
| viewType | VARCHAR(100) | View type description |
| isHeroImage | BOOLEAN | Hero/primary image flag |
| sortOrder | INT | Display sort order |
| imageWidth | INT | Image width in pixels |
| imageHeight | INT | Image height in pixels |
| fileSize | BIGINT | File size in bytes |
| isActive | BOOLEAN | Status flag |
| uploadedAt | TIMESTAMP | Upload timestamp |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Photo Type

| Label |
|-------|
| Exterior |
| Interior |
| Aerial |
| Street View |
| Lobby |
| Suite |
| Amenity |
| Parking |
| Signage |
| Floorplan |

### Enum Values - View Type

| Label |
|-------|
| Building Exterior |
| Main Entrance |
| Lobby |
| Typical Floor |
| Executive Suite |
| Conference Room |
| Break Room |
| Parking Area |
| Landscaping |
| Neighborhood |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Associated property |

## Tour_Activity

Property tour and showing activity tracking.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| tourId | INT PRIMARY KEY | Unique tour identifier |
| propertyId | INT | Property reference |
| spaceId | INT | Space reference |
| prospectContactId | INT | Prospect contact |
| brokerContactId | INT | Showing broker |
| tourDate | TIMESTAMP | Tour date and time |
| tourType | VARCHAR(50) | Tour type |
| partySize | INT | Number of attendees |
| feedback | TEXT | Tour feedback notes |
| interestLevel | VARCHAR(50) | Interest level |
| followUpDate | DATE | Scheduled follow-up date |
| nextSteps | TEXT | Next steps notes |
| tourStatus | VARCHAR(50) | Tour status |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Tour Type

| Label |
|-------|
| In-Person |
| Virtual |
| Self-Guided |
| Video Call |
| Drive-By |

### Enum Values - Interest Level

| Label |
|-------|
| Very High |
| High |
| Medium |
| Low |
| No Interest |

### Enum Values - Tour Status

| Label |
|-------|
| Scheduled |
| Completed |
| No Show |
| Cancelled |
| Rescheduled |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | properties | propertyId | Property toured |
| Many-to-One | spaces | spaceId | Space toured |
| Many-to-One | contacts | prospectContactId | Prospect |
| Many-to-One | contacts | brokerContactId | Showing broker |

## Market_Report

Market research reports and publications.

| Field Name | Data Type | Description |
|------------|-----------|-------------|
| reportId | INT PRIMARY KEY | Unique report identifier |
| reportTitle | VARCHAR(255) | Report title |
| reportType | VARCHAR(50) | Report type |
| marketId | INT | Market reference |
| propertyTypeId | INT | Property type reference |
| reportPeriod | VARCHAR(50) | Report period |
| publicationDate | DATE | Publication date |
| authorId | INT | Report author |
| fileUrl | VARCHAR(500) | Report file URL |
| executiveSummary | TEXT | Executive summary |
| keyFindings | JSON | Key findings array |
| methodology | TEXT | Research methodology |
| dataSource | VARCHAR(100) | Data source |
| isPublic | BOOLEAN | Public availability |
| downloadCount | INT | Download count |
| isActive | BOOLEAN | Status flag |
| createdAt | TIMESTAMP | Record creation date |
| updatedAt | TIMESTAMP | Last update date |

### Enum Values - Report Type

| Label |
|-------|
| Quarterly Market Report |
| Annual Market Survey |
| Submarket Analysis |
| Property Type Report |
| Investment Report |
| Development Pipeline |
| Tenant Survey |
| Absorption Analysis |

### Relationships

| Relationship Type | Target Table | Foreign Key | Description |
|-------------------|--------------|-------------|-------------|
| Many-to-One | markets | marketId | Report market |
| Many-to-One | property_types | propertyTypeId | Report property type |
| Many-to-One | contacts | authorId | Report author |