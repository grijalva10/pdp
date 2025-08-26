# FlowAI Data Model - Complete Schema
## AI Agent Brokerage Platform - Comprehensive CoStar Intelligence

### System Philosophy
FlowAI revolutionizes commercial real estate brokerage by deploying AI agents as virtual team members who work 24/7 to identify predictive opportunities, nurture relationships, and generate revenue. Using comprehensive CoStar intelligence extracted via authenticated PyDoll sessions, AI agents systematically execute 22 specialized workflows to create deals 6-24 months before they hit the market.

### Technology Stack
- **Database**: Supabase (PostgreSQL)
- **Frontend**: Next.js + React + shadcn/ui
- **Template**: MakerKit.dev SaaS boilerplate
- **Authentication**: Supabase Auth + Row Level Security
- **Real-time**: Supabase subscriptions for live alerts
- **Email**: Resend for transactional emails and campaigns
- **SMS**: Twilio for text messaging and alerts
- **Voice**: Twilio for call tracking and automation

### Architecture Overview
```
CoStar Data (QR Auth) → PyDoll Extraction → JSON Normalization → Supabase
                                                                    ↓
                          AI Python Server ←→ Complete CoStar Intelligence
                                  ↓
                          AI Opportunities → FlowAI App → Broker Workflows
```

---

## Four-Layer Schema Architecture

### **Layer 1: Raw Extracted Data (Admin Team Only)**
Complete CoStar intelligence extracted via PyDoll automation - 15+ data sources covering all aspects of commercial real estate.

### **Layer 2: AI Intelligence (All Teams)**
AI agents analyze CoStar data to identify opportunities and execute specialized workflows.

### **Layer 3: Broker Workflow (All Teams)**  
Lead pipeline, deal management, and communication automation for all SaaS users.

### **Layer 4: Standard CRM (All Teams)**
Traditional CRM functionality available to all teams.

---

## Layer 1: Complete CoStar Data Intelligence Tables

### **extracted_properties**
Core property data from Property Search + Building_Info GraphQL.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | FlowAI property identifier |
| costar_property_id | integer UNIQUE NOT NULL | CoStar propertyId |
| extraction_session_id | varchar(100) NOT NULL | Extraction session reference |
| extraction_date | date NOT NULL | When data was extracted |
| created_by | uuid NOT NULL | User who extracted |
| property_name | varchar(255) | Property name |
| building_address | varchar(500) | One-line formatted address |
| city | varchar(100) | City name |
| state_code | varchar(5) | State abbreviation |
| postal_code | varchar(20) | ZIP code |
| county | varchar(100) | County name |
| latitude | decimal(10,8) | Latitude coordinate |
| longitude | decimal(11,8) | Longitude coordinate |
| market_id | integer | CoStar market ID |
| submarket | varchar(255) | Submarket name |
| submarket_cluster | varchar(255) | Submarket cluster |
| property_type_id | integer NOT NULL | CoStar property type ID |
| property_type | varchar(50) | Property type name |
| building_class | varchar(20) | Building class (A, B, C, Trophy) |
| total_building_sf | integer | Total square footage |
| year_built | integer | Construction year |
| year_renovated | integer | Most recent renovation |
| stories | integer | Number of floors |
| elevators | integer | Number of elevators |
| ceiling_height | varchar(50) | Ceiling height |
| floor_load | varchar(50) | Floor load capacity |
| column_spacing | varchar(50) | Column spacing |
| parking_ratio | decimal(6,2) | Parking per 1000 SF |
| parking_spaces | integer | Total parking spaces |
| parking_type | varchar(100) | Parking configuration |
| percent_leased | decimal(5,2) | Current occupancy % |
| estimated_rent | decimal(8,2) | Market rent estimate |
| building_description | text | Property description |
| amenities | jsonb | Property amenities array |
| utilities | jsonb | Utility details |
| hvac_system | varchar(100) | HVAC description |
| power_details | varchar(100) | Electrical specifications |
| fiber_available | boolean | Fiber connectivity |
| zoning | varchar(100) | Zoning classification |
| lot_size_acres | decimal(10,2) | Lot size in acres |
| walk_score | integer | Walk score (0-100) |
| transit_score | integer | Transit score (0-100) |
| opportunity_zone | boolean | Opportunity zone designation |
| corner_lot | boolean | Corner lot flag |
| owner_occupied | boolean | Owner occupied flag |
| construction_type | varchar(100) | Construction materials |
| sprinkler_system | boolean | Sprinkler system present |
| dock_doors | integer | Number of dock doors |
| drive_in_doors | integer | Drive-in door count |
| clear_height | varchar(50) | Clear height for industrial |
| rail_access | boolean | Rail access available |
| crane_capacity | varchar(50) | Crane specifications |
| truck_court_sf | integer | Truck court area |
| building_efficiency | decimal(5,2) | Rentable/gross ratio |
| energy_rating | varchar(50) | Energy efficiency rating |
| leed_certification | varchar(50) | LEED rating |
| last_sale_date | date | Most recent sale |
| last_sale_price | decimal(15,2) | Recent sale price |
| last_sale_cap_rate | decimal(5,2) | Recent sale cap rate |
| assessed_value | decimal(15,2) | Tax assessed value |
| property_taxes_annual | decimal(12,2) | Annual property taxes |
| operating_expenses | decimal(12,2) | Operating expenses |
| net_operating_income | decimal(12,2) | Current NOI |
| building_details | jsonb | Complete building specifications |
| renovation_history | jsonb | Historical renovations |
| construction_events | jsonb | Construction timeline |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_property_type CHECK (property_type_id IN (1,2,3,5,6,7,8,10,11,12,13,15,16,31))
CONSTRAINT valid_building_class CHECK (building_class IN ('A','B','C','D','Trophy','Institutional'))
CONSTRAINT valid_occupancy CHECK (percent_leased >= 0 AND percent_leased <= 1)
```

---

### **extracted_tenant_roster**
Current tenant data from Tenants_Info GraphQL + tenantList endpoints.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | FlowAI tenant record ID |
| costar_tenant_id | integer NOT NULL | CoStar tenantId |
| costar_property_id | integer NOT NULL | Property reference |
| costar_space_id | integer | Space reference |
| extraction_session_id | varchar(100) NOT NULL | Session reference |
| extraction_date | date NOT NULL | When data was extracted |
| created_by | uuid NOT NULL | User who extracted |
| tenant_name | varchar(255) NOT NULL | Tenant company name |
| tenant_key | varchar(100) | CoStar tenant key |
| suite | varchar(50) | Suite/unit occupied |
| floor | varchar(20) | Floor designation |
| area_occupied_sf | integer | Square footage occupied |
| lease_expiration_date | date | CRITICAL - lease expiration |
| lease_start_date | date | Lease commencement |
| move_in_date | date | Tenant move-in |
| move_out_date | date | Tenant move-out |
| monthly_rent | decimal(12,2) | Monthly rent amount |
| rent_per_sf_annual | decimal(8,2) | Annual rent per SF |
| annual_rent_total | decimal(12,2) | Total annual rent |
| escalation_rate | decimal(5,2) | Annual escalation % |
| escalation_schedule | jsonb | Escalation details |
| free_rent_months | integer | Free rent period |
| is_anchor_tenant | boolean NOT NULL | Anchor tenant flag |
| tenant_category | varchar(100) | Business category |
| tenant_industry | varchar(255) | Industry classification |
| occupancy_status | varchar(50) | Current, Future, Vacated, Month-to-Month |
| expansion_potential | varchar(50) | High, Medium, Low, Contracting |
| renewal_probability | decimal(5,2) | Renewal likelihood % |
| lease_type | varchar(50) | Direct, sublease, assignment |
| service_type | varchar(50) | NNN, Gross, Modified Gross |
| security_deposit | decimal(12,2) | Deposit amount |
| tenant_improvements | decimal(12,2) | TI allowance |
| percentage_rent | decimal(5,2) | Percentage rent rate |
| sales_breakpoint | decimal(12,2) | Sales breakpoint for % rent |
| renewal_options | jsonb | Available renewal terms |
| lease_terms | jsonb | Key lease provisions |
| tenant_contact_info | jsonb | Decision maker contacts |
| space_use_type | varchar(100) | How space is utilized |
| parking_spaces | integer | Dedicated parking |
| exclusive_use_areas | jsonb | Exclusive use rights |
| subletting_rights | jsonb | Subletting permissions |
| assignment_rights | jsonb | Assignment restrictions |
| co_tenancy_requirements | jsonb | Co-tenancy clauses |
| is_triple_net | boolean | Triple net lease flag |
| cam_charges | decimal(8,2) | CAM charges per SF |
| as_of_date | date | Data as of date |
| data_source | varchar(100) | Data source type |
| is_verified | boolean DEFAULT false | Data verification status |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_occupancy_status CHECK (occupancy_status IN ('Current','Vacated','Future','Month-to-Month','Holdover'))
CONSTRAINT valid_expansion CHECK (expansion_potential IN ('High','Medium','Low','Contracting','Unknown'))
CONSTRAINT valid_renewal_prob CHECK (renewal_probability >= 0 AND renewal_probability <= 1)
```

---

### **extracted_spaces** 
Space-level data from Space_Info GraphQL + ForLease searches.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | FlowAI space identifier |
| costar_space_for_lease_id | integer UNIQUE | CoStar spaceForLeaseId |
| costar_property_id | integer NOT NULL | Parent property |
| extraction_session_id | varchar(100) NOT NULL | Session reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| suite | varchar(50) | Suite/unit number |
| floor | varchar(20) | Floor designation |
| space_sf_available | integer | Available square footage |
| space_sf_total | integer | Total space size |
| space_use_id | integer | CoStar space use ID |
| space_use | varchar(100) | Space use type |
| occupancy_status | varchar(50) | Vacant, Occupied, Available |
| lease_type | varchar(50) | Direct, sublease |
| rent_per_sf_asking | decimal(8,2) | Asking rent per SF |
| rent_per_sf_effective | decimal(8,2) | Effective rent per SF |
| rent_display_format | varchar(100) | How rent is displayed |
| service_type | varchar(50) | NNN, Gross, Modified Gross |
| additional_rent | decimal(8,2) | CAM/NNN charges |
| lease_terms_available | jsonb | Available lease term options |
| available_date | date | When space becomes available |
| buildout_status | varchar(100) | Vanilla/Warm/Cold Shell, Built Out |
| space_condition | varchar(50) | Excellent, Good, Average, Fair, Poor |
| improvements_needed | text | Required improvements |
| space_notes | text | Additional space information |
| listing_duration_days | integer | Days on market |
| listing_broker_name | varchar(255) | Listing broker |
| listing_company_name | varchar(255) | Listing company |
| listing_broker_contact | jsonb | Broker contact details |
| space_features | jsonb | Space-specific features |
| ceiling_height | varchar(50) | Space ceiling height |
| windows | varchar(100) | Window configuration |
| natural_light | varchar(50) | Light quality |
| floor_plan_url | varchar(500) | Floor plan image |
| space_photos | jsonb | Space photos array |
| virtual_tour_url | varchar(500) | Virtual tour link |
| showing_instructions | text | Tour instructions |
| key_contact | varchar(255) | Primary showing contact |
| tenant_improvement_allowance | decimal(8,2) | TI allowance per SF |
| free_rent_offered | integer | Free rent months |
| lease_incentives | jsonb | Additional incentives |
| space_efficiency | decimal(5,2) | Usable/rentable ratio |
| parking_included | integer | Included parking spaces |
| signage_rights | text | Signage opportunities |
| expansion_options | text | Future expansion potential |
| subletting_allowed | boolean | Subletting permitted |
| is_divisible | boolean | Space can be divided |
| minimum_lease_term | integer | Minimum term months |
| maximum_lease_term | integer | Maximum term months |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_financial_data**
Enhanced financial data from CMBSFinancials_Loans_Info GraphQL with account-level detail.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Financial record ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_session_id | varchar(100) NOT NULL | Session reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| statement_year | integer NOT NULL | Financial data year |
| statement_end_date | date | Statement period end |
| data_source | varchar(100) | CMBS, Owner, Estimate |
| loan_id | varchar(100) | Specific loan ID |
| loan_origination_date | date | Loan origination |
| financial_type | varchar(50) | Actual, Budget, Market |
| gross_rental_income | decimal(12,2) | Total rental income |
| gross_rental_income_psf | decimal(8,2) | Rental income per SF |
| other_income | decimal(12,2) | Additional income |
| other_income_psf | decimal(8,2) | Other income per SF |
| effective_gross_income | decimal(12,2) | EGI total |
| effective_gross_income_psf | decimal(8,2) | EGI per SF |
| vacancy_loss | decimal(12,2) | Vacancy allowance |
| vacancy_loss_psf | decimal(8,2) | Vacancy loss per SF |
| vacancy_rate | decimal(5,2) | Physical vacancy % |
| economic_vacancy_rate | decimal(5,2) | Economic vacancy % |
| operating_expenses_total | decimal(12,2) | Total operating expenses |
| operating_expenses_psf | decimal(8,2) | OpEx per SF |
| property_taxes | decimal(12,2) | Property tax expense |
| property_taxes_psf | decimal(8,2) | Taxes per SF |
| insurance | decimal(12,2) | Insurance expense |
| insurance_psf | decimal(8,2) | Insurance per SF |
| utilities | decimal(12,2) | Utility expenses |
| utilities_psf | decimal(8,2) | Utilities per SF |
| maintenance_repairs | decimal(12,2) | Maintenance costs |
| maintenance_repairs_psf | decimal(8,2) | Maintenance per SF |
| management_fees | decimal(12,2) | Management expenses |
| management_fees_psf | decimal(8,2) | Management per SF |
| professional_fees | decimal(12,2) | Professional services |
| professional_fees_psf | decimal(8,2) | Professional per SF |
| marketing_leasing | decimal(12,2) | Marketing/leasing costs |
| marketing_leasing_psf | decimal(8,2) | Marketing per SF |
| other_expenses | decimal(12,2) | Other operating expenses |
| other_expenses_psf | decimal(8,2) | Other expenses per SF |
| net_operating_income | decimal(12,2) | NOI total |
| net_operating_income_psf | decimal(8,2) | NOI per SF |
| capital_expenditures | decimal(12,2) | CapEx |
| capital_expenditures_psf | decimal(8,2) | CapEx per SF |
| debt_service | decimal(12,2) | Total debt service |
| debt_service_psf | decimal(8,2) | Debt service per SF |
| net_cash_flow | decimal(12,2) | Cash flow after debt |
| net_cash_flow_psf | decimal(8,2) | Cash flow per SF |
| expense_ratio | decimal(5,2) | Expenses/gross income |
| noi_margin | decimal(5,2) | NOI/gross income |
| debt_service_coverage | decimal(5,2) | NOI/debt service ratio |
| cap_rate_implied | decimal(5,2) | NOI/value |
| cash_on_cash_return | decimal(5,2) | Cash flow/equity |
| expense_growth_rate | decimal(5,2) | YoY expense change |
| noi_growth_rate | decimal(5,2) | YoY NOI growth |
| rent_growth_rate | decimal(5,2) | YoY rent growth |
| occupancy_trend | decimal(5,2) | YoY occupancy change |
| account_breakdown | jsonb | Detailed account-level data |
| market_financial_comparison | jsonb | Market benchmark data |
| financial_health_score | integer | Health indicator (1-10) |
| distress_indicators | jsonb | Financial warning signals |
| cash_flow_stability | decimal(5,2) | Cash flow volatility |
| tenant_credit_quality | varchar(50) | Tenant credit assessment |
| lease_rollover_risk | decimal(5,2) | Rollover concentration |
| market_rent_to_actual | decimal(5,2) | Market positioning |
| is_estimated | boolean DEFAULT false | Estimated vs actual |
| confidence_score | integer | Data confidence (0-100) |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_stacking_plans**
Tenant stacking plans (current and historical) for movement prediction.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Stacking plan record ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| stacking_plan_date | date NOT NULL | As-of date for plan |
| plan_type | varchar(50) | Current, Historical |
| tenant_id | integer | CoStar tenant ID |
| tenant_name | varchar(255) | Tenant name |
| suite | varchar(50) | Suite/unit |
| floor | varchar(20) | Floor |
| space_sf | integer | Space size |
| lease_start_date | date | Lease start |
| lease_end_date | date | Lease end |
| rent_psf | decimal(8,2) | Rent per SF |
| occupancy_type | varchar(50) | Occupied, Vacant, Future |
| space_use | varchar(100) | Space usage |
| tenant_type | varchar(100) | Tenant classification |
| move_in_reason | varchar(100) | Why tenant moved in |
| move_out_reason | varchar(100) | Why tenant left |
| expansion_history | jsonb | Previous space changes |
| renewal_history | jsonb | Renewal patterns |
| tenant_satisfaction | jsonb | Satisfaction indicators |
| space_efficiency | decimal(5,2) | Space utilization |
| growth_trajectory | varchar(50) | Growing, stable, declining |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_demographics**
Demographic data from demographics endpoint for market analysis.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Demographic record ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| radius_miles | decimal(5,2) | Analysis radius |
| data_year | integer | Census data year |
| total_population | integer | Population count |
| households | integer | Number of households |
| average_household_size | decimal(3,2) | Persons per household |
| median_age | decimal(4,1) | Median age |
| median_household_income | decimal(12,2) | Median HH income |
| average_household_income | decimal(12,2) | Average HH income |
| per_capita_income | decimal(12,2) | Per capita income |
| college_educated_percent | decimal(5,2) | College degree % |
| graduate_degree_percent | decimal(5,2) | Graduate degree % |
| professional_occupations | decimal(5,2) | Professional workers % |
| management_occupations | decimal(5,2) | Management workers % |
| unemployment_rate | decimal(5,2) | Unemployment rate |
| labor_force_participation | decimal(5,2) | Labor participation % |
| owner_occupied_percent | decimal(5,2) | Homeownership rate |
| median_home_value | decimal(12,2) | Median home value |
| population_growth_rate | decimal(5,2) | Population growth % |
| income_growth_rate | decimal(5,2) | Income growth % |
| age_distribution | jsonb | Age bracket breakdown |
| income_distribution | jsonb | Income bracket breakdown |
| occupation_mix | jsonb | Occupation categories |
| commute_patterns | jsonb | Transportation to work |
| household_composition | jsonb | Family structure |
| spending_patterns | jsonb | Consumer spending |
| market_attractiveness_score | integer | Location score (1-10) |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_transportation**
Transportation and transit data from Transit_Info GraphQL.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Transportation record ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| walk_score | integer | Walk score (0-100) |
| transit_score | integer | Transit score (0-100) |
| bike_score | integer | Bike score (0-100) |
| airports | jsonb | Airport access details |
| commuter_rail | jsonb | Rail access |
| rail_terminals | jsonb | Rail terminal access |
| seaports | jsonb | Port access |
| subway_access | jsonb | Subway stations |
| bus_routes | jsonb | Bus line access |
| highway_access | jsonb | Major highway proximity |
| traffic_patterns | jsonb | Traffic flow data |
| commute_times | jsonb | Average commute times |
| transportation_costs | jsonb | Transit cost analysis |
| parking_availability | jsonb | Area parking situation |
| pedestrian_friendliness | integer | Walkability (1-10) |
| bicycle_infrastructure | integer | Bike friendliness (1-10) |
| public_transit_quality | integer | Transit quality (1-10) |
| accessibility_score | integer | Overall accessibility (1-10) |
| transportation_trends | jsonb | Usage trend analysis |
| future_transit_projects | jsonb | Planned improvements |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_lease_comparables**
Lease comparable data for market analysis and positioning.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Comparable record ID |
| subject_property_id | integer NOT NULL | Subject property |
| comparable_lease_deal_id | integer NOT NULL | Comparable lease ID |
| comparable_property_id | integer NOT NULL | Comparable property |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| comparable_type | varchar(50) | Direct, Adjusted, Market |
| distance_miles | decimal(5,2) | Distance from subject |
| lease_sign_date | date | Lease execution date |
| lease_start_date | date | Lease commencement |
| lease_expiration_date | date | Lease expiration |
| lease_term_months | integer | Term length |
| leased_sf | integer | Space size |
| rent_psf | decimal(8,2) | Rent per SF |
| effective_rent_psf | decimal(8,2) | Effective rent |
| service_type | varchar(50) | Rent structure |
| escalation_rate | decimal(5,2) | Annual escalation |
| free_rent_months | integer | Free rent period |
| tenant_improvements_psf | decimal(8,2) | TI allowance per SF |
| security_deposit | decimal(12,2) | Security deposit |
| tenant_name | varchar(255) | Tenant company |
| tenant_industry | varchar(255) | Tenant business type |
| space_use | varchar(100) | Space usage |
| floor | varchar(20) | Floor location |
| building_class | varchar(20) | Building class |
| year_built | integer | Construction year |
| building_sf | integer | Building size |
| parking_ratio | decimal(6,2) | Parking per 1000 SF |
| adjustment_factors | jsonb | Market adjustments applied |
| similarity_score | integer | Comparability score (0-100) |
| reliability_score | integer | Data reliability (0-100) |
| market_conditions | jsonb | Market context at signing |
| lease_deal_source | varchar(100) | Data source |
| verification_status | varchar(50) | Verified, Unverified, Estimated |
| broker_involved | varchar(255) | Deal broker |
| deal_circumstances | text | Special circumstances |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_sale_comparables**
Sale comparable data for investment analysis.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Sale comparable ID |
| subject_property_id | integer NOT NULL | Subject property |
| comparable_sale_id | integer NOT NULL | Comparable sale ID |
| comparable_property_id | integer NOT NULL | Sold property |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| comparable_type | varchar(50) | Direct, Adjusted, Market |
| distance_miles | decimal(5,2) | Distance from subject |
| sale_date | date NOT NULL | Closing date |
| recording_date | date | Recording date |
| sale_price | decimal(15,2) | Transaction price |
| price_per_sf | decimal(8,2) | Price per square foot |
| cap_rate | decimal(5,2) | Capitalization rate |
| noi_at_sale | decimal(12,2) | NOI at time of sale |
| gross_income_at_sale | decimal(12,2) | Gross income |
| occupancy_at_sale | decimal(5,2) | Occupancy at sale |
| building_sf | integer | Building size |
| lot_size_acres | decimal(10,2) | Lot size |
| year_built | integer | Construction year |
| building_class | varchar(20) | Building class |
| property_type | varchar(50) | Property type |
| buyer_name | varchar(255) | Buyer entity |
| seller_name | varchar(255) | Seller entity |
| buyer_type | varchar(100) | Buyer classification |
| seller_type | varchar(100) | Seller classification |
| sale_type | varchar(50) | Portfolio, individual, etc. |
| financing_type | varchar(100) | Financing structure |
| cash_transaction | boolean | All-cash deal |
| buyer_broker | varchar(255) | Buyer representative |
| seller_broker | varchar(255) | Seller representative |
| deed_type | varchar(50) | Deed classification |
| document_number | varchar(100) | Recording document |
| adjustment_factors | jsonb | Adjustments applied |
| similarity_score | integer | Comparability (0-100) |
| market_conditions | jsonb | Market context |
| special_circumstances | text | Unique deal factors |
| verification_status | varchar(50) | Data verification |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_market_analytics**
Comprehensive market data from MarketConditions_Info + Analytics APIs.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Market analytics ID |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| market_id | integer NOT NULL | CoStar market ID |
| submarket_id | integer | CoStar submarket ID |
| market_name | varchar(255) | Market name |
| submarket_name | varchar(255) | Submarket name |
| property_type_id | integer NOT NULL | Property type |
| analysis_date | date NOT NULL | Analysis as-of date |
| report_period | varchar(20) | Quarter/Year |
| market_asking_rent | decimal(8,2) | Market asking rent |
| market_asking_rent_yoy | decimal(5,2) | YoY rent change |
| submarket_asking_rent | decimal(8,2) | Submarket asking rent |
| submarket_asking_rent_yoy | decimal(5,2) | YoY submarket change |
| market_effective_rent | decimal(8,2) | Market effective rent |
| submarket_effective_rent | decimal(8,2) | Submarket effective rent |
| market_vacancy_rate | decimal(5,2) | Market vacancy % |
| market_vacancy_yoy | decimal(5,2) | YoY vacancy change |
| submarket_vacancy_rate | decimal(5,2) | Submarket vacancy % |
| submarket_vacancy_yoy | decimal(5,2) | Submarket YoY change |
| absorption_sf_12mo | bigint | 12-month absorption |
| absorption_yoy_change | decimal(5,2) | Absorption YoY change |
| deliveries_sf_12mo | bigint | 12-month deliveries |
| under_construction_sf | bigint | Pipeline construction |
| months_supply | decimal(4,1) | Inventory months |
| leasing_velocity_sf | bigint | Recent leasing activity |
| average_lease_term | integer | Average term months |
| average_time_on_market | integer | Days to lease |
| tenant_improvements_psf | decimal(6,2) | Average TI allowance |
| free_rent_months_avg | decimal(4,1) | Average free rent |
| concession_rate | decimal(5,2) | Market concession level |
| asking_rent_range_low | decimal(8,2) | Rent range low |
| asking_rent_range_high | decimal(8,2) | Rent range high |
| sale_cap_rate_avg | decimal(5,2) | Investment cap rates |
| sale_price_psf_avg | decimal(8,2) | Average sale price |
| sales_volume_12mo | decimal(15,2) | 12-month sales volume |
| sales_volume_yoy | decimal(5,2) | Sales volume change |
| investment_activity | jsonb | Investment transaction data |
| construction_pipeline | jsonb | Development pipeline |
| economic_indicators | jsonb | Local economic data |
| employment_data | jsonb | Job market data |
| demographic_trends | jsonb | Population trends |
| submarket_ranking | integer | Performance rank |
| market_momentum | varchar(50) | Positive, Negative, Stable |
| cycle_position | varchar(50) | Early, Mid, Late, Peak, Trough |
| forecast_metrics | jsonb | Future projections |
| competitive_intensity | integer | Competition level (1-10) |
| barrier_to_entry | integer | Market barriers (1-10) |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_dcf_analysis**
Property DCF analysis from leaseDcfs endpoint.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | DCF analysis ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| analysis_date | date NOT NULL | Analysis as-of date |
| lease_scenario | varchar(100) | Lease scenario analyzed |
| analysis_period_years | integer | DCF period |
| discount_rate | decimal(5,2) | Discount rate used |
| terminal_cap_rate | decimal(5,2) | Exit cap rate |
| current_noi | decimal(12,2) | Current NOI |
| stabilized_noi | decimal(12,2) | Stabilized NOI |
| year_1_noi | decimal(12,2) | Year 1 projected NOI |
| year_5_noi | decimal(12,2) | Year 5 projected NOI |
| year_10_noi | decimal(12,2) | Year 10 projected NOI |
| current_value | decimal(15,2) | Current property value |
| stabilized_value | decimal(15,2) | Stabilized value |
| terminal_value | decimal(15,2) | Terminal value |
| npv | decimal(15,2) | Net present value |
| irr | decimal(5,2) | Internal rate of return |
| cash_flow_projections | jsonb | Annual cash flow forecast |
| lease_rollover_schedule | jsonb | Lease expiration schedule |
| rent_escalation_schedule | jsonb | Rent growth assumptions |
| vacancy_assumptions | jsonb | Vacancy rate assumptions |
| expense_projections | jsonb | Expense growth assumptions |
| capital_expenditure_schedule | jsonb | CapEx projections |
| leasing_cost_assumptions | jsonb | Leasing cost estimates |
| market_rent_growth | decimal(5,2) | Market rent growth assumption |
| expense_growth | decimal(5,2) | Expense growth assumption |
| stabilized_occupancy | decimal(5,2) | Target occupancy |
| lease_up_period_months | integer | Lease-up timeline |
| sensitivity_analysis | jsonb | Key variable sensitivity |
| scenario_analysis | jsonb | Best/worst case scenarios |
| risk_factors | jsonb | Investment risks |
| opportunity_factors | jsonb | Value creation opportunities |
| financing_assumptions | jsonb | Debt structure assumptions |
| equity_requirements | decimal(15,2) | Required equity |
| debt_capacity | decimal(15,2) | Maximum debt |
| loan_to_value | decimal(5,2) | LTV ratio |
| debt_service_coverage_min | decimal(5,2) | Min DSCR requirement |
| investment_attractiveness | integer | Investment score (1-10) |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **extracted_amenities**
Property amenities from Amenities_Info GraphQL.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Amenity record ID |
| costar_property_id | integer NOT NULL | Property reference |
| extraction_date | date NOT NULL | When extracted |
| created_by | uuid NOT NULL | Extracting user |
| amenity_category | varchar(50) | Security, Parking, etc. |
| amenity_name | varchar(100) | Specific amenity |
| amenity_description | text | Amenity details |
| amenity_quality | varchar(50) | Quality assessment |
| amenity_availability | varchar(50) | Always, Sometimes, Limited |
| cost_to_tenant | varchar(100) | Cost structure |
| competitive_advantage | boolean | Unique to property |
| tenant_appeal_score | integer | Appeal rating (1-10) |
| maintenance_requirement | varchar(100) | Maintenance needs |
| upgrade_potential | varchar(100) | Improvement opportunities |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

### **user_deal_involvement**
Track user involvement in historical deals (replaces hardcoded references).

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Involvement record ID |
| user_id | uuid NOT NULL | User reference |
| costar_lease_deal_id | integer | Lease deal reference |
| costar_sale_id | integer | Sale transaction reference |
| involvement_type | varchar(50) NOT NULL | tenant_rep, landlord_rep, buyer_rep, seller_rep |
| commission_earned | decimal(12,2) | Actual commission |
| commission_split | decimal(5,2) | Commission percentage |
| relationship_strength | integer | Client relationship (1-10) |
| deal_satisfaction | integer | Deal satisfaction (1-10) |
| referral_source | varchar(255) | How deal originated |
| deal_notes | text | Deal-specific notes |
| follow_up_opportunities | jsonb | Future opportunities identified |
| client_retention | boolean | Client retained post-deal |
| deal_complexity | varchar(50) | Simple, Moderate, Complex |
| negotiation_duration_days | integer | Time to close |
| obstacles_overcome | jsonb | Deal challenges resolved |
| success_factors | jsonb | What made deal successful |
| lessons_learned | text | Post-deal analysis |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT user_deal_type_check CHECK (
  (costar_lease_deal_id IS NOT NULL AND costar_sale_id IS NULL) OR
  (costar_lease_deal_id IS NULL AND costar_sale_id IS NOT NULL)
)
CONSTRAINT involvement_type_check CHECK (involvement_type IN (
  'tenant_rep', 'landlord_rep', 'buyer_rep', 'seller_rep', 'dual_agency'
))
```

---

## Enhanced AI Agent Intelligence

### **AI Agents with User-Agnostic Analysis**
```sql
-- Remove hardcoded user references
UPDATE ai_agents SET 
  analysis_parameters = jsonb_set(
    analysis_parameters,
    '{user_context}',
    '{"analyze_for_all_users": true, "relationship_scoring": "dynamic"}'
  );

-- Add user-specific opportunity context
ALTER TABLE ai_opportunities ADD COLUMN target_user_id uuid;
ALTER TABLE ai_opportunities ADD COLUMN user_relationship_score integer;
ALTER TABLE ai_opportunities ADD COLUMN user_competitive_advantage jsonb;
```

### **Enhanced Opportunity Intelligence**
```python
def analyze_user_relationship_advantage(opportunity, user_id):
    """Calculate user-specific relationship advantage"""
    
    # Check historical deal involvement
    user_history = get_user_deal_involvement(
        user_id=user_id,
        tenant_name=opportunity['tenant_name'],
        property_id=opportunity['costar_property_id']
    )
    
    # Calculate relationship strength
    relationship_score = calculate_relationship_strength(
        original_broker=user_history.get('was_original_broker'),
        deal_satisfaction=user_history.get('avg_satisfaction'),
        commission_history=user_history.get('total_commissions'),
        last_interaction=user_history.get('last_deal_date'),
        referral_potential=user_history.get('referral_score')
    )
    
    return {
        'relationship_strength': relationship_score,
        'competitive_advantage': relationship_score >= 7,
        'historical_commissions': user_history.get('total_commissions', 0),
        'last_interaction': user_history.get('last_deal_date'),
        'deal_count': user_history.get('deal_count', 0)
    }
```

---

## Critical Database Constraints & Best Practices

### **Foreign Key Constraints**
```sql
-- Ensure referential integrity
ALTER TABLE extracted_tenant_roster 
  ADD CONSTRAINT fk_tenant_property 
  FOREIGN KEY (costar_property_id) REFERENCES extracted_properties(costar_property_id);

ALTER TABLE extracted_spaces
  ADD CONSTRAINT fk_space_property
  FOREIGN KEY (costar_property_id) REFERENCES extracted_properties(costar_property_id);

ALTER TABLE user_deal_involvement
  ADD CONSTRAINT fk_user_involvement
  FOREIGN KEY (user_id) REFERENCES users(id);
```

### **Data Quality Constraints**
```sql
-- Ensure data quality
ALTER TABLE extracted_properties 
  ADD CONSTRAINT valid_sf CHECK (total_building_sf > 0);
  
ALTER TABLE extracted_tenant_roster
  ADD CONSTRAINT valid_lease_dates CHECK (lease_expiration_date > lease_start_date);
  
ALTER TABLE extracted_financial_data
  ADD CONSTRAINT valid_noi CHECK (net_operating_income IS NOT NULL);
```

### **Audit Trail Enhancement**
```sql
-- Add comprehensive audit fields to all tables
ALTER TABLE extracted_properties ADD COLUMN data_lineage jsonb;
ALTER TABLE extracted_properties ADD COLUMN last_verified_at timestamptz;
ALTER TABLE extracted_properties ADD COLUMN data_confidence_score integer DEFAULT 100;

-- Example data lineage
{
  "source_api": "Building_Info GraphQL",
  "extraction_method": "PyDoll automation",  
  "data_freshness_hours": 6,
  "validation_checks_passed": ["required_fields", "data_types", "business_rules"],
  "last_costar_update": "2024-08-25T14:30:00Z"
}
```

---

## Performance Optimization

### **Strategic Indexes for CoStar Workflows**
```sql
-- Lease expiration workflow (most critical)
CREATE INDEX idx_lease_expiration_workflow ON extracted_tenant_roster 
  (lease_expiration_date, is_anchor_tenant, area_occupied_sf DESC) 
  WHERE lease_expiration_date BETWEEN CURRENT_DATE + INTERVAL '12 months' 
    AND CURRENT_DATE + INTERVAL '24 months';

-- Financial distress detection
CREATE INDEX idx_financial_health ON extracted_financial_data 
  (noi_growth_rate, expense_ratio DESC, occupancy_rate) 
  WHERE noi_growth_rate < 0 OR expense_ratio > 0.65 OR occupancy_rate < 0.85;

-- Market timing intelligence  
CREATE INDEX idx_market_timing ON extracted_market_analytics 
  (market_id, property_type_id, analysis_date DESC, market_momentum);

-- User deal history lookups
CREATE INDEX idx_user_deals ON user_deal_involvement 
  (user_id, involvement_type, created_at DESC);

-- CoStar ID reverse lookups
CREATE INDEX idx_costar_property_reverse ON extracted_properties (costar_property_id);
CREATE INDEX idx_costar_tenant_reverse ON extracted_tenant_roster (costar_tenant_id);
```

---

## Layer 2: AI Intelligence Tables

### **ai_agents**
Virtual brokers specializing in workflow execution using CoStar data.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Agent identifier |
| agent_name | varchar(100) NOT NULL | Agent name (e.g., "LeaseBot") |
| workflow_specialty | text NOT NULL | Primary workflow type |
| description | text | Agent capabilities |
| data_sources | jsonb | CoStar tables analyzed |
| target_criteria | jsonb | Opportunity identification rules |
| confidence_thresholds | jsonb | Scoring parameters |
| automation_rules | jsonb | Workflow automation settings |
| performance_targets | jsonb | Success KPIs |
| last_analysis_run | timestamptz | Last execution |
| next_scheduled_run | timestamptz | Next execution |
| opportunities_found_today | integer DEFAULT 0 | Today's count |
| success_rate | decimal(5,2) | Conversion rate |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_success_rate CHECK (success_rate >= 0 AND success_rate <= 1)
```

---

### **ai_opportunities**
AI-identified opportunities using CoStar data analysis.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Opportunity identifier |
| ai_agent_id | uuid NOT NULL REFERENCES ai_agents(id) | Identifying agent |
| workflow_type | text NOT NULL | Workflow category |
| confidence_score | integer NOT NULL | AI confidence (0-100) |
| opportunity_title | varchar(255) NOT NULL | Auto-generated title |
| opportunity_description | text | AI analysis summary |
| costar_property_id | integer | Related CoStar property |
| costar_company_id | integer | Related CoStar company |
| costar_contact_id | integer | Related CoStar contact |
| costar_tenant_id | integer | Related CoStar tenant |
| target_user_id | uuid REFERENCES users(id) | Target user for opportunity |
| revenue_potential | decimal(12,2) | Estimated commission |
| timeline_months | integer | Opportunity timeline |
| probability_score | decimal(5,2) | Success probability |
| key_signals | jsonb | CoStar data triggers |
| market_timing_factors | jsonb | Market conditions |
| recommended_approach | jsonb | Strategy recommendations |
| costar_data_snapshot | jsonb | Relevant CoStar context |
| user_relationship_score | integer | User relationship strength (1-10) |
| user_competitive_advantage | jsonb | User-specific advantages |
| status | text NOT NULL DEFAULT 'identified' | Status |
| approval_required | boolean DEFAULT true | Needs review |
| auto_convert_eligible | boolean DEFAULT false | High confidence flag |
| converted_lead_id | uuid REFERENCES leads(id) | Resulting lead |
| rejection_reason | text | Why rejected |
| identified_date | date NOT NULL DEFAULT CURRENT_DATE | Discovery date |
| expires_at | timestamptz | Opportunity expiration |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_confidence CHECK (confidence_score >= 0 AND confidence_score <= 100)
CONSTRAINT valid_probability CHECK (probability_score >= 0 AND probability_score <= 1)
CONSTRAINT valid_status CHECK (status IN ('identified', 'approved', 'converted', 'rejected'))
```

---

## Layer 3: Enhanced Broker Workflow Tables

### **leads**
Lead management with comprehensive CoStar integration.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Lead identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| title | varchar(255) NOT NULL | Lead title |
| description | text | Lead description |
| status | text NOT NULL DEFAULT 'new' | Lead status |
| priority | text NOT NULL DEFAULT 'medium' | Lead priority |
| source | varchar(100) | How acquired |
| workflow_source | text | Which workflow generated |
| ai_opportunity_id | uuid REFERENCES ai_opportunities(id) | Source AI opportunity |
| ai_confidence_score | integer | Original AI score |
| costar_property_id | integer | Related CoStar property |
| costar_company_id | integer | Related CoStar company |
| costar_contact_id | integer | Related CoStar contact |
| costar_tenant_id | integer | Related CoStar tenant |
| property_id | uuid REFERENCES properties(id) | Auto-created property |
| company_id | uuid REFERENCES companies(id) | Auto-created company |
| contact_id | uuid REFERENCES contacts(id) | Auto-created contact |
| assigned_user_id | uuid REFERENCES users(id) ON DELETE SET NULL | Assigned broker |
| assigned_agent_type | text DEFAULT 'human' | Agent type |
| assigned_ai_agent_id | uuid REFERENCES ai_agents(id) | AI agent |
| revenue_potential | decimal(12,2) | Commission estimate |
| probability | decimal(5,2) | Success probability |
| timeline_months | integer | Expected timeline |
| next_action | text | Required next step |
| next_action_date | date | Action due date |
| last_activity_date | date | Most recent activity |
| communication_status | text | Outreach status |
| relationship_strength | integer | Relationship score (1-10) |
| competitive_intel | jsonb | Competition analysis |
| costar_intelligence | jsonb | CoStar data insights |
| workflow_metadata | jsonb | Workflow-specific data |
| automation_active | boolean DEFAULT true | Auto-nurturing enabled |
| manual_override | boolean DEFAULT false | Human control taken |
| auto_populated_data | jsonb | What was auto-created |
| discovery_date | date DEFAULT CURRENT_DATE | Lead identified |
| qualification_date | date | Lead qualified |
| expected_close_date | date | Projected completion |
| actual_close_date | date | Actual completion |
| won_deal_id | uuid REFERENCES deals(id) | Resulting deal |
| lost_reason | text | Loss reason |
| lessons_learned | text | Post-outcome analysis |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_status CHECK (status IN ('new', 'qualifying', 'nurturing', 'hot', 'won', 'lost'))
CONSTRAINT valid_priority CHECK (priority IN ('low', 'medium', 'high', 'urgent'))
CONSTRAINT valid_probability CHECK (probability >= 0 AND probability <= 1)
CONSTRAINT valid_relationship CHECK (relationship_strength >= 1 AND relationship_strength <= 10)
```

---

## Layer 4: Enhanced CRM Tables with CoStar Integration

### **users**
User profiles with enhanced team and workflow management.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Links to auth.users |
| email | varchar(255) UNIQUE NOT NULL | User email |
| full_name | varchar(255) NOT NULL | Full name |
| team_id | uuid REFERENCES teams(id) ON DELETE SET NULL | Team reference |
| role | text NOT NULL DEFAULT 'broker' | User role |
| user_type | text NOT NULL DEFAULT 'standard_saas' | Account type |
| license_number | varchar(50) | RE license number |
| phone | varchar(20) | Phone number |
| mobile | varchar(20) | Mobile number |
| avatar_url | text | Profile photo |
| specializations | text[] DEFAULT '{}' | Broker specializations |
| territory_focus | jsonb | Geographic focus areas |
| commission_split | decimal(5,2) | Commission percentage |
| target_annual_revenue | decimal(12,2) | Revenue goal |
| workflow_permissions | text[] DEFAULT '{}' | Allowed workflows |
| costar_access_level | text DEFAULT 'none' | CoStar data access |
| calendar_integration | jsonb | Calendar settings |
| notification_preferences | jsonb | Alert preferences |
| dashboard_config | jsonb | Dashboard layout |
| onboarding_status | text DEFAULT 'pending' | Setup progress |
| last_login_at | timestamptz | Last login |
| trial_expires_at | timestamptz | Trial end |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_role CHECK (role IN ('admin', 'broker', 'analyst', 'viewer'))
CONSTRAINT valid_user_type CHECK (user_type IN ('admin_team', 'standard_saas'))
CONSTRAINT valid_costar_access CHECK (costar_access_level IN ('none', 'basic', 'full'))
```

---

### **teams**
Enhanced team structure with subscription and feature management.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Team identifier |
| name | varchar(255) NOT NULL | Team/company name |
| slug | varchar(100) UNIQUE NOT NULL | URL-safe identifier |
| team_type | text NOT NULL DEFAULT 'standard_saas' | Team classification |
| subscription_tier | text DEFAULT 'starter' | Billing tier |
| subscription_status | text DEFAULT 'trial' | Billing status |
| ai_features_enabled | boolean DEFAULT false | AI access |
| costar_data_access | boolean DEFAULT false | Raw CoStar data access |
| max_users | integer DEFAULT 5 | User limit |
| max_properties | integer DEFAULT 1000 | Property limit |
| max_leads | integer DEFAULT 5000 | Lead limit |
| logo_url | text | Team logo |
| company_license | varchar(50) | Company license |
| headquarters_address | jsonb | Main address |
| phone | varchar(20) | Main phone |
| website | text | Company website |
| billing_email | varchar(255) | Billing contact |
| billing_address | jsonb | Billing address |
| team_settings | jsonb | Team preferences |
| feature_flags | jsonb | Enabled features |
| usage_stats | jsonb | Current usage |
| onboarding_status | text DEFAULT 'pending' | Setup progress |
| trial_started_at | timestamptz DEFAULT now() | Trial start |
| trial_expires_at | timestamptz | Trial end |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_team_type CHECK (team_type IN ('admin_team', 'standard_saas'))
CONSTRAINT valid_subscription_tier CHECK (subscription_tier IN ('starter', 'professional', 'enterprise'))
CONSTRAINT valid_subscription_status CHECK (subscription_status IN ('trial', 'active', 'past_due', 'cancelled'))
```

---

### **properties**
Enhanced property management with CoStar intelligence integration.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Property identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_type | varchar(50) DEFAULT 'manual' | How property was created |
| source_costar_property_id | integer | Linked CoStar property |
| source_ai_opportunity_id | uuid REFERENCES ai_opportunities(id) | Source opportunity |
| auto_created_from_ai | boolean DEFAULT false | AI auto-creation flag |
| name | varchar(255) NOT NULL | Property name |
| address | jsonb NOT NULL | Property address |
| property_type | text | Property type |
| property_class | text | Property class |
| total_sf | integer | Square footage |
| year_built | integer | Construction year |
| year_renovated | integer | Renovation year |
| stories | integer | Number of floors |
| parking_spaces | integer | Parking count |
| parking_ratio | decimal(6,2) | Parking per 1000 SF |
| occupancy_rate | decimal(5,2) | Current occupancy |
| market_rent_psf | decimal(8,2) | Market rent estimate |
| owner_company_id | uuid REFERENCES companies(id) | Property owner |
| management_company_id | uuid REFERENCES companies(id) | Property manager |
| listing_status | text | Current status |
| listing_price | decimal(15,2) | List price |
| listing_broker_id | uuid REFERENCES contacts(id) | Listing broker |
| listing_date | date | When listed |
| days_on_market | integer | Marketing time |
| property_description | text | Description |
| amenities | jsonb | Property amenities |
| zoning | varchar(50) | Zoning classification |
| lot_size | decimal(10,2) | Lot size |
| walk_score | integer | Walk score |
| transit_score | integer | Transit score |
| financial_data | jsonb | Basic financial info |
| marketing_remarks | text | Marketing notes |
| showing_instructions | text | Tour instructions |
| photos | jsonb | Property photos |
| documents_folder | varchar(255) | Document location |
| virtual_tour_url | text | Virtual tour link |
| last_activity_date | date | Recent activity |
| tags | text[] DEFAULT '{}' | Property tags |
| notes | text | User notes |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| last_costar_sync | timestamptz | Last CoStar sync |
| costar_data_confidence | integer DEFAULT 0 | Data confidence (0-100) |
| user_modified_fields | jsonb DEFAULT '{}' | Manual modifications |
| sync_conflicts | jsonb DEFAULT '{}' | Data conflicts |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_source_type CHECK (source_type IN ('manual', 'ai_auto_created', 'import', 'api'))
CONSTRAINT valid_listing_status CHECK (listing_status IN ('active', 'pending', 'sold', 'leased', 'withdrawn'))
CONSTRAINT valid_sync_status CHECK (costar_sync_status IN ('none', 'synced', 'outdated', 'conflict', 'manual_only'))
```

---

### **spaces**
Space-level management with CoStar intelligence integration.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Space identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| property_id | uuid NOT NULL REFERENCES properties(id) ON DELETE CASCADE | Parent property |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_costar_space_id | integer | Linked CoStar space |
| auto_created_from_ai | boolean DEFAULT false | AI auto-creation flag |
| suite | varchar(50) | Suite/unit number |
| floor | varchar(20) | Floor designation |
| total_sf | integer | Total square footage |
| available_sf | integer | Available square footage |
| space_use | varchar(100) | Space usage type |
| current_tenant_id | uuid REFERENCES companies(id) | Current tenant |
| occupancy_status | varchar(50) | Current status |
| lease_start_date | date | Current lease start |
| lease_expiration_date | date | Current lease expiration |
| monthly_rent | decimal(12,2) | Monthly rent |
| rent_psf | decimal(8,2) | Rent per SF |
| service_type | varchar(50) | NNN, Gross, etc. |
| lease_type | varchar(50) | Direct, sublease |
| condition | varchar(50) | Space condition |
| buildout_status | varchar(100) | Current buildout |
| ceiling_height | varchar(50) | Ceiling height |
| windows | varchar(100) | Window configuration |
| hvac | varchar(100) | HVAC details |
| electrical | varchar(100) | Electrical specs |
| improvements_needed | text | Required improvements |
| space_features | jsonb | Features and amenities |
| parking_spaces | integer | Dedicated parking |
| storage_included | boolean | Storage space |
| signage_rights | text | Signage opportunities |
| expansion_options | text | Growth potential |
| subletting_allowed | boolean | Subletting rights |
| is_divisible | boolean | Can be subdivided |
| floor_plan_url | text | Floor plan image |
| space_photos | jsonb | Photo URLs |
| virtual_tour_url | text | Virtual tour |
| showing_instructions | text | Tour instructions |
| marketing_notes | text | Marketing remarks |
| last_activity_date | date | Recent activity |
| tags | text[] DEFAULT '{}' | Space tags |
| notes | text | User notes |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| last_costar_sync | timestamptz | Last sync |
| user_modified_fields | jsonb DEFAULT '{}' | Manual changes |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_occupancy_status CHECK (occupancy_status IN ('vacant', 'occupied', 'available', 'pre_leased'))
CONSTRAINT valid_condition CHECK (condition IN ('excellent', 'good', 'average', 'fair', 'poor'))
CONSTRAINT valid_buildout CHECK (buildout_status IN ('vanilla_shell', 'warm_shell', 'cold_shell', 'built_out', 'spec_suite'))
```

---

### **companies**
Enhanced company management with CoStar intelligence.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Company identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_type | varchar(50) DEFAULT 'manual' | Creation method |
| source_costar_company_id | integer | Linked CoStar company |
| source_ai_opportunity_id | uuid REFERENCES ai_opportunities(id) | Source opportunity |
| auto_created_from_ai | boolean DEFAULT false | AI auto-creation |
| name | varchar(255) NOT NULL | Company name |
| dba_name | varchar(255) | DBA name |
| company_type | text | Company classification |
| industry | varchar(100) | Industry |
| website | text | Website |
| linkedin_url | text | LinkedIn company page |
| headquarters_address | jsonb | HQ address |
| mailing_address | jsonb | Mailing address |
| phone | varchar(20) | Main phone |
| email | varchar(255) | Main email |
| employee_count | integer | Employee count |
| employee_trend | varchar(20) | Growth trend |
| annual_revenue | decimal(15,2) | Revenue estimate |
| public_company | boolean DEFAULT false | Public flag |
| ticker_symbol | varchar(10) | Stock ticker |
| parent_company_id | uuid REFERENCES companies(id) | Parent company |
| subsidiaries | jsonb | Subsidiary info |
| key_personnel | jsonb | Important people |
| business_description | text | Company overview |
| specializations | text[] DEFAULT '{}' | Business focus |
| market_areas | text[] DEFAULT '{}' | Geographic markets |
| space_requirements | jsonb | Space needs |
| property_portfolio | jsonb | Properties owned/leased |
| transaction_history | jsonb | Deal history |
| broker_relationships | jsonb | Broker connections |
| decision_making_process | jsonb | How they buy/lease |
| communication_preferences | jsonb | Contact preferences |
| financial_health | integer | Health score (1-10) |
| relationship_strength | integer | Relationship score (1-10) |
| expansion_signals | jsonb | Growth indicators |
| succession_indicators | jsonb | Transition signals |
| last_contact_date | date | Recent contact |
| next_follow_up_date | date | Scheduled follow-up |
| contact_cadence | text | Follow-up frequency |
| recent_news | jsonb | Company news |
| tags | text[] DEFAULT '{}' | Company tags |
| notes | text | User notes |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| last_costar_sync | timestamptz | Last sync |
| user_modified_fields | jsonb DEFAULT '{}' | Manual changes |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_company_type CHECK (company_type IN ('tenant', 'landlord', 'broker', 'investor', 'developer', 'service_provider'))
CONSTRAINT valid_employee_trend CHECK (employee_trend IN ('growing', 'stable', 'declining', 'unknown'))
```

---

### **contacts**  
Enhanced contact management with CoStar relationship intelligence.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Contact identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_type | varchar(50) DEFAULT 'manual' | Creation method |
| source_costar_contact_id | integer | Linked CoStar contact |
| source_ai_opportunity_id | uuid REFERENCES ai_opportunities(id) | Source opportunity |
| auto_created_from_ai | boolean DEFAULT false | AI auto-creation |
| company_id | uuid REFERENCES companies(id) | Associated company |
| first_name | varchar(100) | First name |
| last_name | varchar(100) | Last name |
| full_name | varchar(255) | Complete name |
| title | varchar(100) | Job title |
| department | varchar(100) | Department/division |
| email | varchar(255) | Email address |
| phone | varchar(20) | Phone number |
| mobile | varchar(20) | Mobile number |
| linkedin_url | text | LinkedIn profile |
| address | jsonb | Contact address |
| decision_maker_level | integer | Influence (1-10) |
| relationship_strength | integer | Relationship (1-10) |
| communication_preference | text | Preferred method |
| personality_notes | text | Communication style |
| interests | text[] DEFAULT '{}' | Personal interests |
| background | text | Professional background |
| education | varchar(255) | Education |
| career_history | jsonb | Job progression |
| specializations | text[] DEFAULT '{}' | Expertise areas |
| market_focus | text[] DEFAULT '{}' | Geographic focus |
| transaction_authority | text | Deal authority level |
| budget_authority | decimal(15,2) | Spending authority |
| reporting_structure | jsonb | Management hierarchy |
| key_relationships | jsonb | Professional network |
| deal_involvement | jsonb | Transaction history |
| referral_potential | integer | Referral score (1-10) |
| influence_network | jsonb | Network connections |
| communication_log | jsonb | Interaction history |
| meeting_history | jsonb | Past meetings |
| last_contact_date | date | Recent contact |
| next_follow_up_date | date | Scheduled follow-up |
| contact_cadence | text | Follow-up frequency |
| birthday | date | Birthday |
| anniversary_date | date | Work anniversary |
| spouse_name | varchar(255) | Spouse name |
| children_info | jsonb | Family information |
| hobbies | text[] DEFAULT '{}' | Personal interests |
| personal_notes | text | Personal details |
| source | varchar(100) | How acquired |
| referral_source | varchar(255) | Referral source |
| tags | text[] DEFAULT '{}' | Contact tags |
| is_warm_contact | boolean DEFAULT false | Relationship established |
| do_not_contact | boolean DEFAULT false | DNC flag |
| email_opt_out | boolean DEFAULT false | Email unsubscribed |
| sms_opt_out | boolean DEFAULT false | SMS unsubscribed |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| last_costar_sync | timestamptz | Last sync |
| user_modified_fields | jsonb DEFAULT '{}' | Manual changes |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_decision_level CHECK (decision_maker_level >= 1 AND decision_maker_level <= 10)
CONSTRAINT valid_relationship CHECK (relationship_strength >= 1 AND relationship_strength <= 10)
CONSTRAINT valid_authority CHECK (transaction_authority IN ('none', 'recommend', 'approve', 'execute'))
```

---

### **tenant_leases**
Tenant lease tracking with CoStar intelligence enhancement.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Lease record identifier |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| property_id | uuid NOT NULL REFERENCES properties(id) ON DELETE CASCADE | Property reference |
| space_id | uuid REFERENCES spaces(id) ON DELETE CASCADE | Space reference |
| tenant_company_id | uuid NOT NULL REFERENCES companies(id) | Tenant company |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_costar_tenant_id | integer | Linked CoStar tenant |
| auto_created_from_ai | boolean DEFAULT false | AI auto-creation |
| lease_start_date | date NOT NULL | Lease commencement |
| lease_expiration_date | date NOT NULL | Lease expiration |
| lease_term_months | integer | Term length |
| monthly_rent | decimal(12,2) | Monthly rent |
| annual_rent | decimal(12,2) | Annual rent total |
| rent_psf | decimal(8,2) | Rent per SF |
| effective_rent_psf | decimal(8,2) | Effective rent |
| escalation_rate | decimal(5,2) | Annual escalation |
| escalation_schedule | jsonb | Escalation timeline |
| free_rent_months | integer | Free rent period |
| security_deposit | decimal(12,2) | Deposit amount |
| tenant_improvements | decimal(12,2) | TI allowance |
| service_type | varchar(50) | NNN, Gross, Modified |
| lease_type | varchar(50) | Direct, sublease, assignment |
| percentage_rent | decimal(5,2) | Percentage rent rate |
| sales_breakpoint | decimal(12,2) | Sales threshold |
| cam_charges | decimal(8,2) | CAM per SF |
| utilities_included | boolean | Utilities included |
| parking_spaces | integer | Included parking |
| renewal_options | jsonb | Renewal terms available |
| expansion_options | jsonb | Expansion rights |
| assignment_rights | jsonb | Assignment permissions |
| subletting_rights | jsonb | Subletting rules |
| co_tenancy_clauses | jsonb | Co-tenancy requirements |
| exclusive_use | jsonb | Exclusive areas |
| operating_hours | jsonb | Operating restrictions |
| use_restrictions | text | Permitted uses |
| signage_rights | text | Signage allowances |
| is_anchor_tenant | boolean DEFAULT false | Anchor status |
| renewal_probability | decimal(5,2) | Renewal likelihood |
| expansion_potential | varchar(50) | Growth potential |
| tenant_satisfaction | integer | Satisfaction (1-10) |
| relationship_notes | text | Tenant relationship |
| communication_log | jsonb | Interaction history |
| renewal_strategy | text | Renewal approach |
| lease_abstract | text | Key terms summary |
| critical_dates | jsonb | Important dates |
| lease_documents | jsonb | Document references |
| renewal_negotiations | jsonb | Renewal discussion log |
| move_out_risk | varchar(50) | Move-out likelihood |
| expansion_timeline | varchar(100) | Growth timeline |
| decision_makers | jsonb | Key contacts |
| lease_guarantor | varchar(255) | Guarantor information |
| personal_guarantee | boolean | PG required |
| letter_of_credit | decimal(12,2) | LC amount |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| last_costar_sync | timestamptz | Last sync |
| user_modified_fields | jsonb DEFAULT '{}' | Manual changes |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_lease_dates CHECK (lease_expiration_date >= lease_start_date)
CONSTRAINT valid_renewal_prob CHECK (renewal_probability >= 0 AND renewal_probability <= 1)
CONSTRAINT valid_expansion CHECK (expansion_potential IN ('high', 'medium', 'low', 'contracting', 'unknown'))
```

---

### **property_financials**
User financial tracking enhanced with CoStar benchmarks.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Financial record ID |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| property_id | uuid NOT NULL REFERENCES properties(id) ON DELETE CASCADE | Property reference |
| created_by | uuid NOT NULL REFERENCES users(id) | User who added |
| source_costar_financial_id | uuid | Linked CoStar financial data |
| financial_year | integer NOT NULL | Data year |
| statement_period | varchar(50) | Actual, Budget, Projection |
| gross_rental_income | decimal(12,2) | Rental income |
| other_income | decimal(12,2) | Additional income |
| effective_gross_income | decimal(12,2) | EGI |
| vacancy_loss | decimal(12,2) | Vacancy allowance |
| operating_expenses | decimal(12,2) | Total OpEx |
| property_taxes | decimal(12,2) | Tax expense |
| insurance | decimal(12,2) | Insurance cost |
| utilities | decimal(12,2) | Utility costs |
| maintenance | decimal(12,2) | Maintenance expense |
| management_fees | decimal(12,2) | Management cost |
| other_expenses | decimal(12,2) | Other OpEx |
| net_operating_income | decimal(12,2) | NOI |
| capital_expenditures | decimal(12,2) | CapEx |
| debt_service | decimal(12,2) | Debt payments |
| net_cash_flow | decimal(12,2) | Cash flow |
| expense_ratio | decimal(5,2) | Expense ratio |
| noi_margin | decimal(5,2) | NOI margin |
| cap_rate | decimal(5,2) | Cap rate |
| cash_on_cash | decimal(5,2) | Cash return |
| costar_market_benchmark | jsonb | CoStar market comparison |
| financial_health_score | integer | Health assessment (1-10) |
| performance_trends | jsonb | Historical trends |
| variance_analysis | jsonb | Budget vs actual |
| notes | text | Financial notes |
| data_source | varchar(100) | Data source |
| confidence_level | integer | Data confidence (0-100) |
| last_updated_by | uuid REFERENCES users(id) | Last editor |
| costar_sync_status | varchar(50) DEFAULT 'none' | Sync status |
| deleted_at | timestamptz | Soft delete |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

---

## Enhanced Relationship Management

### **team_members** 
Enhanced team membership with proper permissions.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Membership record ID |
| team_id | uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE | Team reference |
| user_id | uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE | User reference |
| role | varchar(50) NOT NULL | Team role |
| permissions | jsonb NOT NULL | Detailed permissions |
| commission_split | decimal(5,2) | Commission split % |
| territory_assignment | jsonb | Geographic territory |
| workflow_access | text[] DEFAULT '{}' | Allowed workflows |
| costar_access_level | text DEFAULT 'none' | CoStar data access |
| lead_assignment_rules | jsonb | Auto-assignment rules |
| performance_targets | jsonb | Goals and KPIs |
| invited_by | uuid REFERENCES users(id) | Who invited |
| invitation_accepted_at | timestamptz | Acceptance date |
| joined_at | timestamptz DEFAULT now() | Join date |
| left_at | timestamptz | Leave date |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |
| UNIQUE(team_id, user_id) |

**Constraints:**
```sql
CONSTRAINT valid_role CHECK (role IN ('admin', 'broker', 'analyst', 'viewer'))
CONSTRAINT valid_commission_split CHECK (commission_split >= 0 AND commission_split <= 1)
CONSTRAINT valid_costar_access CHECK (costar_access_level IN ('none', 'basic', 'full'))
```

---

### **workflow_executions**
Track AI agent workflow execution state.

| Field | Type | Description |
|-------|------|-------------|
| id | uuid PRIMARY KEY | Execution ID |
| user_id | uuid NOT NULL REFERENCES users(id) | Executing user |
| ai_agent_id | uuid REFERENCES ai_agents(id) | AI agent |
| workflow_type | varchar(100) NOT NULL | Workflow executed |
| execution_date | date NOT NULL | Execution date |
| target_criteria | jsonb | Search parameters |
| costar_data_analyzed | jsonb | Data sources used |
| opportunities_identified | integer DEFAULT 0 | Opportunities found |
| leads_auto_created | integer DEFAULT 0 | Auto-created leads |
| execution_duration_seconds | integer | Processing time |
| status | varchar(50) NOT NULL | Execution status |
| error_message | text | Error details |
| results_summary | jsonb | Execution results |
| performance_metrics | jsonb | Success metrics |
| next_scheduled_run | timestamptz | Next execution |
| is_active | boolean DEFAULT true NOT NULL | |
| created_at | timestamptz DEFAULT now() NOT NULL | |
| updated_at | timestamptz DEFAULT now() NOT NULL | |

**Constraints:**
```sql
CONSTRAINT valid_execution_status CHECK (status IN ('running', 'completed', 'failed', 'cancelled'))
```

---

## Critical Indexes for Performance

```sql
-- Auto-population lookups
CREATE INDEX idx_property_costar_link ON properties (source_costar_property_id) WHERE source_costar_property_id IS NOT NULL;
CREATE INDEX idx_company_costar_link ON companies (source_costar_company_id) WHERE source_costar_company_id IS NOT NULL;
CREATE INDEX idx_contact_costar_link ON contacts (source_costar_contact_id) WHERE source_costar_contact_id IS NOT NULL;

-- Soft delete queries  
CREATE INDEX idx_leads_active ON leads (team_id, status, assigned_user_id) WHERE deleted_at IS NULL;
CREATE INDEX idx_properties_active ON properties (team_id, property_type) WHERE deleted_at IS NULL;
CREATE INDEX idx_companies_active ON companies (team_id, company_type) WHERE deleted_at IS NULL;

-- Lease expiration tracking
CREATE INDEX idx_tenant_lease_expirations ON tenant_leases 
  (team_id, lease_expiration_date, renewal_probability DESC) 
  WHERE deleted_at IS NULL AND lease_expiration_date > CURRENT_DATE;

-- Relationship strength queries
CREATE INDEX idx_contact_relationships ON contacts (team_id, relationship_strength DESC, decision_maker_level DESC) WHERE deleted_at IS NULL;

-- Auto-creation tracking
CREATE INDEX idx_auto_created_properties ON properties (team_id, auto_created_from_ai, created_at DESC) WHERE auto_created_from_ai = true;
```

This enhanced schema now properly supports auto-population workflows while maintaining complete relationship integrity and following database best practices.