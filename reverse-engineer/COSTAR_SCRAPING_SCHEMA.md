# CoStar Scraping to Supabase Schema
**Final Entity & Field Mapping**

---

## **COSTAR SCRAPED ENTITIES & FIELDS**

### **lease_deals:**
- lease_deal_id
- property_id
- tenant_name
- suite
- area_leased
- rent_per_sf
- effective_rent
- sign_date
- start_date
- expiration_date
- term_months
- lease_type
- free_rent_months
- tenant_improvements
- landlord_broker
- tenant_broker
- time_on_market

### **properties:**
- property_id
- property_name
- address
- city
- state
- zip
- property_type
- total_square_feet
- year_built
- building_class
- owner_name
- management_company

### **contacts:**
- contact_id
- first_name
- last_name
- title
- company_name
- phone
- email
- contact_type

### **companies:**
- company_id
- company_name
- company_type
- industry
- employee_count
- revenue_range
- address
- phone
- website

---

## **SUPABASE SCHEMA WITH RELATIONSHIPS**

```sql
-- Companies first (no dependencies)
CREATE TABLE companies (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  company_name text NOT NULL,
  company_type text,
  industry_type text,
  phone text,
  website text,
  address text,
  scraped_at timestamptz DEFAULT now()
);

-- Properties (references companies)
CREATE TABLE properties (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  costar_property_id integer UNIQUE,
  name text,
  address text NOT NULL,
  city text, 
  state text, 
  zip_code text,
  property_type text,
  total_square_feet integer,
  year_built integer,
  building_class text,
  owner_company_id uuid REFERENCES companies(id),
  management_company_id uuid REFERENCES companies(id),
  scraped_at timestamptz DEFAULT now()
);

-- Contacts (references companies)
CREATE TABLE contacts (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  first_name text,
  last_name text,
  phone text,
  email text,
  title text,
  company_id uuid REFERENCES companies(id),
  contact_type text,
  scraped_at timestamptz DEFAULT now()
);

-- Lease deals (references properties)
CREATE TABLE lease_deals (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  costar_lease_deal_id integer UNIQUE,
  property_id uuid REFERENCES properties(id),
  tenant_name text,
  square_feet integer,
  rent_per_sf numeric(8,2),
  lease_expiration_date date,
  sign_date date,
  term_months integer,
  deal_type text,
  scraped_at timestamptz DEFAULT now()
);
```

---

## **COSTAR ENDPOINTS (Lease Deal Search)**

### **Primary Endpoints:**
1. **`POST /pds/leasedeal/search`**
   - Returns: PropertyIds, LeaseDealIds by location
   
2. **`GET /pds/leaseDeals/{lease_deal_id}`**
   - Maps to: `lease_deals` table (all fields)
   
3. **`GET /pds/leaseDeals/{lease_deal_id}/tenant`**
   - Maps to: `companies.company_name`, `companies.industry_type`
   
4. **`GET /pds/leaseDeals/{lease_deal_id}/contacts`**
   - Maps to: `contacts` table (all fields)

5. **`GET /pds/properties/{property_id}`**
   - Maps to: `properties` table (all fields)

---

## **SCRAPING TO SUPABASE MAPPING**

### **Direct Field Mappings:**
- CoStar `lease_deal_id` → `lease_deals.costar_lease_deal_id`
- CoStar `PropertyId` → `properties.costar_property_id`
- CoStar `tenant.Name` → `companies.company_name`
- CoStar `contacts.Name` → `contacts.first_name + last_name`

### **Relationship Mappings:**
- CoStar `owner` → Create/find company → `properties.owner_company_id`
- CoStar `management_company` → Create/find company → `properties.management_company_id`
- CoStar contact `company_name` → Create/find company → `contacts.company_id`
- CoStar `PropertyId` → Link to property → `lease_deals.property_id`

---

## **SCRAPING WORKFLOW**

### **Phase 1: Lease Deal Search**
1. **Search**: `POST /pds/leasedeal/search` (geographic filters)
2. **Extract**: Get PropertyIds and LeaseDealIds from results
3. **Details**: Loop through each lease deal ID
4. **Store**: Create relationships while inserting data

### **Data Flow:**
```
Lease Deal → Property → Owner Company
              ↓           ↓
           Tenants → Tenant Company
              ↓
          Contacts → Contact Company
```

### **Relationship Benefits:**
- **Portfolio Analysis**: "Show all properties owned by ABC Company"
- **Contact Intelligence**: "Find all contacts at XYZ Management"
- **Deal Tracking**: "Track lease expirations across landlord portfolio"
- **Prospecting**: "Get property managers for all Class A office buildings"

---

## **KEY ADVANTAGES**

✅ **Relationships preserved** - Turn data into intelligence  
✅ **Foreign keys maintained** - Enable complex queries  
✅ **Supabase-optimized** - Real-time updates and joins  
✅ **Broker-focused** - Essential fields only  
✅ **Scalable** - Handle 1000+ brokers, 100K+ contacts  

This schema transforms scraped CoStar data into a production-ready CRM with powerful relationship mapping capabilities.