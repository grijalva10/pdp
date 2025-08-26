# AI Service Overview
## AI Agent Intelligence Engine for FlowAI - CoStar Data Reality

### Service Purpose
The AI Service is the "brain" of the FlowAI platform - a Python-based intelligence engine that analyzes comprehensive CoStar data extracted via PyDoll to identify predictive opportunities, execute specialized workflows, and power AI agents that work as virtual brokers for any user's team.

### Core Philosophy
Transform comprehensive CoStar intelligence into actionable revenue opportunities by deploying 22 specialized AI agents, each functioning as virtual team members with expertise in specific revenue-generating workflows using tenant rosters, lease expirations, financial performance, stacking plans, demographics, market analytics, and transaction comparables.

---

## Architecture Overview

```
PyDoll Extracted Data (Supabase) → AI Python Server → AI Opportunities → FlowAI App
                                        ↓
                              22 AI Agents Analyzing CoStar Data 24/7
                                        ↓
                           Predictive Leads + Communication Automation
```

### Service Responsibilities
1. **Comprehensive CoStar Data Analysis**: Process 15+ CoStar data sources including tenant rosters, financial performance, stacking plans, demographics, market analytics, and transaction comparables
2. **AI Agent Management**: Deploy and manage 22 specialized virtual brokers with user-agnostic analysis
3. **Opportunity Identification**: Generate high-confidence leads using comprehensive CoStar intelligence
4. **Auto-Population Orchestration**: Automatically create CRM records from CoStar data when opportunities convert to leads
5. **Workflow Execution**: Automate 22 revenue workflows with real data patterns and user relationship context
6. **Communication Orchestration**: Trigger campaigns based on CoStar signals and user relationship history
7. **Performance Optimization**: Learn from outcomes and optimize agent parameters dynamically

---

## Enhanced CoStar Data Intelligence

### **15+ CoStar Data Sources Available**
- **extracted_properties** - Building specifications, amenities, financial basics
- **extracted_tenant_roster** - Current tenants with lease expirations and renewal probabilities  
- **extracted_spaces** - Space-level availability, rent rates, and conditions
- **extracted_financial_data** - Comprehensive NOI, expenses, and performance metrics
- **extracted_stacking_plans** - Historical tenant movement patterns for prediction
- **extracted_demographics** - 3-mile radius demographic and economic data
- **extracted_transportation** - Transit scores, accessibility, and commute patterns
- **extracted_lease_comparables** - Market positioning and comparable lease data
- **extracted_sale_comparables** - Investment analysis and pricing intelligence
- **extracted_dcf_analysis** - Cash flow forecasting and investment modeling
- **extracted_market_analytics** - Market conditions, trends, and cycle positioning
- **extracted_amenities** - Property features and competitive advantages
- **user_deal_involvement** - User-specific relationship and deal history

---

## AI Agent Specializations (Using Complete CoStar Data)

### **22 Virtual Brokers - Each Analyzing Comprehensive CoStar Intelligence**

#### **Lease-Focused Agents (Using extracted_tenant_roster)**

1. **LeaseBot** - `lease_expiration_goldmine`
   **Data Sources**: `extracted_tenant_roster`, `extracted_lease_deals`
   **Analysis**: 
   ```python
   def analyze_lease_expirations(self, tenant_data):
       target_expirations = []
       
       for tenant in tenant_data:
           months_until_expiry = calculate_months_until(tenant['lease_expiration_date'])
           
           if 12 <= months_until_expiry <= 24:
               opportunity_score = self.calculate_lease_opportunity_score(
                   area_sf=tenant['area_occupied_sf'],
                   is_anchor=tenant['is_anchor_tenant'],
                   renewal_prob=tenant['renewal_probability'],
                   current_rent=tenant['rent_per_sf'],
                   market_rent=get_market_rent(tenant['costar_property_id'])
               )
               
               target_expirations.append({
                   'tenant': tenant,
                   'opportunity_score': opportunity_score,
                   'revenue_potential': estimate_commission(tenant['area_occupied_sf']),
                   'relationship_advantage': check_jeff_history(tenant)
               })
       
       return sorted(target_expirations, key=lambda x: x['opportunity_score'], reverse=True)
   ```

2. **UpsizeBot** - `tenant_upsizing_downsizing`
   **Data Sources**: `extracted_tenant_roster`, `extracted_companies`
   **Analysis**:
   ```python
   def detect_space_change_signals(self, tenant_roster, company_data):
       space_change_opportunities = []
       
       for tenant in tenant_roster:
           company = find_company_data(tenant['tenant_name'], company_data)
           
           if company:
               # Analyze expansion signals
               expansion_score = analyze_expansion_indicators(
                   employee_trend=company.get('employee_trend'),
                   revenue_growth=company.get('annual_revenue'),
                   space_utilization=calculate_space_utilization(tenant),
                   lease_timing=tenant['lease_expiration_date']
               )
               
               if expansion_score >= 70:
                   space_change_opportunities.append({
                       'tenant': tenant,
                       'expansion_probability': expansion_score,
                       'space_change_type': 'upsizing',
                       'timeline': calculate_move_timeline(tenant)
                   })
       
       return space_change_opportunities
   ```

#### **Financial Intelligence Agents (Using extracted_financial_data)**

3. **LandlordPainBot** - `landlord_pain_point_scanner`
   **Data Sources**: `extracted_financial_data`, `extracted_properties`
   **Analysis**:
   ```python
   def identify_distressed_landlords(self, financial_data, property_data):
       distressed_properties = []
       
       for financial in financial_data:
           pain_indicators = {
               'declining_noi': financial['noi_growth_rate'] < -5,
               'high_expenses': financial['expense_ratio'] > 0.65,
               'vacancy_issues': financial['occupancy_rate'] < 0.85,
               'debt_coverage': financial.get('debt_service', 0) / financial.get('net_operating_income', 1) > 1.2,
               'below_market_rent': check_below_market_rent(financial['costar_property_id']),
               'deferred_maintenance': detect_maintenance_issues(financial)
           }
           
           pain_score = calculate_pain_score(pain_indicators)
           
           if pain_score >= 60:  # Significant distress
               distressed_properties.append({
                   'property_id': financial['costar_property_id'],
                   'pain_score': pain_score,
                   'pain_indicators': pain_indicators,
                   'opportunity_type': 'listing_acquisition',
                   'urgency': classify_urgency(pain_score)
               })
       
       return distressed_properties
   ```

#### **Market Intelligence Agents (Using extracted_market_analytics)**

4. **TimingBot** - `market_timing_advisory`
   **Data Sources**: `extracted_market_analytics`, `extracted_financial_data`
   **Analysis**:
   ```python
   def analyze_market_timing(self, market_data, property_financials):
       timing_opportunities = []
       
       for market in market_data:
           # Analyze market cycle position
           cycle_position = determine_market_cycle(
               vacancy_trend=market['vacancy_rate_yoy_change'],
               rent_growth=market['asking_rent_yoy_change'],
               construction_pipeline=market['under_construction_sf'],
               absorption_rate=market['net_absorption_sf']
           )
           
           # Find properties optimally positioned for timing
           optimal_timing_properties = [
               prop for prop in property_financials
               if is_optimal_market_timing(prop, cycle_position)
           ]
           
           for prop in optimal_timing_properties:
               timing_opportunities.append({
                   'property_id': prop['costar_property_id'],
                   'market_cycle': cycle_position,
                   'timing_advantage': calculate_timing_advantage(prop, market),
                   'recommended_action': suggest_timing_strategy(prop, cycle_position)
               })
       
       return timing_opportunities
   ```

#### **Competitive Intelligence Agents (Using extracted_broker_performance)**

5. **BrokerReplaceBot** - `underperforming_broker_replacement`
   **Data Sources**: `extracted_broker_performance`, `extracted_spaces`
   **Analysis**:
   ```python
   def identify_broker_replacement_opportunities(self, broker_data, listing_data):
       replacement_opportunities = []
       
       for listing in listing_data:
           if listing['occupancy_status'] == 'Available':
               listing_broker = listing.get('listing_broker_info', {})
               broker_name = listing_broker.get('name')
               
               if broker_name:
                   broker_performance = find_broker_performance(broker_name, broker_data)
                   
                   if broker_performance:
                       # Analyze performance indicators
                       performance_issues = {
                           'high_days_on_market': listing.get('listed_duration', 0) > 180,
                           'below_average_velocity': broker_performance['average_days_to_lease'] > market_average,
                           'low_market_share': broker_performance['market_share_percentage'] < 2.0,
                           'declining_performance': analyze_performance_trend(broker_performance)
                       }
                       
                       if sum(performance_issues.values()) >= 2:  # Multiple issues
                           replacement_opportunities.append({
                               'property_id': listing['costar_property_id'],
                               'underperforming_broker': broker_name,
                               'performance_issues': performance_issues,
                               'replacement_probability': calculate_replacement_probability(performance_issues),
                               'approach_strategy': suggest_replacement_approach(listing, broker_performance)
                           })
       
       return replacement_opportunities
   ```

---

## Technical Implementation

### **Core Technologies**
- **Python 3.11+** - Primary language
- **FastAPI** - REST API framework
- **SQLAlchemy** - Database ORM with Supabase
- **Pydantic** - Data validation and serialization
- **Celery** - Background task processing
- **Redis** - Task queue and caching
- **Supabase Client** - Database connectivity
- **OpenAI/Claude API** - Large language models
- **Pandas/NumPy** - Data analysis and processing
- **Scikit-learn** - Machine learning models

### **Service Architecture**

```python
ai_service/
├── main.py                    # FastAPI application entry
├── agents/                    # AI agent implementations  
│   ├── base_agent.py         # Base agent class with CoStar data methods
│   ├── lease_bot.py          # Lease expiration specialist
│   ├── landlord_pain_bot.py  # Financial distress specialist
│   ├── broker_replace_bot.py # Competitive intelligence specialist
│   ├── timing_bot.py         # Market timing specialist
│   └── ...                   # 18 other specialized agents
├── models/                   # Data models matching CoStar schema
│   ├── costar_models.py      # CoStar data structures
│   ├── opportunities.py      # Opportunity data models
│   ├── predictions.py        # Market prediction models
│   └── performance.py        # Agent performance tracking
├── services/                 # Business logic services
│   ├── costar_analyzer.py    # CoStar data analysis engine
│   ├── opportunity_scorer.py # AI scoring algorithms
│   ├── workflow_engine.py    # 22 workflow execution
│   └── communication_trigger.py # Campaign automation
├── data/                     # Data access layer
│   ├── supabase_client.py    # Database client
│   ├── costar_queries.py     # CoStar data queries
│   └── cache_manager.py      # Data caching
├── tasks/                    # Background processing
│   ├── daily_analysis.py     # Daily CoStar data analysis
│   ├── agent_scheduler.py    # Agent execution scheduling
│   └── performance_calc.py   # Performance calculations
├── utils/                    # Utility functions
│   ├── costar_helpers.py     # CoStar data processing
│   ├── ai_models.py          # LLM integrations
│   └── scoring_algorithms.py # Opportunity scoring
└── config/                   # Configuration
    ├── settings.py           # Environment settings
    └── agent_config.py       # Agent parameters
```

---

## CoStar Data Processing Engine

### **Base Agent Class with CoStar Intelligence**
```python
class BaseAgent:
    """Base class for AI agents with CoStar data analysis capabilities"""
    
    def __init__(self, agent_config):
        self.agent_name = agent_config['name']
        self.workflow_specialty = agent_config['workflow']
        self.costar_data_sources = agent_config['data_sources']
        self.confidence_threshold = agent_config['confidence_threshold']
        
    async def analyze_costar_data(self, extraction_session_id):
        """Analyze new CoStar data for opportunities"""
        
        # Get relevant CoStar data for this agent
        relevant_data = await self.fetch_relevant_costar_data(extraction_session_id)
        
        # Apply agent-specific analysis
        opportunities = await self.identify_opportunities(relevant_data)
        
        # Score opportunities
        scored_opportunities = [
            self.score_opportunity(opp) for opp in opportunities
        ]
        
        # Filter by confidence threshold
        qualified_opportunities = [
            opp for opp in scored_opportunities
            if opp['confidence_score'] >= self.confidence_threshold
        ]
        
        return qualified_opportunities
    
    async def fetch_relevant_costar_data(self, session_id):
        """Fetch CoStar data relevant to agent specialty"""
        
        query_builder = CoStarQueryBuilder()
        
        if self.workflow_specialty == 'lease_expiration_goldmine':
            return await query_builder.get_lease_expiration_data(
                session_id=session_id,
                target_window_months=(12, 24),
                min_sf=5000,
                include_anchor_tenants=True
            )
            
        elif self.workflow_specialty == 'landlord_pain_point_scanner':
            return await query_builder.get_financial_distress_data(
                session_id=session_id,
                min_noi_decline=-10,
                max_occupancy=0.85,
                expense_ratio_threshold=0.65
            )
        
        # ... other agent data patterns
```

### **Lease Expiration AI Agent (Using Real CoStar Data)**
```python
class LeaseExpirationAgent(BaseAgent):
    """AI agent specializing in lease expiration opportunities"""
    
    async def identify_opportunities(self, costar_data):
        """Identify lease expiration opportunities from CoStar tenant data"""
        
        tenant_roster = costar_data['extracted_tenant_roster']
        lease_deals = costar_data['extracted_lease_deals'] 
        property_data = costar_data['extracted_properties']
        
        opportunities = []
        
        for tenant in tenant_roster:
            # Check if lease expires in target window
            if self.is_target_expiration(tenant['lease_expiration_date']):
                
                # Get property context
                property = find_property_by_id(tenant['costar_property_id'], property_data)
                
                # Check user's relationship history
                user_history = check_user_lease_history(
                    tenant['tenant_name'],
                    user_id,
                    lease_deals
                )
                
                # Calculate market positioning
                market_position = analyze_market_position(
                    current_rent=tenant['rent_per_sf'],
                    market_rent=property.get('estimated_rent'),
                    building_class=property.get('building_class')
                )
                
                # Generate opportunity
                opportunity = {
                    'title': f"{tenant['tenant_name']} Lease Renewal - {property.get('property_name')}",
                    'costar_tenant_id': tenant['costar_tenant_id'],
                    'costar_property_id': tenant['costar_property_id'],
                    'lease_expiration_date': tenant['lease_expiration_date'],
                    'occupied_sf': tenant['area_occupied_sf'],
                    'current_rent_psf': tenant['rent_per_sf'],
                    'market_rent_psf': property.get('estimated_rent'),
                    'is_anchor_tenant': tenant['is_anchor_tenant'],
                    'renewal_probability': tenant.get('renewal_probability', 0.5),
                    'user_relationship_advantage': user_history['original_broker'],
                    'market_positioning': market_position,
                    'timeline_months': months_until_expiry,
                    'opportunity_triggers': {
                        'lease_expiring': True,
                        'market_rent_gap': market_position['rent_gap_percent'],
                        'relationship_advantage': user_history['original_broker'],
                        'anchor_tenant': tenant['is_anchor_tenant']
                    }
                }
                
                opportunities.append(opportunity)
        
        return opportunities
    
    def calculate_lease_opportunity_score(self, area_sf, is_anchor, renewal_prob, current_rent, market_rent):
        """Score lease opportunity using CoStar data"""
        
        # Base score from deal size
        size_score = min(area_sf / 1000, 50)  # Up to 50 points for size
        
        # Anchor tenant bonus
        anchor_bonus = 20 if is_anchor else 5
        
        # Market positioning score
        rent_gap = (market_rent - current_rent) / current_rent if current_rent else 0
        positioning_score = min(rent_gap * 50, 20)  # Market positioning advantage
        
        # Renewal probability (inverse - lower renewal = higher opportunity)
        renewal_score = (1 - renewal_prob) * 10
        
        total_score = size_score + anchor_bonus + positioning_score + renewal_score
        return min(int(total_score), 100)
```

### **Landlord Pain Point AI Agent (Using Financial Data)**
```python
class LandlordPainAgent(BaseAgent):
    """AI agent specializing in identifying distressed landlords"""
    
    async def identify_opportunities(self, costar_data):
        """Identify landlord pain points from CoStar financial data"""
        
        financial_data = costar_data['extracted_financial_data']
        property_data = costar_data['extracted_properties']
        tenant_data = costar_data['extracted_tenant_roster']
        
        pain_opportunities = []
        
        for financial in financial_data:
            # Analyze financial health indicators
            pain_indicators = self.analyze_financial_distress(financial)
            
            if pain_indicators['overall_distress_score'] >= 60:
                property = find_property_by_id(financial['costar_property_id'], property_data)
                tenants = get_property_tenants(financial['costar_property_id'], tenant_data)
                
                # Assess opportunity type
                opportunity_type = self.classify_pain_opportunity(pain_indicators, property, tenants)
                
                pain_opportunity = {
                    'title': f"Distressed Landlord Opportunity - {property.get('property_name')}",
                    'costar_property_id': financial['costar_property_id'],
                    'pain_indicators': pain_indicators,
                    'opportunity_type': opportunity_type,  # listing, management, advisory
                    'financial_health_score': pain_indicators['overall_distress_score'],
                    'revenue_potential': estimate_pain_opportunity_commission(opportunity_type, property),
                    'urgency_level': classify_urgency(pain_indicators),
                    'recommended_approach': suggest_pain_approach(pain_indicators, property)
                }
                
                pain_opportunities.append(pain_opportunity)
        
        return pain_opportunities
    
    def analyze_financial_distress(self, financial_data):
        """Analyze CoStar financial data for distress signals"""
        
        indicators = {
            'noi_declining': financial_data.get('noi_growth_rate', 0) < -5,
            'high_vacancy': financial_data.get('occupancy_rate', 1) < 0.80,
            'expense_ratio_high': financial_data.get('expense_ratio', 0) > 0.70,
            'debt_coverage_low': calculate_debt_coverage(financial_data) < 1.1,
            'rent_below_market': check_rent_vs_market(financial_data),
            'tenant_turnover': detect_tenant_churn(financial_data['costar_property_id'])
        }
        
        # Weight indicators by severity
        weights = {
            'noi_declining': 25,
            'high_vacancy': 20,  
            'expense_ratio_high': 15,
            'debt_coverage_low': 20,
            'rent_below_market': 10,
            'tenant_turnover': 10
        }
        
        overall_score = sum(
            weights[indicator] for indicator, present in indicators.items()
            if present
        )
        
        return {
            **indicators,
            'overall_distress_score': overall_score
        }
```

---

## API Endpoints

### **Agent Management**
```python
@app.get("/agents")
async def list_agents():
    """List all AI agents with performance metrics"""
    
@app.post("/agents/{agent_id}/analyze")  
async def trigger_agent_analysis(agent_id: str, extraction_session: str):
    """Trigger specific agent analysis on new CoStar data"""

@app.get("/agents/{agent_id}/opportunities")
async def get_agent_opportunities(agent_id: str, date_range: str):
    """Get opportunities identified by specific agent"""
```

### **CoStar Data Analysis**
```python
@app.post("/analyze-extraction")
async def analyze_new_extraction(session_metadata: dict):
    """Analyze new CoStar extraction data across all agents"""
    
@app.get("/opportunities/by-workflow/{workflow_type}")
async def get_workflow_opportunities(workflow_type: str):
    """Get opportunities for specific workflow"""

@app.post("/opportunities/{opportunity_id}/score")
async def rescore_opportunity(opportunity_id: str):
    """Re-analyze opportunity with updated CoStar data"""
```

### **Market Intelligence**
```python
@app.get("/market-analysis/{market_id}/{property_type}")
async def get_market_analysis(market_id: int, property_type: int):
    """Get AI analysis of CoStar market data"""

@app.get("/predictions/lease-expirations")
async def predict_lease_expirations():
    """Predict upcoming lease expiration opportunities"""
```

---

## Daily Analysis Pipeline

### **Automated CoStar Data Processing**
```python
@celery.task
def daily_costar_analysis():
    """Daily analysis of new CoStar extraction data"""
    
    # 1. Get latest extraction session
    latest_session = get_latest_extraction_session()
    
    # 2. Run each agent analysis
    agent_results = {}
    for agent in get_active_agents():
        opportunities = await agent.analyze_costar_data(latest_session['session_id'])
        agent_results[agent.agent_name] = opportunities
        
        # Store opportunities in database
        for opp in opportunities:
            await store_ai_opportunity(opp, agent.id)
    
    # 3. Cross-agent opportunity correlation
    correlated_opportunities = correlate_agent_opportunities(agent_results)
    
    # 4. Auto-convert high confidence opportunities to leads
    await auto_convert_opportunities(confidence_threshold=90)
    
    # 5. Trigger communication campaigns
    await trigger_workflow_campaigns()
    
    # 6. Update agent performance metrics
    await update_agent_performance_metrics()
    
    return {
        'session_analyzed': latest_session['session_id'],
        'agents_run': len(agent_results),
        'opportunities_found': sum(len(opps) for opps in agent_results.values()),
        'high_confidence_opportunities': count_high_confidence_opportunities(agent_results)
    }
```

---

## Auto-Population Orchestration

### **CRM Auto-Creation from CoStar Data**
```python
async def auto_populate_crm_from_opportunity(ai_opportunity, user_id):
    """Automatically populate CRM when AI opportunity converts to lead"""
    
    auto_created_records = {}
    
    # 1. Auto-create property from CoStar data
    if ai_opportunity.costar_property_id:
        costar_property = await get_extracted_property(ai_opportunity.costar_property_id)
        
        crm_property = await create_property_from_costar(
            costar_data=costar_property,
            team_id=get_user_team_id(user_id),
            source_opportunity_id=ai_opportunity.id
        )
        auto_created_records['property_id'] = crm_property.id
        
        # Auto-create spaces from CoStar space data  
        costar_spaces = await get_extracted_spaces(ai_opportunity.costar_property_id)
        for space_data in costar_spaces:
            crm_space = await create_space_from_costar(
                costar_data=space_data,
                property_id=crm_property.id,
                team_id=get_user_team_id(user_id)
            )
        
        # Auto-create tenant leases from CoStar tenant roster
        costar_tenants = await get_extracted_tenant_roster(ai_opportunity.costar_property_id)
        for tenant_data in costar_tenants:
            # First create/link tenant company
            tenant_company = await create_company_from_costar(
                costar_data=find_extracted_company(tenant_data['tenant_name']),
                team_id=get_user_team_id(user_id)
            )
            
            # Then create tenant lease record
            await create_tenant_lease_from_costar(
                costar_data=tenant_data,
                property_id=crm_property.id,
                tenant_company_id=tenant_company.id,
                team_id=get_user_team_id(user_id)
            )
    
    # 2. Auto-create company from CoStar data
    if ai_opportunity.costar_company_id:
        costar_company = await get_extracted_company(ai_opportunity.costar_company_id)
        crm_company = await create_company_from_costar(
            costar_data=costar_company,
            team_id=get_user_team_id(user_id),
            source_opportunity_id=ai_opportunity.id
        )
        auto_created_records['company_id'] = crm_company.id
    
    # 3. Auto-create contacts from CoStar data
    if ai_opportunity.costar_contact_id:
        costar_contact = await get_extracted_contact(ai_opportunity.costar_contact_id)
        crm_contact = await create_contact_from_costar(
            costar_data=costar_contact,
            company_id=auto_created_records.get('company_id'),
            team_id=get_user_team_id(user_id),
            source_opportunity_id=ai_opportunity.id
        )
        auto_created_records['contact_id'] = crm_contact.id
    
    return auto_created_records

async def create_property_from_costar(costar_data, team_id, source_opportunity_id):
    """Create FlowAI property from CoStar property data"""
    
    property_data = {
        'team_id': team_id,
        'source_type': 'ai_auto_created',
        'source_costar_property_id': costar_data['costar_property_id'],
        'source_ai_opportunity_id': source_opportunity_id,
        'auto_created_from_ai': True,
        'name': costar_data['property_name'],
        'address': costar_data['building_address'],
        'property_type': costar_data['property_type'],
        'property_class': costar_data['building_class'],
        'total_sf': costar_data['total_building_sf'],
        'year_built': costar_data['year_built'],
        'parking_spaces': costar_data['parking_spaces'],
        'occupancy_rate': costar_data['percent_leased'],
        'market_rent_psf': costar_data['estimated_rent'],
        'walk_score': costar_data['walk_score'],
        'transit_score': costar_data['transit_score'],
        'amenities': costar_data['amenities'],
        'costar_sync_status': 'synced',
        'last_costar_sync': datetime.now(),
        'costar_data_confidence': 95
    }
    
    return await create_property(property_data)
```

---

## Integration with FlowAI System

### **Real-time Opportunity Creation**
```python
async def create_flowai_lead_from_costar_opportunity(ai_opportunity):
    """Convert AI opportunity to FlowAI lead with CoStar context"""
    
    # Extract CoStar data context
    costar_context = build_costar_context(ai_opportunity)
    
    # Create lead in FlowAI database
    lead_data = {
        'title': ai_opportunity['title'],
        'workflow_source': ai_opportunity['workflow_type'],
        'ai_opportunity_id': ai_opportunity['id'],
        'ai_confidence_score': ai_opportunity['confidence_score'],
        'costar_property_id': ai_opportunity['costar_property_id'],
        'costar_company_id': ai_opportunity.get('costar_company_id'),
        'costar_contact_id': ai_opportunity.get('costar_contact_id'),
        'revenue_potential': ai_opportunity['revenue_potential'],
        'timeline_months': ai_opportunity['timeline_months'],
        'costar_intelligence': costar_context,
        'assigned_agent_type': 'ai_agent',
        'assigned_ai_agent_id': ai_opportunity['ai_agent_id'],
        'automation_active': True
    }
    
    # Create lead
    lead = await create_lead(lead_data)
    
    # Trigger initial communication campaign
    await trigger_lead_campaign(lead['id'], ai_opportunity['workflow_type'])
    
    return lead
```

### **Performance Feedback Loop**
```python
async def update_agent_performance_from_outcomes(agent_id, outcomes):
    """Update agent parameters based on real-world results"""
    
    # Analyze successful vs failed opportunities
    success_patterns = analyze_success_patterns(outcomes['successful'])
    failure_patterns = analyze_failure_patterns(outcomes['failed'])
    
    # Adjust agent scoring parameters
    agent = await get_agent(agent_id)
    
    # Update confidence thresholds
    if success_patterns['avg_confidence'] > 85:
        agent.confidence_threshold = min(agent.confidence_threshold + 5, 95)
    elif failure_patterns['avg_confidence'] > agent.confidence_threshold:
        agent.confidence_threshold = max(agent.confidence_threshold - 5, 60)
    
    # Optimize targeting criteria
    agent.target_criteria = optimize_targeting_criteria(
        agent.target_criteria,
        success_patterns,
        failure_patterns
    )
    
    await update_agent(agent)
```

---

## Success Metrics

### **Agent Performance KPIs**
- **Opportunity Accuracy**: High-confidence opportunities that convert to deals
- **Revenue Attribution**: Commission revenue traced to AI agent identification  
- **CoStar Data Utilization**: Percentage of valuable CoStar data converted to opportunities
- **Workflow Coverage**: Opportunities identified across all 22 workflows
- **Market Intelligence**: Predictive accuracy of market timing and trends

### **Business Impact Metrics**  
- **Lead Generation Volume**: AI opportunities → FlowAI leads per day
- **Revenue Pipeline**: Total commission potential in AI-generated pipeline
- **Competitive Advantage**: Opportunities identified before market awareness
- **Relationship Intelligence**: Contact and relationship data accuracy
- **Market Positioning**: Advisory revenue from CoStar-powered intelligence

This AI Service leverages the exclusive CoStar data extracted by Jeff's PyDoll automation to create an army of specialized AI agents that systematically identify revenue opportunities 6-24 months in advance, transforming raw commercial real estate intelligence into predictive brokerage success.