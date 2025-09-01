
# CRE FIELDS


## Company Fields

- company_id
- costar_company_id
- name
- parent_company_id (foreign key)
- company_type (tenant/landlord/broker/investor)
- address
- phone
- email
- website
- industry
- revenue_range
- employee_count
- credit_rating
- primary_contact_id (foreign key)
- relationship_status (prospect/client/competitor)
- contacts
- type
- status

## Contact Fields

- contact_id
- name
- company_id (foreign key)
- title
- phone
- email
- communication_preference (email/phone/text)
- last_contact_date
- relationship_strength (cold/warm/hot)
- deal_authority_level
- linkedin_url
- status


## Property

- property_id
- name
- address
- type (Office/Industrial/Retail/Multi-Family/Hospitality/Healthcare/Flex/Land)
- subtype
  - Office: General Office/Medical Office/Creative Office/Government/Call Center
  - Industrial: Warehouse/Manufacturing/Distribution/Flex/Cold Storage/Data Center
  - Retail: Shopping Center/Strip Center/Freestanding/Department Store/Specialty
  - Multi-Family: Garden/High-Rise/Mid-Rise/Townhome/Student Housing/Senior Housing
  - Hospitality: Hotel/Motel/Resort/Extended Stay
  - Healthcare: Hospital/Medical Office/Clinic/Surgery Center/Skilled Nursing
  - Flex: Office/Warehouse/R&D/Light Manufacturing
  - Land: Developable/Redevelopment/Pad Site/Agricultural
- submarket_id (foreign key)
- building_class (A/B/C)
- total_square_feet
- year_built
- occupancy_rate
- owner_company_id (foreign key)
- management_company_id (foreign key)
- property_manager_contact_id (foreign key)

### Office-specific Fields
- ceiling_height
- elevator_count
- parking_ratio
- common_areas

### Industrial-specific Fields
- loading_docks
- ceiling_height
- power_capacity
- truck_court_depth

## Lease

- lease_id
- property_id (foreign key)
- space_id (foreign key)
- tenant_company_id (foreign key)
- landlord_company_id (foreign key)
- lease_start_date
- lease_end_date
- term
- monthly_rent
- rent_per_sf
- lease_type (gross/net/modified_gross)
- services (utilities/janitorial/maintenance)
- security_deposit
- tenant_improvements
- escalation_rate
- renewal_options
- renewal_probability
- expansion_potential
- contacts
- property
- space

## Space

- space_id
- property_id (foreign key)
- suite_number
- square_feet
- rent_per_sf
- availability_date
- lease_expiration_date
- tenant_name
- occupancy_status (vacant/occupied/available)
- floor
- lease_type (direct/sublease)
- tenant_contact_id (foreign key)

## Listing

- listing_id
- property_id (foreign key)
- space_id (foreign key, optional)
- listing_type (for_lease/for_sale)
- deal_type_id (foreign key)
- price
- price_per_sf
- date_listed
- listing_agent_contact_id (foreign key)
- status (active/pending/leased/sold)
- days_on_market
- marketing_remarks

## Sales Comp

- sale_id
- property_id (foreign key)
- sale_price
- price_per_sf
- sale_date
- buyer_company_id (foreign key)
- seller_company_id (foreign key)
- buyer_contact_id (foreign key)
- seller_contact_id (foreign key)
- buyer_broker_contact_id (foreign key)
- seller_broker_contact_id (foreign key)
- cap_rate
- financing_type
- deal_type_id (foreign key)

## Lease Comp

- lease_id
- property_id (foreign key)
- space_id (foreign key)
- tenant_company_id (foreign key)
- tenant_contact_id (foreign key)
- landlord_company_id (foreign key)
- tenant_broker_contact_id (foreign key)
- landlord_broker_contact_id (foreign key)
- square_feet
- rent_per_sf
- lease_term_months
- lease_start_date
- deal_type (new/renewal/expansion)
- deal_type_id (foreign key)
- free_rent_months

## For Sale

- property_id (foreign key)
- asking_price
- price_per_sf
- cap_rate_min
- cap_rate_max
- days_on_market
- listing_broker_contact_id (foreign key)
- owner_company_id (foreign key)
- status (active/under_contract/sold)
- date_listed
- deal_type_id (foreign key)

## For Lease

- space_id (foreign key)
- property_id (foreign key)
- asking_rent_per_sf
- available_sf
- available_date
- lease_term_options
- listing_broker_contact_id (foreign key)
- owner_company_id (foreign key)
- status (available/showing/leased)
- date_listed
- deal_type_id (foreign key)
- concessions

## Market

- market_id
- market_name
- state
- market_type (primary/secondary)
- total_inventory_sf
- vacancy_rate
- average_rent_per_sf
- year_over_year_change

## Submarket

- submarket_id
- submarket_name
- market_id (foreign key)
- average_rent_per_sf
- vacancy_rate
- total_inventory_sf
- year_over_year_change
- key_properties

## Deal Type

- deal_type_id
- deal_type_name
- category (lease/sale/both)
- commission_structure
- typical_timeline_days
- required_documents
- workflow_stages

### Deal Type Options

**Lease Deals:**
- Tenant Representation
- Landlord Representation
- Lease Renewal
- Lease Expansion
- Subleasing
- Sale-Leaseback

**Sales Deals:**
- Buyer Representation
- Seller Representation (Listing)
- Investment Sale
- Owner-User Sale
- Portfolio Sale
- 1031 Exchange

**Mixed/Other:**
- Development Leasing
- Build-to-Suit
- Land Sale/Development

## Search Criteria

- criteria_id
- contact_id (foreign key)
- property_type
- submarket_preferences (JSON array)
- min_square_feet
- max_square_feet
- min_rent_per_sf
- max_rent_per_sf
- lease_term_preferences
- move_in_timeline
- parking_requirements
- ceiling_height_min
- deal_type_id (foreign key)
- budget_range
- special_requirements (JSON)
- created_date
- last_updated
- is_active

## Tour Activity

- tour_id
- property_id (foreign key)
- space_id (foreign key, optional)
- prospect_contact_id (foreign key)
- showing_broker_contact_id (foreign key)
- tour_date
- tour_type (in_person/virtual/drive_by)
- attendees_count
- feedback_notes
- interest_level (very_high/high/medium/low/no_interest)
- next_steps
- follow_up_date
- tour_status (scheduled/completed/cancelled/no_show)
- deal_probability
- created_date

## Relationships

### Property (Central Hub)
- **One-to-Many**: Property → Spaces
- **One-to-Many**: Property → Lease Comps
- **One-to-Many**: Property → Sales Comps
- **One-to-One**: Property → For Sale (optional)
- **Many-to-One**: Property → Submarket

### Company Relationships
- **One-to-Many**: Company → Contacts
- **Many-to-Many**: Company ↔ Property (ownership, management)
- **One-to-Many**: Company → Spaces (as tenant)

### Contact Relationships
- **Many-to-One**: Contact → Company
- **Many-to-Many**: Contact ↔ Property (various roles)
- **Many-to-Many**: Contact ↔ Space (tenant contacts)
- **Many-to-Many**: Contact ↔ Sales Comps (buyer/seller/broker roles)
- **Many-to-Many**: Contact ↔ Lease Comps (tenant/landlord/broker roles)
- **One-to-Many**: Contact → Search Criteria (prospect requirements)
- **One-to-Many**: Contact → Tour Activity (as prospect)
- **One-to-Many**: Contact → Tour Activity (as showing broker)

### Space Relationships
- **Many-to-One**: Space → Property
- **One-to-One**: Space → For Lease (optional)
- **Many-to-One**: Space → Company (current tenant)
- **Many-to-One**: Space → Contact (tenant contact)

### Market Hierarchy
- **One-to-Many**: Market → Submarket
- **One-to-Many**: Submarket → Property

### Deal Type Relationships
- **One-to-Many**: Deal Type → Listings
- **One-to-Many**: Deal Type → Sales Comps
- **One-to-Many**: Deal Type → Lease Comps
- **One-to-Many**: Deal Type → For Sale listings
- **One-to-Many**: Deal Type → For Lease listings
- **One-to-Many**: Deal Type → Search Criteria

### Property & Space Activity
- **One-to-Many**: Property → Tour Activity
- **One-to-Many**: Space → Tour Activity (optional)

### Key Contact Roles by Entity

**Property Contacts:**
- Owner Contact
- Property Manager
- Leasing Agent
- Listing Broker

**Company Contacts:**
- CEO/President
- CFO
- Facilities Manager
- Broker Representative

**Space Contacts:**
- Tenant Contact
- Tenant Broker
- Operations Manager

**Sales Comp Contacts:**
- Buyer Contact
- Seller Contact
- Buyer Broker
- Seller Broker

**Lease Comp Contacts:**
- Tenant Contact
- Landlord Contact
- Tenant Broker
- Landlord Broker

