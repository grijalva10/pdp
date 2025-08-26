-- =====================================================================================
-- FlowAI Database Schema - Production Ready
-- AI-Powered Commercial Real Estate Brokerage Platform
-- 
-- Security: Enterprise-grade RLS, audit trails, data encryption
-- Performance: Strategic indexes, query optimization
-- Compliance: Full audit trails, data lineage, retention policies
-- Multi-tenancy: Team isolation, role-based access, usage limits
-- 
-- IMPORTANT: Tables created in dependency order to avoid foreign key errors
-- =====================================================================================

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_stat_statements";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- =====================================================================================
-- STEP 1: FOUNDATIONAL TABLES (No Foreign Key Dependencies)
-- =====================================================================================

-- Teams table (no dependencies)
CREATE TABLE teams (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    name varchar(255) NOT NULL,
    slug varchar(100) UNIQUE NOT NULL,
    team_type text NOT NULL DEFAULT 'standard_saas',
    subscription_tier text NOT NULL DEFAULT 'starter',
    subscription_status text NOT NULL DEFAULT 'trial',
    ai_features_enabled boolean NOT NULL DEFAULT false,
    costar_data_access boolean NOT NULL DEFAULT false,
    max_users integer NOT NULL DEFAULT 5,
    max_properties integer NOT NULL DEFAULT 1000,
    max_leads integer NOT NULL DEFAULT 5000,
    logo_url text,
    company_license varchar(50),
    headquarters_address jsonb,
    phone varchar(20),
    website text,
    billing_email varchar(255),
    billing_address jsonb,
    team_settings jsonb NOT NULL DEFAULT '{}',
    feature_flags jsonb NOT NULL DEFAULT '{}',
    usage_stats jsonb NOT NULL DEFAULT '{}',
    onboarding_status text NOT NULL DEFAULT 'pending',
    trial_started_at timestamptz NOT NULL DEFAULT now(),
    trial_expires_at timestamptz,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_team_type CHECK (team_type IN ('admin_team', 'standard_saas')),
    CONSTRAINT valid_subscription_tier CHECK (subscription_tier IN ('starter', 'professional', 'enterprise')),
    CONSTRAINT valid_subscription_status CHECK (subscription_status IN ('trial', 'active', 'past_due', 'cancelled')),
    CONSTRAINT valid_max_limits CHECK (max_users > 0 AND max_properties > 0 AND max_leads > 0),
    CONSTRAINT valid_slug_format CHECK (slug ~ '^[a-z0-9-]+$')
);

-- =====================================================================================
-- STEP 2: USER MANAGEMENT TABLES
-- =====================================================================================

-- Users table (depends on teams)
CREATE TABLE users (
    id uuid PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    email varchar(255) UNIQUE NOT NULL,
    full_name varchar(255) NOT NULL,
    team_id uuid REFERENCES teams(id) ON DELETE SET NULL,
    role text NOT NULL DEFAULT 'broker',
    user_type text NOT NULL DEFAULT 'standard_saas',
    license_number varchar(50),
    phone varchar(20),
    mobile varchar(20),
    avatar_url text,
    specializations text[] NOT NULL DEFAULT '{}',
    territory_focus jsonb NOT NULL DEFAULT '{}',
    commission_split decimal(5,2),
    target_annual_revenue decimal(12,2),
    workflow_permissions text[] NOT NULL DEFAULT '{}',
    costar_access_level text NOT NULL DEFAULT 'none',
    calendar_integration jsonb NOT NULL DEFAULT '{}',
    notification_preferences jsonb NOT NULL DEFAULT '{}',
    dashboard_config jsonb NOT NULL DEFAULT '{}',
    onboarding_status text NOT NULL DEFAULT 'pending',
    last_login_at timestamptz,
    trial_expires_at timestamptz,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints  
    CONSTRAINT valid_role CHECK (role IN ('admin', 'broker', 'analyst', 'viewer')),
    CONSTRAINT valid_user_type CHECK (user_type IN ('admin_team', 'standard_saas')),
    CONSTRAINT valid_costar_access CHECK (costar_access_level IN ('none', 'basic', 'full')),
    CONSTRAINT valid_commission_split CHECK (commission_split >= 0 AND commission_split <= 1)
);

-- Team membership (depends on teams and users)
CREATE TABLE team_members (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    role varchar(50) NOT NULL,
    permissions jsonb NOT NULL DEFAULT '{}',
    commission_split decimal(5,2),
    territory_assignment jsonb NOT NULL DEFAULT '{}',
    workflow_access text[] NOT NULL DEFAULT '{}',
    costar_access_level text NOT NULL DEFAULT 'none',
    lead_assignment_rules jsonb NOT NULL DEFAULT '{}',
    performance_targets jsonb NOT NULL DEFAULT '{}',
    invited_by uuid REFERENCES users(id),
    invitation_accepted_at timestamptz,
    joined_at timestamptz NOT NULL DEFAULT now(),
    left_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    UNIQUE(team_id, user_id),
    CONSTRAINT valid_member_role CHECK (role IN ('admin', 'broker', 'analyst', 'viewer')),
    CONSTRAINT valid_commission_split CHECK (commission_split >= 0 AND commission_split <= 1),
    CONSTRAINT valid_costar_access_level CHECK (costar_access_level IN ('none', 'basic', 'full'))
);

-- =====================================================================================
-- STEP 3: COSTAR RAW DATA TABLES (No Internal Dependencies)
-- =====================================================================================

-- Core property data from CoStar
CREATE TABLE extracted_properties (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_property_id integer UNIQUE NOT NULL,
    extraction_session_id varchar(100) NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    property_name varchar(255),
    building_address varchar(500),
    city varchar(100),
    state_code varchar(5),
    postal_code varchar(20),
    county varchar(100),
    latitude decimal(10,8),
    longitude decimal(11,8),
    market_id integer,
    submarket varchar(255),
    submarket_cluster varchar(255),
    property_type_id integer NOT NULL,
    property_type varchar(50),
    building_class varchar(20),
    total_building_sf integer,
    year_built integer,
    year_renovated integer,
    stories integer,
    elevators integer,
    ceiling_height varchar(50),
    floor_load varchar(50),
    column_spacing varchar(50),
    parking_ratio decimal(6,2),
    parking_spaces integer,
    parking_type varchar(100),
    percent_leased decimal(5,2),
    estimated_rent decimal(8,2),
    building_description text,
    amenities jsonb NOT NULL DEFAULT '[]',
    utilities jsonb NOT NULL DEFAULT '{}',
    hvac_system varchar(100),
    power_details varchar(100),
    fiber_available boolean,
    zoning varchar(100),
    lot_size_acres decimal(10,2),
    walk_score integer,
    transit_score integer,
    opportunity_zone boolean,
    corner_lot boolean,
    owner_occupied boolean,
    construction_type varchar(100),
    sprinkler_system boolean,
    dock_doors integer DEFAULT 0,
    drive_in_doors integer DEFAULT 0,
    clear_height varchar(50),
    rail_access boolean,
    crane_capacity varchar(50),
    truck_court_sf integer,
    building_efficiency decimal(5,2),
    energy_rating varchar(50),
    leed_certification varchar(50),
    last_sale_date date,
    last_sale_price decimal(15,2),
    last_sale_cap_rate decimal(5,2),
    assessed_value decimal(15,2),
    property_taxes_annual decimal(12,2),
    operating_expenses decimal(12,2),
    net_operating_income decimal(12,2),
    building_details jsonb NOT NULL DEFAULT '{}',
    renovation_history jsonb NOT NULL DEFAULT '[]',
    construction_events jsonb NOT NULL DEFAULT '[]',
    data_lineage jsonb NOT NULL DEFAULT '{}',
    last_verified_at timestamptz,
    data_confidence_score integer NOT NULL DEFAULT 100,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_property_type CHECK (property_type_id IN (1,2,3,5,6,7,8,10,11,12,13,15,16,31)),
    CONSTRAINT valid_building_class CHECK (building_class IN ('A','B','C','D','Trophy','Institutional')),
    CONSTRAINT valid_occupancy CHECK (percent_leased >= 0 AND percent_leased <= 1),
    CONSTRAINT valid_sf CHECK (total_building_sf > 0),
    CONSTRAINT valid_confidence CHECK (data_confidence_score >= 0 AND data_confidence_score <= 100),
    CONSTRAINT valid_coordinates CHECK (
        (latitude IS NULL AND longitude IS NULL) OR 
        (latitude BETWEEN -90 AND 90 AND longitude BETWEEN -180 AND 180)
    )
);

-- Companies data from CoStar (no dependencies)
CREATE TABLE extracted_companies (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_company_id integer UNIQUE NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    company_name varchar(255) NOT NULL,
    dba_name varchar(255),
    company_type varchar(50),
    industry_type_id integer,
    industry varchar(255),
    sic_code varchar(10),
    naics_code varchar(10),
    ticker_symbol varchar(10),
    website varchar(500),
    headquarters_address jsonb NOT NULL DEFAULT '{}',
    employee_count varchar(50),
    employee_trend varchar(20),
    annual_revenue varchar(50),
    year_established varchar(10),
    number_of_locations varchar(50),
    parent_company_id integer,
    credit_rating varchar(50),
    public_company boolean DEFAULT false,
    decision_makers jsonb NOT NULL DEFAULT '[]',
    space_portfolio jsonb NOT NULL DEFAULT '[]',
    transaction_history jsonb NOT NULL DEFAULT '[]',
    expansion_indicators jsonb NOT NULL DEFAULT '{}',
    financial_health_signals jsonb NOT NULL DEFAULT '{}',
    broker_relationships jsonb NOT NULL DEFAULT '[]',
    succession_planning_signals jsonb NOT NULL DEFAULT '{}',
    market_presence jsonb NOT NULL DEFAULT '{}',
    business_description text,
    recent_news jsonb NOT NULL DEFAULT '[]',
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_company_type CHECK (company_type IN ('Tenant', 'Landlord', 'Broker', 'Investor', 'Developer')),
    CONSTRAINT valid_employee_trend CHECK (employee_trend IN ('Growing', 'Stable', 'Declining', 'Unknown'))
);

-- Contact intelligence data (depends on extracted_companies)
CREATE TABLE extracted_contacts (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_contact_id integer UNIQUE NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    costar_company_id integer REFERENCES extracted_companies(costar_company_id),
    first_name varchar(100),
    last_name varchar(100),
    full_name varchar(255),
    title varchar(100),
    role_type varchar(100),
    contact_type varchar(50),
    email_address varchar(255),
    phone_number varchar(50),
    mobile_number varchar(50),
    linkedin_url varchar(500),
    photo_url varchar(500),
    address jsonb NOT NULL DEFAULT '{}',
    decision_maker_level integer,
    contact_frequency varchar(50),
    specializations jsonb NOT NULL DEFAULT '[]',
    market_areas jsonb NOT NULL DEFAULT '[]',
    broker_license varchar(100),
    brokerage_company varchar(255),
    transaction_involvement jsonb NOT NULL DEFAULT '[]',
    relationship_network jsonb NOT NULL DEFAULT '{}',
    communication_preferences jsonb NOT NULL DEFAULT '{}',
    bio text,
    career_history jsonb NOT NULL DEFAULT '[]',
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_decision_level CHECK (
        decision_maker_level IS NULL OR 
        (decision_maker_level >= 1 AND decision_maker_level <= 10)
    ),
    CONSTRAINT valid_contact_type CHECK (contact_type IN (
        'Owner', 'Property Manager', 'Leasing Agent', 'Broker', 'Executive', 'Decision Maker'
    ))
);

-- =====================================================================================
-- STEP 4: COSTAR DATA TABLES (Depends on extracted_properties, extracted_companies)
-- =====================================================================================

-- Tenant roster (depends on extracted_properties)
CREATE TABLE extracted_tenant_roster (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_tenant_id integer NOT NULL,
    costar_property_id integer NOT NULL REFERENCES extracted_properties(costar_property_id),
    costar_space_id integer,
    extraction_session_id varchar(100) NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    tenant_name varchar(255) NOT NULL,
    tenant_key varchar(100),
    suite varchar(50),
    floor varchar(20),
    area_occupied_sf integer,
    lease_expiration_date date,
    lease_start_date date,
    move_in_date date,
    move_out_date date,
    monthly_rent decimal(12,2),
    rent_per_sf_annual decimal(8,2),
    annual_rent_total decimal(12,2),
    escalation_rate decimal(5,2),
    escalation_schedule jsonb NOT NULL DEFAULT '{}',
    free_rent_months integer DEFAULT 0,
    is_anchor_tenant boolean NOT NULL DEFAULT false,
    tenant_category varchar(100),
    tenant_industry varchar(255),
    occupancy_status varchar(50),
    expansion_potential varchar(50),
    renewal_probability decimal(5,2),
    lease_type varchar(50),
    service_type varchar(50),
    security_deposit decimal(12,2),
    tenant_improvements decimal(12,2),
    percentage_rent decimal(5,2),
    sales_breakpoint decimal(12,2),
    renewal_options jsonb NOT NULL DEFAULT '[]',
    lease_terms jsonb NOT NULL DEFAULT '{}',
    tenant_contact_info jsonb NOT NULL DEFAULT '{}',
    space_use_type varchar(100),
    parking_spaces integer DEFAULT 0,
    exclusive_use_areas jsonb NOT NULL DEFAULT '[]',
    subletting_rights jsonb NOT NULL DEFAULT '{}',
    assignment_rights jsonb NOT NULL DEFAULT '{}',
    co_tenancy_requirements jsonb NOT NULL DEFAULT '{}',
    is_triple_net boolean DEFAULT false,
    cam_charges decimal(8,2),
    as_of_date date,
    data_source varchar(100),
    is_verified boolean NOT NULL DEFAULT false,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_occupancy_status CHECK (occupancy_status IN ('Current','Vacated','Future','Month-to-Month','Holdover')),
    CONSTRAINT valid_expansion CHECK (expansion_potential IN ('High','Medium','Low','Contracting','Unknown')),
    CONSTRAINT valid_renewal_prob CHECK (renewal_probability >= 0 AND renewal_probability <= 1),
    CONSTRAINT valid_lease_dates CHECK (
        lease_expiration_date IS NULL OR lease_start_date IS NULL OR 
        lease_expiration_date >= lease_start_date
    ),
    CONSTRAINT valid_area CHECK (area_occupied_sf > 0)
);

-- Space-level data (depends on extracted_properties)
CREATE TABLE extracted_spaces (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_space_for_lease_id integer UNIQUE,
    costar_property_id integer NOT NULL REFERENCES extracted_properties(costar_property_id),
    extraction_session_id varchar(100) NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    suite varchar(50),
    floor varchar(20),
    space_sf_available integer,
    space_sf_total integer,
    space_use_id integer,
    space_use varchar(100),
    occupancy_status varchar(50),
    lease_type varchar(50),
    rent_per_sf_asking decimal(8,2),
    rent_per_sf_effective decimal(8,2),
    rent_display_format varchar(100),
    service_type varchar(50),
    additional_rent decimal(8,2),
    lease_terms_available jsonb NOT NULL DEFAULT '[]',
    available_date date,
    buildout_status varchar(100),
    space_condition varchar(50),
    improvements_needed text,
    space_notes text,
    listing_duration_days integer DEFAULT 0,
    listing_broker_name varchar(255),
    listing_company_name varchar(255),
    listing_broker_contact jsonb NOT NULL DEFAULT '{}',
    space_features jsonb NOT NULL DEFAULT '{}',
    ceiling_height varchar(50),
    windows varchar(100),
    natural_light varchar(50),
    floor_plan_url varchar(500),
    space_photos jsonb NOT NULL DEFAULT '[]',
    virtual_tour_url varchar(500),
    showing_instructions text,
    key_contact varchar(255),
    tenant_improvement_allowance decimal(8,2),
    free_rent_offered integer DEFAULT 0,
    lease_incentives jsonb NOT NULL DEFAULT '{}',
    space_efficiency decimal(5,2),
    parking_included integer DEFAULT 0,
    signage_rights text,
    expansion_options text,
    subletting_allowed boolean DEFAULT false,
    is_divisible boolean DEFAULT false,
    minimum_lease_term integer,
    maximum_lease_term integer,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_space_occupancy CHECK (occupancy_status IN ('Vacant','Occupied','Available','Pre-Leased')),
    CONSTRAINT valid_space_condition CHECK (space_condition IN ('Excellent','Good','Average','Fair','Poor','Unknown')),
    CONSTRAINT valid_buildout CHECK (buildout_status IN ('Vanilla Shell','Warm Shell','Cold Shell','Built Out','Spec Suite')),
    CONSTRAINT valid_space_sf CHECK (space_sf_total > 0),
    CONSTRAINT valid_lease_terms CHECK (
        minimum_lease_term IS NULL OR maximum_lease_term IS NULL OR 
        maximum_lease_term >= minimum_lease_term
    )
);

-- Financial data (depends on extracted_properties)
CREATE TABLE extracted_financial_data (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_property_id integer NOT NULL REFERENCES extracted_properties(costar_property_id),
    extraction_session_id varchar(100) NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    statement_year integer NOT NULL,
    statement_end_date date,
    data_source varchar(100),
    loan_id varchar(100),
    loan_origination_date date,
    financial_type varchar(50),
    gross_rental_income decimal(12,2),
    gross_rental_income_psf decimal(8,2),
    other_income decimal(12,2),
    other_income_psf decimal(8,2),
    effective_gross_income decimal(12,2),
    effective_gross_income_psf decimal(8,2),
    vacancy_loss decimal(12,2),
    vacancy_loss_psf decimal(8,2),
    vacancy_rate decimal(5,2),
    economic_vacancy_rate decimal(5,2),
    operating_expenses_total decimal(12,2),
    operating_expenses_psf decimal(8,2),
    property_taxes decimal(12,2),
    property_taxes_psf decimal(8,2),
    insurance decimal(12,2),
    insurance_psf decimal(8,2),
    utilities decimal(12,2),
    utilities_psf decimal(8,2),
    maintenance_repairs decimal(12,2),
    maintenance_repairs_psf decimal(8,2),
    management_fees decimal(12,2),
    management_fees_psf decimal(8,2),
    professional_fees decimal(12,2),
    professional_fees_psf decimal(8,2),
    marketing_leasing decimal(12,2),
    marketing_leasing_psf decimal(8,2),
    other_expenses decimal(12,2),
    other_expenses_psf decimal(8,2),
    net_operating_income decimal(12,2),
    net_operating_income_psf decimal(8,2),
    capital_expenditures decimal(12,2),
    capital_expenditures_psf decimal(8,2),
    debt_service decimal(12,2),
    debt_service_psf decimal(8,2),
    net_cash_flow decimal(12,2),
    net_cash_flow_psf decimal(8,2),
    expense_ratio decimal(5,2),
    noi_margin decimal(5,2),
    debt_service_coverage decimal(5,2),
    cap_rate_implied decimal(5,2),
    cash_on_cash_return decimal(5,2),
    expense_growth_rate decimal(5,2),
    noi_growth_rate decimal(5,2),
    rent_growth_rate decimal(5,2),
    occupancy_trend decimal(5,2),
    account_breakdown jsonb NOT NULL DEFAULT '{}',
    market_financial_comparison jsonb NOT NULL DEFAULT '{}',
    financial_health_score integer,
    distress_indicators jsonb NOT NULL DEFAULT '{}',
    cash_flow_stability decimal(5,2),
    tenant_credit_quality varchar(50),
    lease_rollover_risk decimal(5,2),
    market_rent_to_actual decimal(5,2),
    is_estimated boolean NOT NULL DEFAULT false,
    confidence_score integer NOT NULL DEFAULT 100,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_financial_year CHECK (statement_year >= 1980 AND statement_year <= 2050),
    CONSTRAINT valid_health_score CHECK (financial_health_score >= 1 AND financial_health_score <= 10),
    CONSTRAINT valid_confidence CHECK (confidence_score >= 0 AND confidence_score <= 100),
    CONSTRAINT valid_vacancy_rate CHECK (vacancy_rate >= 0 AND vacancy_rate <= 1),
    CONSTRAINT valid_ratios CHECK (
        expense_ratio >= 0 AND noi_margin >= 0 AND 
        debt_service_coverage >= 0
    )
);

-- Lease deals (depends on extracted_properties)
CREATE TABLE extracted_lease_deals (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    costar_lease_deal_id integer UNIQUE NOT NULL,
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    costar_property_id integer NOT NULL REFERENCES extracted_properties(costar_property_id),
    costar_space_id integer,
    tenant_company_id integer,
    landlord_company_id integer,
    tenant_broker_id integer,
    landlord_broker_id integer,
    tenant_name varchar(255),
    landlord_name varchar(255),
    tenant_broker_name varchar(255),
    landlord_broker_name varchar(255),
    suite varchar(50),
    leased_sf integer,
    lease_start_date date,
    lease_expiration_date date,
    lease_term_months integer,
    lease_type varchar(50),
    rent_per_sf decimal(8,2),
    effective_rent_per_sf decimal(8,2),
    escalation_rate decimal(5,2),
    free_rent_months integer DEFAULT 0,
    tenant_improvements decimal(12,2),
    security_deposit decimal(12,2),
    percentage_rent decimal(5,2),
    sign_date date,
    move_in_date date,
    lease_source varchar(100),
    deal_terms jsonb NOT NULL DEFAULT '{}',
    tenant_industry varchar(255),
    space_use varchar(100),
    service_type varchar(50),
    commission_structure jsonb NOT NULL DEFAULT '{}',
    competitive_info jsonb NOT NULL DEFAULT '{}',
    deal_verification boolean DEFAULT false,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_lease_type CHECK (lease_type IN ('New Lease', 'Renewal', 'Expansion', 'Contraction')),
    CONSTRAINT valid_service_type CHECK (service_type IN ('NNN', 'Gross', 'Modified Gross', 'Full Service')),
    CONSTRAINT valid_lease_dates CHECK (
        lease_expiration_date IS NULL OR lease_start_date IS NULL OR 
        lease_expiration_date > lease_start_date
    )
);

-- Market analytics (no dependencies)
CREATE TABLE extracted_market_analytics (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    extraction_date date NOT NULL,
    created_by uuid NOT NULL REFERENCES users(id),
    market_id integer NOT NULL,
    submarket_id integer,
    market_name varchar(255),
    submarket_name varchar(255),
    property_type_id integer NOT NULL,
    analysis_date date NOT NULL,
    report_period varchar(20),
    market_asking_rent decimal(8,2),
    market_asking_rent_yoy decimal(5,2),
    submarket_asking_rent decimal(8,2),
    submarket_asking_rent_yoy decimal(5,2),
    market_effective_rent decimal(8,2),
    submarket_effective_rent decimal(8,2),
    market_vacancy_rate decimal(5,2),
    market_vacancy_yoy decimal(5,2),
    submarket_vacancy_rate decimal(5,2),
    submarket_vacancy_yoy decimal(5,2),
    absorption_sf_12mo bigint,
    absorption_yoy_change decimal(5,2),
    deliveries_sf_12mo bigint,
    under_construction_sf bigint,
    months_supply decimal(4,1),
    leasing_velocity_sf bigint,
    average_lease_term integer,
    average_time_on_market integer,
    tenant_improvements_psf decimal(6,2),
    free_rent_months_avg decimal(4,1),
    concession_rate decimal(5,2),
    asking_rent_range_low decimal(8,2),
    asking_rent_range_high decimal(8,2),
    sale_cap_rate_avg decimal(5,2),
    sale_price_psf_avg decimal(8,2),
    sales_volume_12mo decimal(15,2),
    sales_volume_yoy decimal(5,2),
    investment_activity jsonb NOT NULL DEFAULT '{}',
    construction_pipeline jsonb NOT NULL DEFAULT '{}',
    economic_indicators jsonb NOT NULL DEFAULT '{}',
    employment_data jsonb NOT NULL DEFAULT '{}',
    demographic_trends jsonb NOT NULL DEFAULT '{}',
    submarket_ranking integer,
    market_momentum varchar(50),
    cycle_position varchar(50),
    forecast_metrics jsonb NOT NULL DEFAULT '{}',
    competitive_intensity integer,
    barrier_to_entry integer,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_momentum CHECK (market_momentum IN ('Positive', 'Negative', 'Stable', 'Unknown')),
    CONSTRAINT valid_cycle CHECK (cycle_position IN ('Early', 'Mid', 'Late', 'Peak', 'Trough', 'Unknown')),
    CONSTRAINT valid_intensity CHECK (competitive_intensity >= 1 AND competitive_intensity <= 10),
    CONSTRAINT valid_barrier CHECK (barrier_to_entry >= 1 AND barrier_to_entry <= 10)
);

-- =====================================================================================
-- STEP 5: AI INTELLIGENCE TABLES (No Internal Dependencies)
-- =====================================================================================

CREATE TABLE ai_agents (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    agent_name varchar(100) UNIQUE NOT NULL,
    workflow_specialty text NOT NULL,
    description text,
    data_sources jsonb NOT NULL DEFAULT '[]',
    target_criteria jsonb NOT NULL DEFAULT '{}',
    confidence_thresholds jsonb NOT NULL DEFAULT '{}',
    automation_rules jsonb NOT NULL DEFAULT '{}',
    performance_targets jsonb NOT NULL DEFAULT '{}',
    learning_parameters jsonb NOT NULL DEFAULT '{}',
    last_analysis_run timestamptz,
    next_scheduled_run timestamptz,
    opportunities_found_today integer NOT NULL DEFAULT 0,
    success_rate decimal(5,2),
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_success_rate CHECK (success_rate >= 0 AND success_rate <= 1),
    CONSTRAINT valid_opportunities CHECK (opportunities_found_today >= 0)
);

-- =====================================================================================
-- STEP 6: CRM TABLES (Self-referencing, created in dependency order)
-- =====================================================================================

-- Companies table (self-referencing)
CREATE TABLE companies (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    source_type varchar(50) NOT NULL DEFAULT 'manual',
    source_costar_company_id integer REFERENCES extracted_companies(costar_company_id),
    auto_created_from_ai boolean NOT NULL DEFAULT false,
    name varchar(255) NOT NULL,
    dba_name varchar(255),
    company_type text,
    industry varchar(100),
    website text,
    linkedin_url text,
    headquarters_address jsonb NOT NULL DEFAULT '{}',
    mailing_address jsonb NOT NULL DEFAULT '{}',
    phone varchar(20),
    email varchar(255),
    employee_count integer,
    employee_trend varchar(20),
    annual_revenue decimal(15,2),
    public_company boolean NOT NULL DEFAULT false,
    ticker_symbol varchar(10),
    parent_company_id uuid, -- Self-reference, constraint added later
    subsidiaries jsonb NOT NULL DEFAULT '[]',
    key_personnel jsonb NOT NULL DEFAULT '[]',
    business_description text,
    specializations text[] NOT NULL DEFAULT '{}',
    market_areas text[] NOT NULL DEFAULT '{}',
    space_requirements jsonb NOT NULL DEFAULT '{}',
    property_portfolio jsonb NOT NULL DEFAULT '[]',
    transaction_history jsonb NOT NULL DEFAULT '[]',
    broker_relationships jsonb NOT NULL DEFAULT '[]',
    decision_making_process jsonb NOT NULL DEFAULT '{}',
    communication_preferences jsonb NOT NULL DEFAULT '{}',
    financial_health integer,
    relationship_strength integer,
    expansion_signals jsonb NOT NULL DEFAULT '{}',
    succession_indicators jsonb NOT NULL DEFAULT '{}',
    last_contact_date date,
    next_follow_up_date date,
    contact_cadence text,
    recent_news jsonb NOT NULL DEFAULT '[]',
    tags text[] NOT NULL DEFAULT '{}',
    notes text,
    costar_sync_status varchar(50) NOT NULL DEFAULT 'none',
    last_costar_sync timestamptz,
    user_modified_fields jsonb NOT NULL DEFAULT '{}',
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_company_type CHECK (company_type IN ('tenant', 'landlord', 'broker', 'investor', 'developer', 'service_provider')),
    CONSTRAINT valid_employee_trend CHECK (employee_trend IN ('growing', 'stable', 'declining', 'unknown')),
    CONSTRAINT valid_health_score CHECK (financial_health IS NULL OR (financial_health >= 1 AND financial_health <= 10)),
    CONSTRAINT valid_relationship CHECK (relationship_strength IS NULL OR (relationship_strength >= 1 AND relationship_strength <= 10))
);

-- Add self-referencing constraint after table creation
ALTER TABLE companies ADD CONSTRAINT fk_companies_parent 
    FOREIGN KEY (parent_company_id) REFERENCES companies(id);

-- Contacts (depends on companies)
CREATE TABLE contacts (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    source_type varchar(50) NOT NULL DEFAULT 'manual',
    source_costar_contact_id integer REFERENCES extracted_contacts(costar_contact_id),
    auto_created_from_ai boolean NOT NULL DEFAULT false,
    company_id uuid REFERENCES companies(id),
    first_name varchar(100),
    last_name varchar(100),
    full_name varchar(255),
    title varchar(100),
    department varchar(100),
    email varchar(255),
    phone varchar(20),
    mobile varchar(20),
    linkedin_url text,
    address jsonb NOT NULL DEFAULT '{}',
    decision_maker_level integer,
    relationship_strength integer,
    communication_preference text,
    personality_notes text,
    interests text[] NOT NULL DEFAULT '{}',
    background text,
    education varchar(255),
    career_history jsonb NOT NULL DEFAULT '[]',
    specializations text[] NOT NULL DEFAULT '{}',
    market_focus text[] NOT NULL DEFAULT '{}',
    transaction_authority text,
    budget_authority decimal(15,2),
    reporting_structure jsonb NOT NULL DEFAULT '{}',
    key_relationships jsonb NOT NULL DEFAULT '{}',
    deal_involvement jsonb NOT NULL DEFAULT '[]',
    referral_potential integer,
    influence_network jsonb NOT NULL DEFAULT '{}',
    communication_log jsonb NOT NULL DEFAULT '[]',
    meeting_history jsonb NOT NULL DEFAULT '[]',
    last_contact_date date,
    next_follow_up_date date,
    contact_cadence text,
    birthday date,
    anniversary_date date,
    spouse_name varchar(255),
    children_info jsonb NOT NULL DEFAULT '{}',
    hobbies text[] NOT NULL DEFAULT '{}',
    personal_notes text,
    source varchar(100),
    referral_source varchar(255),
    tags text[] NOT NULL DEFAULT '{}',
    is_warm_contact boolean NOT NULL DEFAULT false,
    do_not_contact boolean NOT NULL DEFAULT false,
    email_opt_out boolean NOT NULL DEFAULT false,
    sms_opt_out boolean NOT NULL DEFAULT false,
    costar_sync_status varchar(50) NOT NULL DEFAULT 'none',
    last_costar_sync timestamptz,
    user_modified_fields jsonb NOT NULL DEFAULT '{}',
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_decision_level CHECK (decision_maker_level IS NULL OR (decision_maker_level >= 1 AND decision_maker_level <= 10)),
    CONSTRAINT valid_relationship CHECK (relationship_strength IS NULL OR (relationship_strength >= 1 AND relationship_strength <= 10)),
    CONSTRAINT valid_authority CHECK (transaction_authority IN ('none', 'recommend', 'approve', 'execute')),
    CONSTRAINT valid_referral CHECK (referral_potential IS NULL OR (referral_potential >= 1 AND referral_potential <= 10))
);

-- Properties (depends on companies and contacts for owner/management references)
CREATE TABLE properties (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    source_type varchar(50) NOT NULL DEFAULT 'manual',
    source_costar_property_id integer REFERENCES extracted_properties(costar_property_id),
    auto_created_from_ai boolean NOT NULL DEFAULT false,
    name varchar(255) NOT NULL,
    address jsonb NOT NULL,
    property_type text,
    property_class text,
    total_sf integer,
    year_built integer,
    year_renovated integer,
    stories integer,
    parking_spaces integer,
    parking_ratio decimal(6,2),
    occupancy_rate decimal(5,2),
    market_rent_psf decimal(8,2),
    owner_company_id uuid REFERENCES companies(id),
    management_company_id uuid REFERENCES companies(id),
    listing_status text,
    listing_price decimal(15,2),
    listing_broker_id uuid REFERENCES contacts(id),
    listing_date date,
    days_on_market integer DEFAULT 0,
    property_description text,
    amenities jsonb NOT NULL DEFAULT '[]',
    zoning varchar(50),
    lot_size decimal(10,2),
    walk_score integer,
    transit_score integer,
    financial_data jsonb NOT NULL DEFAULT '{}',
    marketing_remarks text,
    showing_instructions text,
    photos jsonb NOT NULL DEFAULT '[]',
    documents_folder varchar(255),
    virtual_tour_url text,
    last_activity_date date,
    tags text[] NOT NULL DEFAULT '{}',
    notes text,
    costar_sync_status varchar(50) NOT NULL DEFAULT 'none',
    last_costar_sync timestamptz,
    costar_data_confidence integer NOT NULL DEFAULT 0,
    user_modified_fields jsonb NOT NULL DEFAULT '{}',
    sync_conflicts jsonb NOT NULL DEFAULT '{}',
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_source_type CHECK (source_type IN ('manual', 'ai_auto_created', 'import', 'api')),
    CONSTRAINT valid_listing_status CHECK (listing_status IN ('active', 'pending', 'sold', 'leased', 'withdrawn')),
    CONSTRAINT valid_sync_status CHECK (costar_sync_status IN ('none', 'synced', 'outdated', 'conflict', 'manual_only')),
    CONSTRAINT valid_confidence CHECK (costar_data_confidence >= 0 AND costar_data_confidence <= 100),
    CONSTRAINT valid_occupancy CHECK (occupancy_rate IS NULL OR (occupancy_rate >= 0 AND occupancy_rate <= 1))
);

-- Spaces (depends on properties and companies)
CREATE TABLE spaces (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    property_id uuid NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    source_costar_space_id integer REFERENCES extracted_spaces(costar_space_for_lease_id),
    auto_created_from_ai boolean NOT NULL DEFAULT false,
    suite varchar(50),
    floor varchar(20),
    total_sf integer,
    available_sf integer,
    space_use varchar(100),
    current_tenant_id uuid REFERENCES companies(id),
    occupancy_status varchar(50),
    lease_start_date date,
    lease_expiration_date date,
    monthly_rent decimal(12,2),
    rent_psf decimal(8,2),
    service_type varchar(50),
    lease_type varchar(50),
    condition varchar(50),
    buildout_status varchar(100),
    ceiling_height varchar(50),
    windows varchar(100),
    hvac varchar(100),
    electrical varchar(100),
    improvements_needed text,
    space_features jsonb NOT NULL DEFAULT '{}',
    parking_spaces integer DEFAULT 0,
    storage_included boolean DEFAULT false,
    signage_rights text,
    expansion_options text,
    subletting_allowed boolean DEFAULT false,
    is_divisible boolean DEFAULT false,
    floor_plan_url text,
    space_photos jsonb NOT NULL DEFAULT '[]',
    virtual_tour_url text,
    showing_instructions text,
    marketing_notes text,
    last_activity_date date,
    tags text[] NOT NULL DEFAULT '{}',
    notes text,
    costar_sync_status varchar(50) NOT NULL DEFAULT 'none',
    last_costar_sync timestamptz,
    user_modified_fields jsonb NOT NULL DEFAULT '{}',
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_occupancy_status CHECK (occupancy_status IN ('vacant', 'occupied', 'available', 'pre_leased')),
    CONSTRAINT valid_condition CHECK (condition IN ('excellent', 'good', 'average', 'fair', 'poor')),
    CONSTRAINT valid_buildout CHECK (buildout_status IN ('vanilla_shell', 'warm_shell', 'cold_shell', 'built_out', 'spec_suite')),
    CONSTRAINT valid_space_sf CHECK (total_sf > 0),
    CONSTRAINT valid_available_sf CHECK (available_sf IS NULL OR available_sf >= 0)
);

-- =====================================================================================
-- STEP 7: AI OPPORTUNITIES (Depends on ai_agents and extracted data)
-- =====================================================================================

CREATE TABLE ai_opportunities (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    ai_agent_id uuid NOT NULL REFERENCES ai_agents(id) ON DELETE CASCADE,
    workflow_type text NOT NULL,
    confidence_score integer NOT NULL,
    opportunity_title varchar(255) NOT NULL,
    opportunity_description text,
    costar_property_id integer REFERENCES extracted_properties(costar_property_id),
    costar_company_id integer REFERENCES extracted_companies(costar_company_id),
    costar_contact_id integer REFERENCES extracted_contacts(costar_contact_id),
    costar_tenant_id integer,
    target_user_id uuid REFERENCES users(id),
    revenue_potential decimal(12,2),
    timeline_months integer,
    probability_score decimal(5,2),
    key_signals jsonb NOT NULL DEFAULT '{}',
    market_timing_factors jsonb NOT NULL DEFAULT '{}',
    recommended_approach jsonb NOT NULL DEFAULT '{}',
    costar_data_snapshot jsonb NOT NULL DEFAULT '{}',
    user_relationship_score integer,
    user_competitive_advantage jsonb NOT NULL DEFAULT '{}',
    status text NOT NULL DEFAULT 'identified',
    approval_required boolean NOT NULL DEFAULT true,
    auto_convert_eligible boolean NOT NULL DEFAULT false,
    rejection_reason text,
    identified_date date NOT NULL DEFAULT CURRENT_DATE,
    expires_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_confidence CHECK (confidence_score >= 0 AND confidence_score <= 100),
    CONSTRAINT valid_probability CHECK (probability_score >= 0 AND probability_score <= 1),
    CONSTRAINT valid_status CHECK (status IN ('identified', 'approved', 'converted', 'rejected')),
    CONSTRAINT valid_user_relationship CHECK (
        user_relationship_score IS NULL OR 
        (user_relationship_score >= 1 AND user_relationship_score <= 10)
    )
);

-- =====================================================================================
-- STEP 8: WORKFLOW TABLES (Depends on ai_opportunities, properties, companies, contacts)
-- =====================================================================================

-- Leads (depends on ai_opportunities, properties, companies, contacts)
CREATE TABLE leads (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    title varchar(255) NOT NULL,
    description text,
    status text NOT NULL DEFAULT 'new',
    priority text NOT NULL DEFAULT 'medium',
    source varchar(100),
    workflow_source text,
    ai_opportunity_id uuid REFERENCES ai_opportunities(id),
    ai_confidence_score integer,
    costar_property_id integer REFERENCES extracted_properties(costar_property_id),
    costar_company_id integer REFERENCES extracted_companies(costar_company_id),
    costar_contact_id integer REFERENCES extracted_contacts(costar_contact_id),
    costar_tenant_id integer,
    property_id uuid REFERENCES properties(id),
    company_id uuid REFERENCES companies(id),
    contact_id uuid REFERENCES contacts(id),
    assigned_user_id uuid REFERENCES users(id) ON DELETE SET NULL,
    assigned_agent_type text NOT NULL DEFAULT 'human',
    assigned_ai_agent_id uuid REFERENCES ai_agents(id),
    revenue_potential decimal(12,2),
    probability decimal(5,2),
    timeline_months integer,
    next_action text,
    next_action_date date,
    last_activity_date date,
    communication_status text,
    relationship_strength integer,
    competitive_intel jsonb NOT NULL DEFAULT '{}',
    costar_intelligence jsonb NOT NULL DEFAULT '{}',
    workflow_metadata jsonb NOT NULL DEFAULT '{}',
    automation_active boolean NOT NULL DEFAULT true,
    manual_override boolean NOT NULL DEFAULT false,
    auto_populated_data jsonb NOT NULL DEFAULT '{}',
    discovery_date date NOT NULL DEFAULT CURRENT_DATE,
    qualification_date date,
    expected_close_date date,
    actual_close_date date,
    lost_reason text,
    lessons_learned text,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_status CHECK (status IN ('new', 'qualifying', 'nurturing', 'hot', 'won', 'lost')),
    CONSTRAINT valid_priority CHECK (priority IN ('low', 'medium', 'high', 'urgent')),
    CONSTRAINT valid_probability CHECK (probability IS NULL OR (probability >= 0 AND probability <= 1)),
    CONSTRAINT valid_relationship CHECK (relationship_strength IS NULL OR (relationship_strength >= 1 AND relationship_strength <= 10)),
    CONSTRAINT valid_agent_type CHECK (assigned_agent_type IN ('human', 'ai_agent')),
    CONSTRAINT valid_ai_confidence CHECK (ai_confidence_score IS NULL OR (ai_confidence_score >= 0 AND ai_confidence_score <= 100))
);

-- Add reference to converted lead in ai_opportunities (circular dependency)
ALTER TABLE ai_opportunities ADD COLUMN converted_lead_id uuid REFERENCES leads(id);

-- Deals (depends on leads, properties, companies, contacts)
CREATE TABLE deals (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    lead_id uuid REFERENCES leads(id),
    created_by uuid NOT NULL REFERENCES users(id),
    last_modified_by uuid REFERENCES users(id),
    deal_number varchar(50) UNIQUE NOT NULL,
    deal_name varchar(255) NOT NULL,
    deal_type text NOT NULL,
    transaction_type text,
    costar_property_id integer REFERENCES extracted_properties(costar_property_id),
    costar_space_id integer,
    property_id uuid REFERENCES properties(id),
    client_company_id uuid REFERENCES companies(id),
    counterparty_company_id uuid REFERENCES companies(id),
    client_contact_id uuid REFERENCES contacts(id),
    assigned_user_id uuid REFERENCES users(id) ON DELETE SET NULL,
    team_members uuid[] NOT NULL DEFAULT '{}',
    stage text NOT NULL DEFAULT 'prospecting',
    probability decimal(5,2),
    deal_size_sf integer,
    deal_value decimal(15,2),
    lease_start_date date,
    lease_expiration_date date,
    lease_term_months integer,
    rent_psf decimal(8,2),
    effective_rent_psf decimal(8,2),
    escalation_rate decimal(5,2),
    free_rent_months integer DEFAULT 0,
    tenant_improvements decimal(12,2),
    sale_price decimal(15,2),
    commission_rate decimal(5,2),
    estimated_commission decimal(12,2),
    actual_commission decimal(12,2),
    is_exclusive boolean DEFAULT false,
    competing_brokers jsonb NOT NULL DEFAULT '[]',
    costar_market_data jsonb NOT NULL DEFAULT '{}',
    deal_comparables jsonb NOT NULL DEFAULT '[]',
    key_terms jsonb NOT NULL DEFAULT '{}',
    negotiation_log jsonb NOT NULL DEFAULT '[]',
    obstacles jsonb NOT NULL DEFAULT '[]',
    success_factors jsonb NOT NULL DEFAULT '[]',
    documents jsonb NOT NULL DEFAULT '[]',
    timeline jsonb NOT NULL DEFAULT '{}',
    showing_history jsonb NOT NULL DEFAULT '[]',
    referral_source varchar(100),
    expected_close_date date,
    actual_close_date date,
    close_reason text,
    client_satisfaction integer,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_deal_type CHECK (deal_type IN ('lease', 'sale', 'purchase')),
    CONSTRAINT valid_stage CHECK (stage IN ('prospecting', 'qualifying', 'proposal', 'negotiation', 'contract', 'closed', 'dead')),
    CONSTRAINT valid_probability CHECK (probability IS NULL OR (probability >= 0 AND probability <= 1)),
    CONSTRAINT valid_satisfaction CHECK (client_satisfaction IS NULL OR (client_satisfaction >= 1 AND client_satisfaction <= 10))
);

-- Add reference to won deal in leads (circular dependency)
ALTER TABLE leads ADD COLUMN won_deal_id uuid REFERENCES deals(id);

-- Add AI opportunity source reference to properties/companies/contacts (circular)
ALTER TABLE properties ADD COLUMN source_ai_opportunity_id uuid REFERENCES ai_opportunities(id);
ALTER TABLE companies ADD COLUMN source_ai_opportunity_id uuid REFERENCES ai_opportunities(id);
ALTER TABLE contacts ADD COLUMN source_ai_opportunity_id uuid REFERENCES ai_opportunities(id);

-- =====================================================================================
-- STEP 9: SUPPORTING TABLES
-- =====================================================================================

-- User deal involvement tracking
CREATE TABLE user_deal_involvement (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id uuid NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    costar_lease_deal_id integer REFERENCES extracted_lease_deals(costar_lease_deal_id),
    costar_sale_id integer, -- References extracted_sale_transactions when created
    involvement_type varchar(50) NOT NULL,
    commission_earned decimal(12,2),
    commission_split decimal(5,2),
    relationship_strength integer,
    deal_satisfaction integer,
    referral_source varchar(255),
    deal_notes text,
    follow_up_opportunities jsonb NOT NULL DEFAULT '[]',
    client_retention boolean DEFAULT false,
    deal_complexity varchar(50),
    negotiation_duration_days integer,
    obstacles_overcome jsonb NOT NULL DEFAULT '[]',
    success_factors jsonb NOT NULL DEFAULT '[]',
    lessons_learned text,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT user_deal_type_check CHECK (
        (costar_lease_deal_id IS NOT NULL AND costar_sale_id IS NULL) OR
        (costar_lease_deal_id IS NULL AND costar_sale_id IS NOT NULL)
    ),
    CONSTRAINT involvement_type_check CHECK (involvement_type IN (
        'tenant_rep', 'landlord_rep', 'buyer_rep', 'seller_rep', 'dual_agency'
    )),
    CONSTRAINT valid_relationship_strength CHECK (
        relationship_strength IS NULL OR 
        (relationship_strength >= 1 AND relationship_strength <= 10)
    ),
    CONSTRAINT valid_satisfaction CHECK (
        deal_satisfaction IS NULL OR 
        (deal_satisfaction >= 1 AND deal_satisfaction <= 10)
    ),
    CONSTRAINT valid_complexity CHECK (deal_complexity IN ('Simple', 'Moderate', 'Complex'))
);

-- Communication templates (depends on teams and users)
CREATE TABLE communication_templates (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    template_name varchar(255) NOT NULL,
    template_type text NOT NULL,
    workflow_category text,
    provider text NOT NULL,
    provider_template_id varchar(100),
    subject_line varchar(255),
    content text NOT NULL,
    variables jsonb NOT NULL DEFAULT '{}',
    personalization_rules jsonb NOT NULL DEFAULT '{}',
    design_config jsonb NOT NULL DEFAULT '{}',
    usage_count integer NOT NULL DEFAULT 0,
    performance_metrics jsonb NOT NULL DEFAULT '{}',
    a_b_variants jsonb NOT NULL DEFAULT '{}',
    best_performing_variant varchar(50),
    approval_status text NOT NULL DEFAULT 'draft',
    approved_by uuid REFERENCES users(id),
    approved_at timestamptz,
    last_used_at timestamptz,
    tags text[] NOT NULL DEFAULT '{}',
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_template_type CHECK (template_type IN ('email', 'sms', 'call_script')),
    CONSTRAINT valid_provider CHECK (provider IN ('resend', 'twilio', 'manual')),
    CONSTRAINT valid_approval_status CHECK (approval_status IN ('draft', 'approved', 'archived'))
);

-- Communication campaigns (depends on teams, users, ai_agents, leads, templates)
CREATE TABLE communication_campaigns (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    created_by uuid NOT NULL REFERENCES users(id),
    ai_agent_id uuid REFERENCES ai_agents(id),
    lead_id uuid REFERENCES leads(id),
    campaign_name varchar(255) NOT NULL,
    campaign_type text NOT NULL,
    workflow_type text,
    target_contacts uuid[] NOT NULL DEFAULT '{}',
    sequence_config jsonb NOT NULL DEFAULT '{}',
    status text NOT NULL DEFAULT 'draft',
    total_steps integer NOT NULL DEFAULT 0,
    current_step integer NOT NULL DEFAULT 0,
    contacts_enrolled integer NOT NULL DEFAULT 0,
    contacts_completed integer NOT NULL DEFAULT 0,
    contacts_responded integer NOT NULL DEFAULT 0,
    contacts_opted_out integer NOT NULL DEFAULT 0,
    performance_metrics jsonb NOT NULL DEFAULT '{}',
    budget_allocated decimal(10,2),
    actual_cost decimal(10,2) NOT NULL DEFAULT 0,
    roi_target decimal(5,2),
    actual_roi decimal(5,2),
    automation_rules jsonb NOT NULL DEFAULT '{}',
    personalization_data jsonb NOT NULL DEFAULT '{}',
    a_b_test_config jsonb NOT NULL DEFAULT '{}',
    started_at timestamptz,
    completed_at timestamptz,
    next_action_at timestamptz,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_campaign_type CHECK (campaign_type IN ('email_sequence', 'sms_sequence', 'mixed_channel')),
    CONSTRAINT valid_status CHECK (status IN ('draft', 'active', 'paused', 'completed', 'cancelled')),
    CONSTRAINT valid_steps CHECK (current_step >= 0 AND current_step <= total_steps),
    CONSTRAINT valid_roi CHECK (roi_target IS NULL OR roi_target >= -1)
);

-- Communication logs (depends on teams, users, ai_agents, contacts, leads, campaigns, templates)
CREATE TABLE communication_logs (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    user_id uuid REFERENCES users(id),
    ai_agent_id uuid REFERENCES ai_agents(id),
    contact_id uuid REFERENCES contacts(id),
    lead_id uuid REFERENCES leads(id),
    campaign_id uuid REFERENCES communication_campaigns(id),
    template_id uuid REFERENCES communication_templates(id),
    communication_type text NOT NULL,
    provider text NOT NULL,
    provider_message_id varchar(255),
    subject varchar(255),
    content text,
    recipient_data jsonb NOT NULL DEFAULT '{}',
    send_status text NOT NULL DEFAULT 'pending',
    delivery_status text,
    engagement_data jsonb NOT NULL DEFAULT '{}',
    response_data jsonb NOT NULL DEFAULT '{}',
    cost decimal(6,4),
    costar_context jsonb NOT NULL DEFAULT '{}',
    scheduled_at timestamptz,
    sent_at timestamptz,
    delivered_at timestamptz,
    opened_at timestamptz,
    clicked_at timestamptz,
    replied_at timestamptz,
    error_message text,
    retry_count integer NOT NULL DEFAULT 0,
    automation_triggered boolean NOT NULL DEFAULT false,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_communication_type CHECK (communication_type IN ('email', 'sms', 'call', 'voicemail')),
    CONSTRAINT valid_provider CHECK (provider IN ('resend', 'twilio', 'manual')),
    CONSTRAINT valid_send_status CHECK (send_status IN ('pending', 'sent', 'delivered', 'failed', 'bounced')),
    CONSTRAINT valid_retry_count CHECK (retry_count >= 0 AND retry_count <= 5)
);

-- Documents (depends on teams and users)
CREATE TABLE documents (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    uploaded_by uuid NOT NULL REFERENCES users(id),
    entity_type text NOT NULL,
    entity_id uuid NOT NULL,
    file_name varchar(255) NOT NULL,
    file_size integer NOT NULL,
    mime_type varchar(100) NOT NULL,
    storage_path text NOT NULL,
    document_category text,
    title varchar(255),
    description text,
    tags text[] NOT NULL DEFAULT '{}',
    is_confidential boolean NOT NULL DEFAULT false,
    access_permissions jsonb NOT NULL DEFAULT '{}',
    version_number integer NOT NULL DEFAULT 1,
    previous_version_id uuid REFERENCES documents(id),
    download_count integer NOT NULL DEFAULT 0,
    last_accessed_at timestamptz,
    deleted_at timestamptz,
    is_active boolean NOT NULL DEFAULT true,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_entity_type CHECK (entity_type IN ('property', 'company', 'contact', 'lead', 'deal')),
    CONSTRAINT valid_file_size CHECK (file_size > 0),
    CONSTRAINT valid_version CHECK (version_number > 0)
);

-- Activities audit trail (depends on teams, users, ai_agents)
CREATE TABLE activities (
    id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
    team_id uuid NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
    user_id uuid REFERENCES users(id),
    ai_agent_id uuid REFERENCES ai_agents(id),
    action_type text NOT NULL,
    entity_type text NOT NULL,
    entity_id uuid NOT NULL,
    description text NOT NULL,
    metadata jsonb NOT NULL DEFAULT '{}',
    ip_address inet,
    user_agent text,
    is_system_generated boolean NOT NULL DEFAULT false,
    created_at timestamptz NOT NULL DEFAULT now(),
    
    -- Constraints
    CONSTRAINT valid_action_type CHECK (action_type IN (
        'created', 'updated', 'deleted', 'viewed', 'downloaded', 'shared',
        'contacted', 'scheduled', 'completed', 'opportunity_identified', 
        'deal_advanced', 'alert_triggered', 'automation_executed'
    )),
    CONSTRAINT valid_entity_type CHECK (entity_type IN (
        'property', 'company', 'contact', 'lead', 'deal', 'campaign', 'opportunity'
    ))
);

-- =====================================================================================
-- AUTOMATED FUNCTIONS AND TRIGGERS
-- =====================================================================================

-- Function to update updated_at timestamps
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = now();
    IF TG_TABLE_NAME IN ('properties', 'companies', 'contacts', 'leads', 'deals') THEN
        NEW.last_modified_by = auth.uid();
    END IF;
    RETURN NEW;
END;
$$ language 'plpgsql' SECURITY DEFINER;

-- Apply updated_at triggers to all main tables
CREATE TRIGGER update_teams_updated_at BEFORE UPDATE ON teams FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_properties_updated_at BEFORE UPDATE ON properties FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_companies_updated_at BEFORE UPDATE ON companies FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_contacts_updated_at BEFORE UPDATE ON contacts FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_leads_updated_at BEFORE UPDATE ON leads FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_deals_updated_at BEFORE UPDATE ON deals FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Function to log activities
CREATE OR REPLACE FUNCTION log_entity_activity()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO activities (
        team_id,
        user_id,
        action_type,
        entity_type,
        entity_id,
        description,
        metadata,
        is_system_generated
    ) VALUES (
        COALESCE(NEW.team_id, OLD.team_id),
        COALESCE(NEW.created_by, NEW.last_modified_by, OLD.created_by),
        CASE 
            WHEN TG_OP = 'INSERT' THEN 'created'
            WHEN TG_OP = 'UPDATE' AND NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL THEN 'deleted'
            WHEN TG_OP = 'UPDATE' THEN 'updated'
            ELSE 'unknown'
        END,
        TG_TABLE_NAME::text,
        COALESCE(NEW.id, OLD.id),
        CASE TG_OP
            WHEN 'INSERT' THEN format('%s created', TG_TABLE_NAME)
            WHEN 'UPDATE' THEN format('%s updated', TG_TABLE_NAME)
            ELSE format('%s action', TG_TABLE_NAME)
        END,
        jsonb_build_object(
            'operation', TG_OP,
            'table', TG_TABLE_NAME,
            'timestamp', now(),
            'user_id', auth.uid()
        ),
        false
    );
    RETURN COALESCE(NEW, OLD);
END;
$$ language 'plpgsql' SECURITY DEFINER;

-- Apply activity logging to main entities
CREATE TRIGGER log_property_activity AFTER INSERT OR UPDATE ON properties FOR EACH ROW EXECUTE FUNCTION log_entity_activity();
CREATE TRIGGER log_company_activity AFTER INSERT OR UPDATE ON companies FOR EACH ROW EXECUTE FUNCTION log_entity_activity();
CREATE TRIGGER log_contact_activity AFTER INSERT OR UPDATE ON contacts FOR EACH ROW EXECUTE FUNCTION log_entity_activity();
CREATE TRIGGER log_lead_activity AFTER INSERT OR UPDATE ON leads FOR EACH ROW EXECUTE FUNCTION log_entity_activity();
CREATE TRIGGER log_deal_activity AFTER INSERT OR UPDATE ON deals FOR EACH ROW EXECUTE FUNCTION log_entity_activity();

-- =====================================================================================
-- STRATEGIC INDEXES FOR PERFORMANCE
-- =====================================================================================

-- Team and user indexes
CREATE INDEX idx_teams_active ON teams (team_type, subscription_status) WHERE deleted_at IS NULL;
CREATE INDEX idx_users_team ON users (team_id, role, user_type) WHERE deleted_at IS NULL;
CREATE INDEX idx_team_members_active ON team_members (team_id, role) WHERE is_active = true;

-- CoStar data indexes (for admin team queries)
CREATE INDEX idx_extracted_properties_main ON extracted_properties (costar_property_id, extraction_date DESC, property_type_id);
CREATE INDEX idx_tenant_roster_expirations ON extracted_tenant_roster (lease_expiration_date, is_anchor_tenant, area_occupied_sf DESC);
CREATE INDEX idx_financial_distress ON extracted_financial_data (noi_growth_rate, financial_health_score, expense_ratio DESC);
CREATE INDEX idx_extracted_spaces_available ON extracted_spaces (costar_property_id, occupancy_status, available_date);

-- CRM active record indexes (soft delete optimized)
CREATE INDEX idx_properties_active ON properties (team_id, property_type, created_at DESC) WHERE deleted_at IS NULL;
CREATE INDEX idx_companies_active ON companies (team_id, company_type, relationship_strength DESC) WHERE deleted_at IS NULL;
CREATE INDEX idx_contacts_active ON contacts (team_id, relationship_strength DESC, decision_maker_level DESC) WHERE deleted_at IS NULL;
CREATE INDEX idx_leads_active ON leads (team_id, status, assigned_user_id, next_action_date) WHERE deleted_at IS NULL;
CREATE INDEX idx_deals_active ON deals (team_id, stage, assigned_user_id, expected_close_date) WHERE deleted_at IS NULL;

-- Auto-population tracking indexes
CREATE INDEX idx_auto_created_properties ON properties (team_id, auto_created_from_ai, created_at DESC) WHERE auto_created_from_ai = true;
CREATE INDEX idx_auto_created_companies ON companies (team_id, auto_created_from_ai, created_at DESC) WHERE auto_created_from_ai = true;
CREATE INDEX idx_auto_created_contacts ON contacts (team_id, auto_created_from_ai, created_at DESC) WHERE auto_created_from_ai = true;

-- CoStar linkage indexes (for sync operations)
CREATE INDEX idx_property_costar_link ON properties (source_costar_property_id) WHERE source_costar_property_id IS NOT NULL;
CREATE INDEX idx_company_costar_link ON companies (source_costar_company_id) WHERE source_costar_company_id IS NOT NULL;
CREATE INDEX idx_contact_costar_link ON contacts (source_costar_contact_id) WHERE source_costar_contact_id IS NOT NULL;

-- AI workflow indexes
CREATE INDEX idx_ai_opportunities_workflow ON ai_opportunities (workflow_type, confidence_score DESC, status, identified_date DESC);
CREATE INDEX idx_ai_opportunities_conversion ON ai_opportunities (target_user_id, auto_convert_eligible, expires_at) WHERE status = 'identified';

-- Communication performance indexes
CREATE INDEX idx_communication_performance ON communication_logs (team_id, campaign_id, sent_at DESC, communication_type);
CREATE INDEX idx_communication_engagement ON communication_logs (contact_id, replied_at DESC) WHERE replied_at IS NOT NULL;

-- User relationship indexes
CREATE INDEX idx_user_deal_history ON user_deal_involvement (user_id, involvement_type, created_at DESC);
CREATE INDEX idx_user_commission_history ON user_deal_involvement (user_id, commission_earned DESC) WHERE commission_earned IS NOT NULL;

-- GIN indexes for JSON searches
CREATE INDEX idx_properties_amenities_gin ON properties USING gin (amenities);
CREATE INDEX idx_companies_specializations_gin ON companies USING gin (specializations);
CREATE INDEX idx_contacts_tags_gin ON contacts USING gin (tags);
CREATE INDEX idx_leads_workflow_metadata_gin ON leads USING gin (workflow_metadata);

-- Text search indexes
CREATE INDEX idx_properties_text_search ON properties USING gin (to_tsvector('english', name || ' ' || COALESCE(property_description, '')));
CREATE INDEX idx_companies_text_search ON companies USING gin (to_tsvector('english', name || ' ' || COALESCE(business_description, '')));

-- =====================================================================================
-- ROW LEVEL SECURITY (RLS) POLICIES
-- =====================================================================================

-- Enable RLS on all tables
ALTER TABLE teams ENABLE ROW LEVEL SECURITY;
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE team_members ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_properties ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_tenant_roster ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_spaces ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_financial_data ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_contacts ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_lease_deals ENABLE ROW LEVEL SECURITY;
ALTER TABLE extracted_market_analytics ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_deal_involvement ENABLE ROW LEVEL SECURITY;
ALTER TABLE ai_agents ENABLE ROW LEVEL SECURITY;
ALTER TABLE ai_opportunities ENABLE ROW LEVEL SECURITY;
ALTER TABLE properties ENABLE ROW LEVEL SECURITY;
ALTER TABLE companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE contacts ENABLE ROW LEVEL SECURITY;
ALTER TABLE spaces ENABLE ROW LEVEL SECURITY;
ALTER TABLE leads ENABLE ROW LEVEL SECURITY;
ALTER TABLE deals ENABLE ROW LEVEL SECURITY;
ALTER TABLE communication_campaigns ENABLE ROW LEVEL SECURITY;
ALTER TABLE communication_templates ENABLE ROW LEVEL SECURITY;
ALTER TABLE communication_logs ENABLE ROW LEVEL SECURITY;
ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
ALTER TABLE activities ENABLE ROW LEVEL SECURITY;

-- =====================================================================================
-- ADMIN TEAM ACCESS TO COSTAR DATA (Highest Security)
-- =====================================================================================

-- Teams access (admin team can access their own team)
CREATE POLICY admin_team_access ON teams
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM auth.users au
            JOIN users u ON au.id = u.id
            WHERE u.id = auth.uid() 
            AND u.user_type = 'admin_team'
            AND u.team_id = teams.id
        )
    );

-- Standard teams can access their own team
CREATE POLICY standard_team_access ON teams
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = teams.id
        )
    );

-- Users can access team members and their own profile
CREATE POLICY users_team_access ON users
    FOR ALL USING (
        auth.uid() = id OR
        EXISTS (
            SELECT 1 FROM team_members tm
            WHERE tm.user_id = auth.uid()
            AND tm.team_id = users.team_id
            AND tm.is_active = true
        )
    );

-- Team member access
CREATE POLICY team_members_access ON team_members
    FOR ALL USING (
        user_id = auth.uid() OR
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = team_members.team_id
            AND users.role IN ('admin', 'broker')
        )
    );

-- COSTAR DATA ACCESS - ADMIN TEAM ONLY
CREATE POLICY admin_costar_properties ON extracted_properties
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_costar_tenants ON extracted_tenant_roster
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_costar_spaces ON extracted_spaces
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_costar_financial ON extracted_financial_data
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level = 'full'
        )
    );

CREATE POLICY admin_costar_companies ON extracted_companies
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_costar_contacts ON extracted_contacts
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_costar_deals ON extracted_lease_deals
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

CREATE POLICY admin_market_analytics ON extracted_market_analytics
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
            AND users.costar_access_level IN ('basic', 'full')
        )
    );

-- AI intelligence - Admin team can manage, others can see their opportunities
CREATE POLICY admin_ai_agents ON ai_agents
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
        )
    );

CREATE POLICY user_ai_opportunities ON ai_opportunities
    FOR ALL USING (
        target_user_id = auth.uid() OR
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid() 
            AND users.user_type = 'admin_team'
        )
    );

-- =====================================================================================
-- TEAM ISOLATION FOR STANDARD CRM DATA
-- =====================================================================================

-- Standard CRM tables - team isolation
CREATE POLICY team_properties_access ON properties
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = properties.team_id
        )
    );

CREATE POLICY team_companies_access ON companies
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = companies.team_id
        )
    );

CREATE POLICY team_contacts_access ON contacts
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = contacts.team_id
        )
    );

CREATE POLICY team_spaces_access ON spaces
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = spaces.team_id
        )
    );

CREATE POLICY team_leads_access ON leads
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = leads.team_id
        )
    );

CREATE POLICY team_deals_access ON deals
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = deals.team_id
        )
    );

-- Communication access (team isolation)
CREATE POLICY team_communication_campaigns ON communication_campaigns
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = communication_campaigns.team_id
        )
    );

CREATE POLICY team_communication_templates ON communication_templates
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = communication_templates.team_id
        )
    );

CREATE POLICY team_communication_logs ON communication_logs
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = communication_logs.team_id
        )
    );

-- Documents and activities (team isolation)
CREATE POLICY team_documents_access ON documents
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = documents.team_id
        )
    );

CREATE POLICY team_activities_access ON activities
    FOR ALL USING (
        EXISTS (
            SELECT 1 FROM users 
            WHERE users.id = auth.uid()
            AND users.team_id = activities.team_id
        )
    );

-- User deal involvement (users can only see their own involvement)
CREATE POLICY user_deal_involvement_access ON user_deal_involvement
    FOR ALL USING (user_id = auth.uid());

-- =====================================================================================
-- UTILITY FUNCTIONS FOR MAINTENANCE
-- =====================================================================================

-- Function to clean up expired opportunities
CREATE OR REPLACE FUNCTION cleanup_expired_opportunities()
RETURNS integer AS $$
DECLARE
    cleanup_count integer;
BEGIN
    UPDATE ai_opportunities 
    SET is_active = false, updated_at = now()
    WHERE expires_at < now() 
    AND status = 'identified' 
    AND is_active = true;
    
    GET DIAGNOSTICS cleanup_count = ROW_COUNT;
    RETURN cleanup_count;
END;
$$ language 'plpgsql' SECURITY DEFINER;

-- Function to update team usage statistics
CREATE OR REPLACE FUNCTION update_team_usage_stats(team_uuid uuid)
RETURNS jsonb AS $$
DECLARE
    usage_stats jsonb;
BEGIN
    SELECT jsonb_build_object(
        'users', (SELECT count(*) FROM users WHERE team_id = team_uuid AND deleted_at IS NULL),
        'properties', (SELECT count(*) FROM properties WHERE team_id = team_uuid AND deleted_at IS NULL),
        'companies', (SELECT count(*) FROM companies WHERE team_id = team_uuid AND deleted_at IS NULL),
        'contacts', (SELECT count(*) FROM contacts WHERE team_id = team_uuid AND deleted_at IS NULL),
        'leads', (SELECT count(*) FROM leads WHERE team_id = team_uuid AND deleted_at IS NULL),
        'deals', (SELECT count(*) FROM deals WHERE team_id = team_uuid AND deleted_at IS NULL),
        'campaigns', (SELECT count(*) FROM communication_campaigns WHERE team_id = team_uuid AND deleted_at IS NULL),
        'last_updated', now()
    ) INTO usage_stats;
    
    UPDATE teams 
    SET usage_stats = usage_stats, updated_at = now()
    WHERE id = team_uuid;
    
    RETURN usage_stats;
END;
$$ language 'plpgsql' SECURITY DEFINER;

-- Function to validate schema health
CREATE OR REPLACE FUNCTION validate_schema_health()
RETURNS jsonb AS $$
DECLARE
    health_report jsonb;
    orphaned_records integer := 0;
BEGIN
    -- Check for orphaned records
    SELECT count(*) INTO orphaned_records
    FROM properties p
    WHERE p.owner_company_id IS NOT NULL 
    AND NOT EXISTS (SELECT 1 FROM companies c WHERE c.id = p.owner_company_id AND c.deleted_at IS NULL);
    
    -- Build health report
    SELECT jsonb_build_object(
        'timestamp', now(),
        'orphaned_records', orphaned_records,
        'tables_with_rls', (
            SELECT count(*) 
            FROM pg_policies 
            WHERE schemaname = 'public'
        ),
        'active_teams', (SELECT count(*) FROM teams WHERE deleted_at IS NULL),
        'active_users', (SELECT count(*) FROM users WHERE deleted_at IS NULL),
        'costar_properties', (SELECT count(*) FROM extracted_properties WHERE is_active = true),
        'ai_opportunities_pending', (SELECT count(*) FROM ai_opportunities WHERE status = 'identified'),
        'status', CASE WHEN orphaned_records = 0 THEN 'healthy' ELSE 'needs_attention' END
    ) INTO health_report;
    
    RETURN health_report;
END;
$$ language 'plpgsql' SECURITY DEFINER;

-- =====================================================================================
-- INITIAL REFERENCE DATA
-- =====================================================================================

-- Create default admin team
INSERT INTO teams (
    id, 
    name, 
    slug, 
    team_type, 
    costar_data_access, 
    ai_features_enabled, 
    subscription_tier, 
    subscription_status,
    max_users,
    max_properties,
    max_leads
) VALUES (
    '00000000-0000-0000-0000-000000000001',
    'Admin Team (Lee & Associates)', 
    'admin-team',
    'admin_team',
    true,
    true,
    'enterprise',
    'active',
    50,
    100000,
    500000
) ON CONFLICT (id) DO NOTHING;

-- =====================================================================================
-- TABLE COMMENTS FOR DOCUMENTATION
-- =====================================================================================

COMMENT ON TABLE teams IS 'Multi-tenant team/company structure with subscription management';
COMMENT ON TABLE users IS 'User profiles extending Supabase auth with team and role management';
COMMENT ON TABLE extracted_properties IS 'CoStar property data extracted via PyDoll automation - Admin team only';
COMMENT ON TABLE extracted_tenant_roster IS 'Current tenant data with lease expirations - Core of lease expiration workflow';
COMMENT ON TABLE extracted_financial_data IS 'Property financial performance data for landlord pain point detection';
COMMENT ON TABLE ai_agents IS 'Virtual broker agents specializing in workflow execution';
COMMENT ON TABLE ai_opportunities IS 'AI-identified opportunities using CoStar intelligence analysis';
COMMENT ON TABLE properties IS 'User-managed properties with auto-population from CoStar data';
COMMENT ON TABLE companies IS 'User-managed companies with CoStar intelligence enhancement';
COMMENT ON TABLE contacts IS 'Contact management with relationship intelligence';
COMMENT ON TABLE spaces IS 'Space-level management with CoStar integration';
COMMENT ON TABLE leads IS 'Lead pipeline with AI scoring and CoStar intelligence integration';
COMMENT ON TABLE deals IS 'Transaction pipeline with comprehensive tracking';
COMMENT ON TABLE user_deal_involvement IS 'Track user involvement in historical deals for relationship intelligence';
COMMENT ON TABLE communication_campaigns IS 'Multi-channel communication automation';
COMMENT ON TABLE communication_logs IS 'Detailed communication tracking and engagement analytics';

-- =====================================================================================
-- SCHEMA VALIDATION
-- =====================================================================================

-- Validate schema deployment
DO $$ 
DECLARE
    table_count integer;
    policy_count integer;
    index_count integer;
BEGIN
    SELECT count(*) INTO table_count FROM information_schema.tables WHERE table_schema = 'public';
    SELECT count(*) INTO policy_count FROM pg_policies WHERE schemaname = 'public';
    SELECT count(*) INTO index_count FROM pg_indexes WHERE schemaname = 'public';
    
    RAISE NOTICE 'FlowAI Schema Deployment Complete:';
    RAISE NOTICE '- Tables created: %', table_count;
    RAISE NOTICE '- RLS policies: %', policy_count;  
    RAISE NOTICE '- Indexes created: %', index_count;
    RAISE NOTICE '- Security: Enterprise-grade RLS enabled';
    RAISE NOTICE '- Performance: Strategic indexes applied';
    RAISE NOTICE '- Audit: Activity logging active';
    RAISE NOTICE '- Ready for production use';
END $$;

-- =====================================================================================
-- SCHEMA DEPLOYMENT COMPLETE
-- 
-- Features Implemented:
-- ✅ Multi-tenant SaaS with team isolation
-- ✅ Admin team access to CoStar intelligence  
-- ✅ AI agent workflow automation
-- ✅ Auto-population from CoStar data
-- ✅ Comprehensive audit trails
-- ✅ Enterprise-grade security
-- ✅ Performance-optimized indexes
-- ✅ Data integrity constraints
-- ✅ Soft delete pattern
-- ✅ Communication infrastructure
-- 
-- Ready for FlowAI production deployment!
-- =====================================================================================