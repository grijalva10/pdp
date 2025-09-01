# SIMPLIFIED CRE CRM DATA MODEL
**CoStar Intelligence + Broker Workflow Optimization**

> **Design Philosophy**: Import rich CoStar data, add minimal broker intelligence, deliver maximum CRM value.

## 📋 TABLE OF CONTENTS

1. **[CoStar Imported Entities](#-costar-imported-entities)** - Market intelligence foundation
2. **[Quick Entry Entities](#-quick-entry-entities)** - Mobile field prospecting 
3. **[Broker CRM Entities](#-broker-crm-entities)** - Core workflow management
4. **[Smart Relationship Model](#-smart-relationship-model)** - Data connections
5. **[Value Proposition](#-value-proposition)** - Broker benefits
6. **[Quick Entry Workflow](#-quick-entry-workflow)** - Real-world scenarios

## 🎯 EXECUTIVE SUMMARY

**The Problem**: Brokers need sophisticated CRM capabilities but hate data entry.

**The Solution**: Import comprehensive CoStar data, add minimal broker intelligence fields, deliver enterprise-level insights through smart relationships.

**Key Metrics**:
- **14 CoStar entities** with rich market intelligence
- **3 Quick Entry forms** for field prospecting (mobile-optimized)
- **7 Core CRM entities** for complete transaction management (leasing + sales)
- **Minimal broker input**: ~5-10 fields per day maximum
- **Maximum intelligence**: Complete portfolios, lease/sale alerts, deal pipeline, commission tracking, market reports

---

# 🔵 COSTAR IMPORTED ENTITIES
**Rich market intelligence with minimal broker extensions**

*CoStar provides the data foundation - brokers add relationship intelligence*

## Company (CoStar Import)

NOTE: we need to able to to include vendors lawyers, etc.
**CoStar Fields:**
- company_id
- costar_company_id
- name
- parent_company_id (foreign key)
- address
- phone [many]
- email [many]
- website
- industry
- revenue_range
- employee_count
- credit score
- type (tenant/landlord/broker/investor)
- status

**Broker CRM Extensions:**
- is_client (boolean) ⭐ *Broker fills*
- relationship_status (prospect/client/past_client) ⭐ *Broker fills*
- notes (text) ⭐ *Broker fills*
- primary_contact_id (foreign key) ⭐ *Broker assigns*

---

## Contact (CoStar Import)

**CoStar Fields:**
- contact_id
- costar_contact_id
- name
- first_name
- last_name
- company_id (foreign key)
- title
- phone [many]
- email [many]

**Broker CRM Extensions:**
- last_contact_date ⭐ *Auto-updated*
- next_followup_date ⭐ *Broker sets*
- communication_preference (email/phone/text) ⭐ *Broker fills*
- notes (text) ⭐ *Broker fills*

---

## Property (CoStar Import)

**CoStar Fields:**
- property_id
- costar_property_id
- name
- address
- type (Office/Industrial/Retail/Multi-Family/Hospitality/Healthcare/Flex/Land)
- subtype (detailed classifications)
- submarket_id (foreign key)
- building_class (A/B/C)
- NOTE: WE NEED BUILDING SPECS AND LAND SPECS
- total_square_feet
- year_built
- occupancy_rate
- owner_company_id (foreign key)
- management_company_id (foreign key)

**Office-specific Fields:**
- ceiling_height
- clear_height
- elevator_count
- parking_ratio
- common_areas

**Industrial-specific Fields:**
- loading_docks
- ceiling_height
- power_capacity
- truck_court_depth

**Broker CRM Extensions:**
- property_manager_contact_id (foreign key) ⭐ *Broker assigns*
- notes (text) ⭐ *Broker fills*
- is_marketed_by_us (boolean) ⭐ *Broker sets*

---


NOTE: we should have a list of spaces that are attached to properties and a lease tide to it?
## Space (CoStar Import)

**CoStar Fields:**
- space_id
- costar_space_id
- property_id (foreign key)
- suite_number
- floor
- square_feet
- rent_per_sf
- availability_date
- lease_expiration_date
- tenant_company_id (foreign key)
- occupancy_status (vacant/occupied/available)

**Broker CRM Extensions:**
- notes (text) ⭐ *Broker fills*

---

## Sales Comp (CoStar Import)

**CoStar Fields:**
- sale_id
- costar_sale_id
- property_id (foreign key)
- sale_price
- price_per_sf
- sale_date
- buyer_company_id (foreign key)
- seller_company_id (foreign key)
- buyer_broker_contact_id (foreign key)
- seller_broker_contact_id (foreign key)
- cap_rate
- financing_type

---

## Lease Comp (CoStar Import)

**CoStar Fields:**
- lease_id
- costar_lease_id
- property_id (foreign key)
- space_id (foreign key)
- tenant_company_id (foreign key)
- landlord_company_id (foreign key)
- tenant_broker_contact_id (foreign key)
- landlord_broker_contact_id (foreign key)
- square_feet
- rent_per_sf
- lease_term_months
- lease_start_date
- deal_type (new/renewal/expansion)
- free_rent_months

---

## Market (CoStar Import)

**CoStar Fields:**
- market_id
- costar_market_id
- market_name
- state
- market_type (primary/secondary)
- total_inventory_sf
- vacancy_rate
- average_rent_per_sf
- year_over_year_change

---

## Submarket (CoStar Import)

**CoStar Fields:**
- submarket_id
- costar_submarket_id
- submarket_name
- market_id (foreign key)
- average_rent_per_sf
- vacancy_rate
- total_inventory_sf
- year_over_year_change

---

# 🟡 QUICK ENTRY ENTITIES
**Mobile-optimized for field prospecting**

*Essential fields only - capture opportunities instantly, enhance later*

## Quick Company Entry

**Essential Fields Only:**
- company_id
- name ⭐ *Required*
- phone ⭐ *Broker fills*
- email ⭐ *Broker fills*
- address ⭐ *Broker fills*
- company_type (tenant/landlord/broker/investor) ⭐ *Broker selects*
- is_client (boolean) ⭐ *Broker checks*
- notes (text) ⭐ *Broker fills*
- created_date (auto)
- data_source = "broker_entry"

---

## Quick Contact Entry

**Essential Fields Only:**
- contact_id
- name ⭐ *Required*
- company_id (foreign key) ⭐ *Broker selects/creates*
- title ⭐ *Broker fills*
- phone ⭐ *Required*
- email ⭐ *Broker fills*
- communication_preference (email/phone/text) ⭐ *Broker selects*
- notes (text) ⭐ *Broker fills*
- created_date (auto)
- data_source = "broker_entry"

---

## Quick Property Entry

**Essential Fields Only:**
- property_id
- name ⭐ *Broker fills*
- address ⭐ *Required*
- property_type (Office/Industrial/Retail/Multi-Family/Other) ⭐ *Broker selects*
- total_square_feet ⭐ *Broker estimates*
- owner_company_id (foreign key) ⭐ *Broker selects/creates*
- notes (text) ⭐ *Broker fills*
- created_date (auto)
- data_source = "broker_entry"

---

# 🟢 BROKER CRM ENTITIES
**Core workflow management with intelligent automation**

*Purpose-built for broker daily operations - prospect management to deal closing*

## Search Criteria

**Broker Input Required:**
- criteria_id
- contact_id (foreign key) ⭐ *Broker assigns*
- criteria_type (lease/purchase) ⭐ *Broker selects*
- property_type ⭐ *Broker fills*
- min_square_feet ⭐ *Broker fills*
- max_square_feet ⭐ *Broker fills*
- submarket_preferences (JSON array) ⭐ *Broker selects*
- notes (text) ⭐ *Broker fills*
- is_active (boolean) ⭐ *Broker manages*
- created_date (auto)

**Lease-Specific Fields:**
- max_rent_per_sf ⭐ *Broker fills*
- lease_term_preference ⭐ *Broker fills*
- move_in_timeline ⭐ *Broker fills*

**Purchase-Specific Fields:**
- max_purchase_price ⭐ *Broker fills*
- min_cap_rate ⭐ *Broker fills*
- max_cap_rate ⭐ *Broker fills*
- financing_type_preference (cash/financed/either) ⭐ *Broker selects*
- investment_timeline ⭐ *Broker fills*

---

## Tour

**Broker Input Required:**
- tour_id
- prospect_contact_id (foreign key) ⭐ *Broker assigns*
- broker_contact_id (foreign key) ⭐ *Auto (current user)*
- tour_date ⭐ *Broker sets*
- overall_interest (high/medium/low) ⭐ *Broker rates*
- notes (text) ⭐ *Broker fills*
- next_steps (text) ⭐ *Broker fills*
- followup_date ⭐ *Broker sets*
- status (scheduled/completed/cancelled) ⭐ *Broker manages*
- created_date (auto)

---

## Tour Property

**Broker Input Required:**
- tour_property_id
- tour_id (foreign key)
- property_id (foreign key) ⭐ *Broker selects*
- space_id (foreign key, optional) ⭐ *Broker selects*
- order (1, 2, 3...) ⭐ *Broker sets*
- interest_level (high/medium/low) ⭐ *Broker rates*
- notes (text) ⭐ *Broker fills*
- time_spent_minutes ⭐ *Broker estimates*

---

## Activity

**Broker Input Required:**
- activity_id
- contact_id (foreign key) ⭐ *Broker assigns*
- activity_type (call/meeting/email/task) ⭐ *Broker selects*
- activity_date ⭐ *Broker sets*
- subject ⭐ *Broker fills*
- notes (text) ⭐ *Broker fills*
- followup_required (boolean) ⭐ *Broker checks*
- followup_date ⭐ *Broker sets*
- completed (boolean) ⭐ *Broker manages*
- created_date (auto)

---

## Deal Pipeline

**Broker Input Required:**
- deal_id
- contact_id (foreign key) ⭐ *Broker assigns*
- property_id (foreign key, optional) ⭐ *Broker assigns*
- space_id (foreign key, optional) ⭐ *Broker assigns*
- deal_type (tenant_rep/landlord_rep/buyer_rep/seller_rep) ⭐ *Broker selects*
- stage (prospect/qualified/touring/negotiating/lease_signed) ⭐ *Broker manages*
- probability (0-100%) ⭐ *Broker estimates*
- estimated_commission ⭐ *Broker calculates*
- expected_close_date ⭐ *Broker estimates*
- notes (text) ⭐ *Broker fills*
- is_active (boolean) ⭐ *Broker manages*
- created_date (auto)
- updated_date (auto)

---

## Lease Agreement

**Broker Input Required:**
- lease_id
- deal_id (foreign key) ⭐ *Links to pipeline deal*
- property_id (foreign key) ⭐ *Broker assigns*
- space_id (foreign key) ⭐ *Broker assigns*
- tenant_contact_id (foreign key) ⭐ *Broker assigns*
- landlord_contact_id (foreign key) ⭐ *Broker assigns*
- lease_start_date ⭐ *Broker sets*
- lease_end_date ⭐ *Broker sets*
- lease_term_months ⭐ *Auto-calculated*
- monthly_rent ⭐ *Broker fills*
- rent_per_sf ⭐ *Auto-calculated*
- security_deposit ⭐ *Broker fills*
- lease_type (gross/net/modified_gross) ⭐ *Broker selects*
- escalation_rate ⭐ *Broker fills*
- free_rent_months ⭐ *Broker fills*
- tenant_improvements ⭐ *Broker fills*
- renewal_options (text) ⭐ *Broker fills*
- special_provisions (text) ⭐ *Broker fills*
- commission_amount ⭐ *Broker fills*
- lease_status (draft/executed/expired) ⭐ *Broker manages*
- signed_date ⭐ *Broker sets*
- move_in_date ⭐ *Broker sets*
- created_date (auto)
- updated_date (auto)

---

## Sales Agreement

**Broker Input Required:**
- sale_id
- deal_id (foreign key) ⭐ *Links to pipeline deal*
- property_id (foreign key) ⭐ *Broker assigns*
- buyer_contact_id (foreign key) ⭐ *Broker assigns*
- seller_contact_id (foreign key) ⭐ *Broker assigns*
- sale_price ⭐ *Broker fills*
- price_per_sf ⭐ *Auto-calculated*
- earnest_money ⭐ *Broker fills*
- financing_type (cash/conventional/sba/seller_financing) ⭐ *Broker selects*
- loan_amount ⭐ *Broker fills*
- down_payment ⭐ *Broker fills*
- contingency_period_days ⭐ *Broker fills*
- inspection_period_days ⭐ *Broker fills*
- closing_date ⭐ *Broker sets*
- possession_date ⭐ *Broker sets*
- cap_rate ⭐ *Broker fills*
- special_conditions (text) ⭐ *Broker fills*
- commission_amount ⭐ *Broker fills*
- commission_split ⭐ *Broker fills*
- sale_status (draft/under_contract/closed/cancelled) ⭐ *Broker manages*
- contract_date ⭐ *Broker sets*
- actual_close_date ⭐ *Broker sets*
- created_date (auto)
- updated_date (auto)

---

# 🔗 SMART RELATIONSHIP MODEL

## Core CRM Logic
- **Companies** with `is_client = true` are our clients
- **Client portfolios** = Properties where `owner_company_id` = client company
- **Lease expirations** = Both CoStar spaces AND broker lease agreements approaching expiration
- **Pipeline value** = Sum of active deals by probability
- **Commission tracking** = Lease agreements AND sales agreements with actual commission amounts
- **Transaction history** = Complete record of broker-managed leases and sales
- **Follow-ups needed** = Contacts/Activities with future `followup_date`

## Key Relationships
- **Contact** → **Company** (many-to-one)
- **Contact** → **Search Criteria** (one-to-many)
- **Contact** → **Tours** (one-to-many)
- **Contact** → **Activities** (one-to-many)
- **Contact** → **Deal Pipeline** (one-to-many)
- **Deal Pipeline** → **Lease Agreement** (one-to-one, when deal_type = lease)
- **Deal Pipeline** → **Sales Agreement** (one-to-one, when deal_type = sale)
- **Tour** → **Tour Properties** (one-to-many)
- **Property** → **Spaces** (one-to-many)
- **Property/Space** → **Lease Agreements** (one-to-many)
- **Property** → **Sales Agreements** (one-to-many)
- **Company** → **Properties** (ownership/management)

---

# 💡 VALUE PROPOSITION

**Minimal Input:**
- Check "is client" box
- Rate tour interest (high/medium/low)
- Set follow-up dates
- Quick notes

**Maximum Intelligence:**
- Complete client portfolios (via relationships)
- Lease expiration alerts (CoStar + broker lease agreements)
- Sales transaction history and pipeline tracking
- Market intelligence (via CoStar data)
- Deal pipeline tracking with commission projections
- Complete transaction management (leasing + sales)
- Automated follow-up reminders

**Smart Automation:**
- Match prospects to properties automatically
- Generate lease expiration reports for clients
- Track deal conversion rates
- Identify follow-up opportunities

---

# ⚡ QUICK ENTRY WORKFLOW

## Real-World Broker Scenarios:

**Scenario 1: Networking Event**
- Meet new contact → Quick Contact Entry (name, phone, company)
- If company doesn't exist → Quick Company Entry (name, type)
- Add notes about conversation
- Set follow-up date

**Scenario 2: Property Showing**
- Discover off-market property → Quick Property Entry (address, type, owner)
- Meet property manager → Quick Contact Entry
- Link contact to property owner company

**Scenario 3: Cold Call**
- Find prospect company not in CoStar → Quick Company Entry
- Get contact info → Quick Contact Entry
- Identify their current space → Quick Property Entry (if not in CoStar)

## Key Features:
- **Minimal Required Fields**: Only name/phone for contacts, name for companies, address for properties
- **Smart Linking**: Auto-link contacts to companies, properties to owners
- **Data Source Tracking**: `data_source = "broker_entry"` vs. `"costar_import"`
- **Progressive Enhancement**: Start with basic info, add details over time
- **Mobile Optimized**: Quick entry forms work on phone during site visits

## UI Design Principles:
- **1-Screen Forms**: All required fields visible without scrolling
- **Smart Defaults**: Auto-populate based on context
- **Search-First**: Always search existing records before creating new
- **Bulk Actions**: Select multiple contacts to assign to same company

---

# 🚀 IMPLEMENTATION NOTES

## Data Architecture Decisions:
1. **Unified Primary Keys**: Both CoStar and broker-entered records use same ID space
2. **Data Source Tracking**: `data_source` field distinguishes origin
3. **Progressive Enhancement**: Start minimal, add intelligence over time
4. **Mobile-First**: All broker input optimized for phone/tablet use

## Business Intelligence Queries:
- **Client Portfolio**: `SELECT properties WHERE owner_company_id IN (SELECT company_id FROM companies WHERE is_client = true)`
- **Lease Expirations**: `SELECT spaces WHERE tenant_company_id IN (client_companies) AND lease_expiration_date BETWEEN now() AND now() + 24 months`
- **Hot Prospects**: `SELECT contacts WHERE next_followup_date <= now() AND deal_pipeline.stage IN ('qualified', 'touring')`
- **Tour ROI**: `SELECT tours.overall_interest, deal_pipeline.stage FROM tours JOIN deal_pipeline ON prospect_contact_id`

## Success Metrics:
- **Adoption**: Broker daily usage > 80% within 30 days
- **Efficiency**: Time to enter new contact < 60 seconds  
- **Intelligence**: Automated lease alerts reduce missed renewals by 90%
- **Revenue**: Pipeline visibility increases deal closure rate by 25%

---

*End of Document*