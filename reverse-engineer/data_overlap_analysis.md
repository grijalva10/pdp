# Data Overlap Analysis

## Major Overlaps Identified:

### 1. Contact Information Duplication
**Batch 1: PropertyContacts_Info** vs **Batch 4: ContactsDetail**
- Both request contact/ownership information
- `PropertyContacts_Info` returns basic contact relationships
- `ContactsDetail` returns detailed contact info with fragments
- **Recommendation**: Keep only `ContactsDetail` (more comprehensive)

### 2. Property Header Information
**Multiple queries request similar property metadata:**
- `propertyDetailHeader` in ContactsDetail
- Basic property info scattered across multiple operations
- **Recommendation**: Consolidate into one comprehensive property info query

### 3. Tenant/Stacking Plan Data
**TenantsDetail query includes both:**
- `tenants_Info` (tenant list)  
- `stackingPlan_Info` (floor plans with tenant data)
- Stacking plan contains overlapping tenant information
- **Recommendation**: Keep combined as is (complementary data)

### 4. Undisclosed Availability
**ForLease_Info includes:**
- `undisclosedAvailability` data
- This might overlap with space/availability data in other queries
- **Recommendation**: Verify if space data elsewhere covers this

### 5. Property Type/Basic Info
**Multiple operations include:**
- `propertyTypeId`, `countryCode`, `propertyType` fields
- **Recommendation**: Accept minor duplication (fields are small)

## Optimization Opportunities:

### Remove Redundant Operation
**Eliminate `PropertyContacts_Info` from Batch 4** - ContactsDetail provides more comprehensive contact data

### Verify Space/Availability Overlap  
**Check if `undisclosedAvailability` in ForLease_Info duplicates data from:**
- Space_Info
- Building availability data

### Consolidate Property Metadata
**Consider creating one "Property Overview" operation** that includes:
- Basic property details
- Property header info  
- Property type/classification data

## Final Recommendation:
- Remove `PropertyContacts_Info` (saves 1 operation)
- Keep other overlaps (complementary or minimal data size)
- Focus on reducing batch count rather than eliminating small field duplications