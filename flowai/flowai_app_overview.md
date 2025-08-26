# FlowAI App Overview
## Next.js SaaS Platform for AI-Powered Commercial Real Estate Brokerage

### Application Purpose
FlowAI is a revolutionary Next.js-based SaaS platform that transforms commercial real estate brokers into AI-powered revenue generation machines. Built on MakerKit's SaaS foundation with shadcn/ui components, it provides Jeff's admin team with exclusive CoStar intelligence via PyDoll extraction and AI agent analysis, while offering other brokers a premium CRM platform.

### Core Value Propositions
- **For Jeff's Team**: 22 AI agents analyzing CoStar tenant rosters, lease expirations, and financial data 24/7
- **For Other Brokers**: Premium CRM with basic AI features and communication automation
- **For The Market**: Only CRE platform with real-time CoStar intelligence and predictive opportunities

---

## Architecture Overview

```
FlowAI Next.js App → Supabase Database ← AI Python Service
       ↓                    ↓                    ↓
   shadcn/ui           Row Level Security    AI Agents
   Components           Multi-tenant          Analytics
       ↓                    ↓                    ↓
  User Interface      Team Isolation       Intelligence
  Mobile Responsive   Subscription Tiers    Automation
```

### Technology Stack
- **Frontend**: Next.js 14 (App Router), React 18, TypeScript
- **UI Framework**: shadcn/ui, Tailwind CSS, Radix UI primitives
- **SaaS Foundation**: MakerKit.dev template with auth/billing/teams
- **Database**: Supabase (PostgreSQL, Auth, Real-time, Storage)
- **Communication**: Resend (email), Twilio (SMS/voice)
- **Deployment**: Vercel with Edge Functions
- **Analytics**: Built-in performance tracking and AI metrics

---

## Application Structure

```
flowai/
├── app/                    # Next.js App Router
│   ├── (auth)/            # Authentication pages
│   ├── (dashboard)/       # Main application routes
│   │   ├── dashboard/     # Dashboard page
│   │   ├── ai-agents/     # AI agent management (admin only)
│   │   ├── leads/         # Lead management
│   │   ├── properties/    # Property database
│   │   ├── companies/     # Company management
│   │   ├── contacts/      # Contact management
│   │   ├── deals/         # Deal pipeline
│   │   ├── communications/ # Campaign management
│   │   ├── market-intel/  # Market intelligence (admin only)
│   │   ├── documents/     # File management
│   │   └── settings/      # User/team settings
│   ├── api/               # API routes
│   └── globals.css        # Global styles
├── components/            # Reusable UI components
│   ├── ui/               # shadcn/ui components
│   ├── dashboard/        # Dashboard-specific components
│   ├── forms/           # Form components
│   ├── tables/          # Data table components
│   └── charts/          # Analytics components
├── lib/                 # Utility libraries
│   ├── supabase/        # Supabase client and queries
│   ├── utils.ts         # Utility functions
│   ├── validations.ts   # Form validation schemas
│   └── hooks/           # Custom React hooks
├── types/               # TypeScript type definitions
└── public/              # Static assets
```

---

## User Interface Design

### **Navigation Structure (Left Sidebar)**
```tsx
const navigationItems = [
  {
    title: "Dashboard",
    href: "/dashboard",
    icon: LayoutDashboard,
    badge: "overview"
  },
  {
    title: "AI Agents",
    href: "/ai-agents", 
    icon: Bot,
    badge: "admin-only",
    restricted: "admin_team"
  },
  {
    title: "Leads",
    href: "/leads",
    icon: Target,
    badge: leadCount
  },
  {
    title: "Properties", 
    href: "/properties",
    icon: Building,
    badge: propertyCount
  },
  {
    title: "Companies",
    href: "/companies", 
    icon: Building2,
    badge: companyCount
  },
  {
    title: "Contacts",
    href: "/contacts",
    icon: Users,
    badge: contactCount
  },
  {
    title: "Deals",
    href: "/deals",
    icon: Handshake,
    badge: activeDealCount
  },
  {
    title: "Communications",
    href: "/communications",
    icon: MessageSquare,
    badge: activeCampaigns
  },
  {
    title: "Market Intelligence",
    href: "/market-intel",
    icon: TrendingUp,
    badge: "admin-only", 
    restricted: "admin_team"
  },
  {
    title: "Documents",
    href: "/documents",
    icon: FileText,
    badge: documentCount
  },
  {
    title: "Settings",
    href: "/settings",
    icon: Settings,
    badge: null
  }
];
```

### **Responsive Design Principles**
- **Mobile-First**: Optimized for brokers working in the field
- **Progressive Enhancement**: Desktop features enhance mobile experience
- **Touch-Friendly**: Large tap targets, swipe gestures
- **Offline Capable**: Service worker for offline functionality
- **Fast Loading**: Code splitting, lazy loading, image optimization

---

## Page Components & Functionality

### **1. Dashboard Page** (`/dashboard`)
**Purpose**: Real-time overview of AI agent performance and broker activity

```tsx
function DashboardPage() {
  return (
    <div className="space-y-6">
      {/* AI Agent Performance (Admin Only) */}
      {userType === 'admin_team' && (
        <AIAgentPerformanceGrid />
      )}
      
      {/* Lead Pipeline Overview */}
      <LeadPipelineChart />
      
      {/* Revenue Metrics */}
      <RevenueMetricsCards />
      
      {/* Recent Activity Feed */}
      <ActivityFeedTable />
      
      {/* Quick Actions */}
      <QuickActionButtons />
    </div>
  );
}
```

**Key Features**:
- Real-time metrics via Supabase subscriptions
- AI agent performance dashboards (admin only)
- Lead pipeline visualization
- Revenue tracking and forecasting
- Activity feed with real-time updates
- Quick action shortcuts

---

### **2. AI Agents Page** (`/ai-agents`) - Admin Team Only
**Purpose**: Manage and monitor the 22 AI virtual brokers

```tsx
function AIAgentsPage() {
  const [agents, setAgents] = useState<AIAgent[]>([]);
  const [selectedAgent, setSelectedAgent] = useState<AIAgent | null>(null);
  
  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
      {/* Agent List */}
      <div className="lg:col-span-2">
        <AIAgentGrid 
          agents={agents}
          onSelectAgent={setSelectedAgent}
        />
      </div>
      
      {/* Agent Details */}
      <div className="lg:col-span-1">
        {selectedAgent && (
          <AIAgentDetails agent={selectedAgent} />
        )}
      </div>
    </div>
  );
}
```

**Key Features**:
- Grid view of all 22 AI agents
- Performance metrics per agent
- Agent configuration and tuning
- Opportunity review and approval
- Agent activation/deactivation
- Real-time agent activity monitoring

---

### **3. Leads Page** (`/leads`)
**Purpose**: Lead management with AI scoring, workflow tracking, and CoStar intelligence

```tsx
function LeadsPage() {
  return (
    <div className="space-y-6">
      {/* Lead Filters */}
      <LeadFilterBar />
      
      {/* Lead Table */}
      <DataTable
        columns={leadColumns}
        data={leads}
        searchable={true}
        sortable={true}
        filterable={true}
      />
      
      {/* Lead Details Sidebar */}
      <LeadDetailsSidebar />
    </div>
  );
}

const leadColumns = [
  {
    accessorKey: "title",
    header: "Lead Title"
  },
  {
    accessorKey: "workflow_source", 
    header: "Workflow",
    cell: ({ row }) => (
      <Badge variant={getWorkflowVariant(row.workflow_source)}>
        {formatWorkflowName(row.workflow_source)}
      </Badge>
    )
  },
  {
    accessorKey: "costar_intelligence.tenant_intelligence.lease_expires",
    header: "Lease Expires",
    cell: ({ row }) => (
      <div className="text-sm">
        {row.costar_intelligence?.tenant_intelligence?.lease_expires && (
          <span className={getExpirationUrgencyClass(row.costar_intelligence.tenant_intelligence.lease_expires)}>
            {formatDate(row.costar_intelligence.tenant_intelligence.lease_expires)}
          </span>
        )}
      </div>
    )
  },
  {
    accessorKey: "costar_intelligence.tenant_intelligence.occupied_sf",
    header: "SF",
    cell: ({ row }) => (
      <span className="font-mono">
        {formatSquareFootage(row.costar_intelligence?.tenant_intelligence?.occupied_sf)}
      </span>
    )
  },
  {
    accessorKey: "ai_confidence_score",
    header: "AI Score",
    cell: ({ row }) => (
      <div className="flex items-center">
        <div className="w-full bg-gray-200 rounded-full h-2.5 mr-2">
          <div 
            className="bg-blue-600 h-2.5 rounded-full" 
            style={{ width: `${row.ai_confidence_score}%` }}
          ></div>
        </div>
        <span className="text-sm">{row.ai_confidence_score}</span>
      </div>
    )
  },
  {
    accessorKey: "revenue_potential",
    header: "Revenue Potential",
    cell: ({ row }) => formatCurrency(row.revenue_potential)
  },
  {
    accessorKey: "next_action_date",
    header: "Next Action",
    cell: ({ row }) => formatDate(row.next_action_date)
  }
];
```

**Key Features**:
- Advanced filtering by workflow, AI score, status
- Bulk actions for lead management
- AI confidence scoring visualization
- Revenue potential tracking
- Next action scheduling
- Lead conversion to deals

---

### **4. Properties Page** (`/properties`)
**Purpose**: Property database with auto-population from CoStar intelligence and space-level management

```tsx
function PropertiesPage() {
  const { userType } = useAuth();
  
  return (
    <div className="space-y-6">
      {/* Property Search */}
      <PropertySearchBar />
      
      {/* Property Grid/List Toggle */}
      <PropertyViewToggle />
      
      {/* Property Cards/Table */}
      <PropertyGrid properties={properties} />
      
      {/* CoStar Data Integration (Admin Only) */}
      {userType === 'admin_team' && (
        <CoStarIntelligencePanel />
      )}
      
      {/* Auto-Population Status */}
      <AutoPopulationStatus />
    </div>
  );
}
```

**Key Features**:
- Map integration with property locations
- Advanced search and filtering
- Property photos and virtual tours
- Financial data visualization
- CoStar data enhancement (admin team)
- Lease expiration tracking
- Owner/management contact information

---

### **5. Companies Page** (`/companies`)
**Purpose**: Company intelligence with relationship tracking

```tsx
function CompaniesPage() {
  return (
    <div className="space-y-6">
      {/* Company Search */}
      <CompanySearchFilters />
      
      {/* Company Table */}
      <DataTable
        columns={companyColumns}
        data={companies}
        expandable={true}
      />
    </div>
  );
}
```

**Key Features**:
- Company relationship mapping
- Financial health indicators
- Space requirements tracking
- Decision maker identification
- Transaction history
- Expansion/contraction signals (admin team)

---

### **6. Contacts Page** (`/contacts`)
**Purpose**: Contact management with relationship intelligence

```tsx
function ContactsPage() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
      {/* Contact List */}
      <div className="lg:col-span-3">
        <ContactTable />
      </div>
      
      {/* Contact Details */}
      <div className="lg:col-span-1">
        <ContactDetailsCard />
      </div>
    </div>
  );
}
```

**Key Features**:
- Relationship strength scoring
- Communication history tracking
- Decision maker level indicators
- LinkedIn integration
- Personal notes and reminders
- Contact networking visualization

---

### **7. Deals Page** (`/deals`)
**Purpose**: Transaction pipeline with commission tracking

```tsx
function DealsPage() {
  return (
    <div className="space-y-6">
      {/* Deal Pipeline */}
      <DealPipelineBoard />
      
      {/* Deal Metrics */}
      <DealMetricsCards />
      
      {/* Deal Table */}
      <DealDataTable />
    </div>
  );
}
```

**Key Features**:
- Kanban-style pipeline board
- Commission tracking and forecasting
- Deal stage progression
- Document management
- Lease expiration alerts
- Competition tracking

---

### **8. Communications Page** (`/communications`)
**Purpose**: Multi-channel campaign management

```tsx
function CommunicationsPage() {
  const [activeTab, setActiveTab] = useState('campaigns');
  
  return (
    <div className="space-y-6">
      {/* Communication Tabs */}
      <Tabs value={activeTab} onValueChange={setActiveTab}>
        <TabsList>
          <TabsTrigger value="campaigns">Campaigns</TabsTrigger>
          <TabsTrigger value="templates">Templates</TabsTrigger>
          <TabsTrigger value="logs">Activity Log</TabsTrigger>
        </TabsList>
        
        <TabsContent value="campaigns">
          <CampaignManagement />
        </TabsContent>
        
        <TabsContent value="templates">
          <TemplateLibrary />
        </TabsContent>
        
        <TabsContent value="logs">
          <CommunicationLogs />
        </TabsContent>
      </Tabs>
    </div>
  );
}
```

**Key Features**:
- Multi-channel campaign builder
- Email/SMS template library
- Campaign performance analytics
- Automated sequence management
- Response tracking and engagement metrics
- A/B testing capabilities

---

### **9. Market Intelligence Page** (`/market-intel`) - Admin Team Only
**Purpose**: Market analytics and advisory report generation

```tsx
function MarketIntelligencePage() {
  return (
    <div className="space-y-6">
      {/* Market Overview */}
      <MarketOverviewCards />
      
      {/* Market Charts */}
      <MarketAnalyticsCharts />
      
      {/* AI Predictions */}
      <AIPredictionTable />
      
      {/* Report Generator */}
      <MarketReportGenerator />
    </div>
  );
}
```

**Key Features**:
- Market trend visualization
- AI-powered predictions
- Automated report generation
- Client advisory tools
- Comparative market analysis
- Investment opportunity identification

---

## CoStar Data Integration (Admin Team Only)

### **Lease Expiration Dashboard**
```tsx
function LeaseExpirationDashboard() {
  const { data: expiringLeases } = useQuery({
    queryKey: ['expiring-leases'],
    queryFn: () => supabase
      .from('extracted_tenant_roster')
      .select(`
        *,
        extracted_properties!inner(property_name, building_address, building_class)
      `)
      .gte('lease_expiration_date', new Date())
      .lte('lease_expiration_date', addMonths(new Date(), 24))
      .order('lease_expiration_date')
  });

  return (
    <div className="space-y-6">
      {/* Lease Expiration Timeline */}
      <Card>
        <CardHeader>
          <CardTitle>Upcoming Lease Expirations</CardTitle>
          <CardDescription>
            High-value renewal opportunities from CoStar tenant data
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {expiringLeases?.map(lease => (
              <div key={lease.id} className="flex items-center justify-between p-4 border rounded-lg">
                <div className="space-y-1">
                  <h4 className="font-medium">{lease.tenant_name}</h4>
                  <p className="text-sm text-gray-600">
                    {lease.extracted_properties.property_name} • {formatSquareFootage(lease.area_occupied_sf)}
                  </p>
                  <div className="flex gap-2">
                    {lease.is_anchor_tenant && (
                      <Badge variant="secondary">Anchor Tenant</Badge>
                    )}
                    <Badge variant={getExpirationUrgencyVariant(lease.lease_expiration_date)}>
                      Expires {formatDate(lease.lease_expiration_date)}
                    </Badge>
                  </div>
                </div>
                <div className="text-right space-y-1">
                  <div className="font-mono text-lg">
                    ${formatCurrency(estimateRenewalCommission(lease.area_occupied_sf))}
                  </div>
                  <div className="text-sm text-gray-600">
                    Est. Commission
                  </div>
                  <Button size="sm" onClick={() => createLeaseRenewalLead(lease)}>
                    Create Lead
                  </Button>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
```

### **CoStar Property Intelligence Panel**
```tsx
function CoStarPropertyPanel({ costarPropertyId }: { costarPropertyId: number }) {
  const { data: costarData } = useQuery({
    queryKey: ['costar-property', costarPropertyId],
    queryFn: () => supabase
      .from('extracted_properties')
      .select(`
        *,
        extracted_tenant_roster(*),
        extracted_financial_data(*),
        extracted_spaces(*)
      `)
      .eq('costar_property_id', costarPropertyId)
      .single()
  });

  if (!costarData) return <CoStarDataSkeleton />;

  return (
    <div className="space-y-4">
      {/* Property Overview */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Building className="h-5 w-5" />
            CoStar Intelligence
            <Badge variant="outline">Admin Only</Badge>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          {/* Property Metrics */}
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="text-sm font-medium">Building Class</label>
              <p className="text-lg font-mono">{costarData.building_class}</p>
            </div>
            <div>
              <label className="text-sm font-medium">Occupancy</label>
              <p className="text-lg font-mono">{costarData.percent_leased}%</p>
            </div>
            <div>
              <label className="text-sm font-medium">Market Rent</label>
              <p className="text-lg font-mono">${costarData.estimated_rent}/SF</p>
            </div>
            <div>
              <label className="text-sm font-medium">Year Built</label>
              <p className="text-lg font-mono">{costarData.year_built}</p>
            </div>
          </div>

          {/* Tenant Roster */}
          {costarData.extracted_tenant_roster?.length > 0 && (
            <div>
              <h4 className="font-medium mb-2">Current Tenants</h4>
              <div className="space-y-2">
                {costarData.extracted_tenant_roster.map(tenant => (
                  <div key={tenant.id} className="flex justify-between items-center p-2 bg-gray-50 rounded">
                    <div>
                      <span className="font-medium">{tenant.tenant_name}</span>
                      <span className="text-sm text-gray-600 ml-2">
                        {formatSquareFootage(tenant.area_occupied_sf)}
                      </span>
                    </div>
                    <div className="text-right text-sm">
                      <div>Expires: {formatDate(tenant.lease_expiration_date)}</div>
                      <div className="text-gray-600">${tenant.rent_per_sf}/SF</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Financial Health */}
          {costarData.extracted_financial_data?.length > 0 && (
            <div>
              <h4 className="font-medium mb-2">Financial Performance</h4>
              {costarData.extracted_financial_data.map(financial => (
                <div key={financial.id} className="grid grid-cols-3 gap-2 text-sm">
                  <div>
                    <label>NOI Growth</label>
                    <p className={financial.noi_growth_rate < 0 ? 'text-red-600' : 'text-green-600'}>
                      {financial.noi_growth_rate}%
                    </p>
                  </div>
                  <div>
                    <label>Expense Ratio</label>
                    <p className={financial.expense_ratio > 0.65 ? 'text-red-600' : 'text-gray-900'}>
                      {(financial.expense_ratio * 100).toFixed(1)}%
                    </p>
                  </div>
                  <div>
                    <label>Health Score</label>
                    <p className={getHealthScoreClass(financial.financial_health_score)}>
                      {financial.financial_health_score}/10
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
```

### **AI Opportunity Details Modal**
```tsx
function AIOpportunityModal({ opportunity }: { opportunity: AIOpportunity }) {
  return (
    <Dialog>
      <DialogContent className="max-w-4xl">
        <DialogHeader>
          <DialogTitle>{opportunity.opportunity_title}</DialogTitle>
          <DialogDescription>
            AI Confidence: {opportunity.confidence_score}% • 
            Revenue Potential: ${formatCurrency(opportunity.revenue_potential)}
          </DialogDescription>
        </DialogHeader>
        
        <div className="grid grid-cols-2 gap-6">
          {/* CoStar Intelligence */}
          <div className="space-y-4">
            <h3 className="font-medium">CoStar Intelligence</h3>
            
            {/* Tenant Information */}
            {opportunity.costar_data_snapshot?.tenant_intelligence && (
              <Card>
                <CardHeader className="pb-2">
                  <CardTitle className="text-base">Tenant Details</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span>Company:</span>
                    <span className="font-medium">
                      {opportunity.costar_data_snapshot.tenant_intelligence.tenant_name}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>Lease Expires:</span>
                    <span className="font-mono">
                      {formatDate(opportunity.costar_data_snapshot.tenant_intelligence.lease_expires)}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>Occupied SF:</span>
                    <span className="font-mono">
                      {formatSquareFootage(opportunity.costar_data_snapshot.tenant_intelligence.occupied_sf)}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>Current Rent:</span>
                    <span className="font-mono">
                      ${opportunity.costar_data_snapshot.tenant_intelligence.current_rent_psf}/SF
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>Market Rent:</span>
                    <span className="font-mono">
                      ${opportunity.costar_data_snapshot.tenant_intelligence.market_rent_psf}/SF
                    </span>
                  </div>
                  {opportunity.costar_data_snapshot.tenant_intelligence.is_anchor && (
                    <Badge variant="secondary" className="mt-2">Anchor Tenant</Badge>
                  )}
                </CardContent>
              </Card>
            )}

            {/* Market Intelligence */}
            {opportunity.costar_data_snapshot?.market_intelligence && (
              <Card>
                <CardHeader className="pb-2">
                  <CardTitle className="text-base">Market Context</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span>Market Vacancy:</span>
                    <span>{(opportunity.costar_data_snapshot.market_intelligence.market_vacancy * 100).toFixed(1)}%</span>
                  </div>
                  <div className="flex justify-between">
                    <span>Rent Growth:</span>
                    <span className="text-green-600">
                      {(opportunity.costar_data_snapshot.market_intelligence.rent_growth_yoy * 100).toFixed(1)}%
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span>Market Trend:</span>
                    <Badge variant={getTrendVariant(opportunity.costar_data_snapshot.market_intelligence.absorption_trend)}>
                      {opportunity.costar_data_snapshot.market_intelligence.absorption_trend}
                    </Badge>
                  </div>
                </CardContent>
              </Card>
            )}
          </div>

          {/* AI Analysis */}
          <div className="space-y-4">
            <h3 className="font-medium">AI Analysis</h3>
            
            <Card>
              <CardContent className="pt-6">
                <div className="space-y-3">
                  <div>
                    <label className="text-sm font-medium">Opportunity Triggers:</label>
                    <div className="flex flex-wrap gap-1 mt-1">
                      {Object.entries(opportunity.key_signals || {}).map(([signal, active]) => (
                        active && (
                          <Badge key={signal} variant="outline" className="text-xs">
                            {formatSignalName(signal)}
                          </Badge>
                        )
                      ))}
                    </div>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium">Recommended Approach:</label>
                    <p className="text-sm mt-1">
                      {opportunity.recommended_approach?.strategy || 'Contact tenant 18 months before expiration'}
                    </p>
                  </div>
                  
                  <div>
                    <label className="text-sm font-medium">Timeline:</label>
                    <p className="text-sm mt-1">
                      {opportunity.timeline_months} months to opportunity
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>

        <DialogFooter>
          <Button variant="outline" onClick={() => setOpportunityModalOpen(false)}>
            Dismiss
          </Button>
          <Button onClick={() => convertToLead(opportunity)}>
            Create Lead
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
```

---

## Enhanced CRM with Auto-Population Features

### **Space Management Dashboard**
```tsx
function SpaceManagementPage() {
  const [selectedProperty, setSelectedProperty] = useState<Property | null>(null);
  const { data: spaces } = useQuery({
    queryKey: ['spaces', selectedProperty?.id],
    queryFn: () => selectedProperty ? getPropertySpaces(selectedProperty.id) : [],
    enabled: !!selectedProperty
  });

  return (
    <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
      {/* Property Selector */}
      <div className="lg:col-span-1">
        <PropertySelector 
          onSelectProperty={setSelectedProperty}
          showCoStarLinked={true}
        />
      </div>
      
      {/* Space Grid */}
      <div className="lg:col-span-3">
        {selectedProperty && (
          <div className="space-y-4">
            {/* Property Header with CoStar Intelligence */}
            <Card>
              <CardHeader>
                <div className="flex justify-between items-start">
                  <div>
                    <CardTitle>{selectedProperty.name}</CardTitle>
                    <CardDescription>{selectedProperty.address}</CardDescription>
                  </div>
                  {selectedProperty.auto_created_from_ai && (
                    <Badge variant="secondary" className="flex items-center gap-1">
                      <Bot className="h-3 w-3" />
                      Auto-Created from AI
                    </Badge>
                  )}
                </div>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-4 gap-4 text-sm">
                  <div>
                    <label className="font-medium">Total SF</label>
                    <p className="font-mono">{formatSquareFootage(selectedProperty.total_sf)}</p>
                  </div>
                  <div>
                    <label className="font-medium">Occupancy</label>
                    <p className="font-mono">{(selectedProperty.occupancy_rate * 100).toFixed(1)}%</p>
                  </div>
                  <div>
                    <label className="font-medium">Market Rent</label>
                    <p className="font-mono">${selectedProperty.market_rent_psf}/SF</p>
                  </div>
                  <div>
                    <label className="font-medium">CoStar Sync</label>
                    <Badge variant={getSyncStatusVariant(selectedProperty.costar_sync_status)}>
                      {selectedProperty.costar_sync_status}
                    </Badge>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Space Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
              {spaces?.map(space => (
                <SpaceCard key={space.id} space={space} />
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function SpaceCard({ space }: { space: Space }) {
  return (
    <Card className="hover:shadow-md transition-shadow">
      <CardHeader className="pb-3">
        <div className="flex justify-between items-start">
          <div>
            <CardTitle className="text-base">
              {space.suite || `Floor ${space.floor}`}
            </CardTitle>
            <CardDescription>
              {formatSquareFootage(space.total_sf)} • {space.space_use}
            </CardDescription>
          </div>
          <Badge variant={getOccupancyVariant(space.occupancy_status)}>
            {space.occupancy_status}
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-3">
        {/* Current Tenant Info */}
        {space.current_tenant_id && (
          <div className="p-2 bg-gray-50 rounded">
            <div className="flex justify-between text-sm">
              <span>Current Tenant:</span>
              <span className="font-medium">{space.current_tenant?.name}</span>
            </div>
            {space.lease_expiration_date && (
              <div className="flex justify-between text-sm">
                <span>Lease Expires:</span>
                <span className={getExpirationUrgencyClass(space.lease_expiration_date)}>
                  {formatDate(space.lease_expiration_date)}
                </span>
              </div>
            )}
          </div>
        )}

        {/* Space Details */}
        <div className="grid grid-cols-2 gap-2 text-sm">
          {space.rent_psf && (
            <div>
              <label>Rent:</label>
              <p className="font-mono">${space.rent_psf}/SF</p>
            </div>
          )}
          <div>
            <label>Condition:</label>
            <p>{space.condition}</p>
          </div>
          {space.available_sf && space.available_sf > 0 && (
            <div>
              <label>Available:</label>
              <p className="font-mono">{formatSquareFootage(space.available_sf)}</p>
            </div>
          )}
          <div>
            <label>Buildout:</label>
            <p>{space.buildout_status}</p>
          </div>
        </div>

        {/* CoStar Sync Status */}
        {space.source_costar_space_id && (
          <div className="flex justify-between items-center text-xs text-gray-500">
            <span>CoStar Linked</span>
            <Badge variant="outline" className="text-xs">
              Sync: {space.costar_sync_status}
            </Badge>
          </div>
        )}

        {/* Action Buttons */}
        <div className="flex gap-2 pt-2">
          <Button size="sm" variant="outline" className="flex-1">
            Edit Space
          </Button>
          {space.occupancy_status === 'occupied' && space.lease_expiration_date && (
            <Button size="sm" className="flex-1">
              Renewal Lead
            </Button>
          )}
        </div>
      </CardContent>
    </Card>
  );
}
```

### **Tenant Lease Management**
```tsx
function TenantLeaseDashboard() {
  const { data: tenantLeases } = useQuery({
    queryKey: ['tenant-leases'],
    queryFn: () => supabase
      .from('tenant_leases')
      .select(`
        *,
        properties(name, address),
        companies(name, company_type),
        spaces(suite, floor, total_sf)
      `)
      .order('lease_expiration_date')
  });

  const expiringLeases = tenantLeases?.filter(lease => {
    const monthsUntilExpiration = calculateMonthsUntil(lease.lease_expiration_date);
    return monthsUntilExpiration <= 24 && monthsUntilExpiration > 0;
  });

  return (
    <div className="space-y-6">
      {/* Lease Expiration Timeline */}
      <Card>
        <CardHeader>
          <CardTitle>Lease Expiration Pipeline</CardTitle>
          <CardDescription>
            Track renewal opportunities with CoStar intelligence
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {expiringLeases?.map(lease => (
              <div key={lease.id} className="flex items-center justify-between p-4 border rounded-lg">
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <h4 className="font-medium">{lease.companies.name}</h4>
                    {lease.auto_created_from_ai && (
                      <Badge variant="secondary" className="text-xs">
                        <Bot className="h-3 w-3 mr-1" />
                        AI Created
                      </Badge>
                    )}
                    {lease.is_anchor_tenant && (
                      <Badge variant="outline" className="text-xs">Anchor</Badge>
                    )}
                  </div>
                  <p className="text-sm text-gray-600">
                    {lease.properties.name} • Suite {lease.spaces?.suite} • 
                    {formatSquareFootage(lease.spaces?.total_sf)}
                  </p>
                  <div className="flex gap-2 text-xs">
                    <Badge variant={getExpirationUrgencyVariant(lease.lease_expiration_date)}>
                      Expires {formatDate(lease.lease_expiration_date)}
                    </Badge>
                    {lease.renewal_probability && (
                      <Badge variant={getRenewalProbabilityVariant(lease.renewal_probability)}>
                        {(lease.renewal_probability * 100).toFixed(0)}% Renewal Probability
                      </Badge>
                    )}
                  </div>
                </div>
                
                <div className="text-right space-y-1">
                  <div className="font-mono text-lg">
                    ${formatCurrency(estimateRenewalCommission(lease.spaces?.total_sf || 0))}
                  </div>
                  <div className="text-sm text-gray-600">Est. Commission</div>
                  <div className="text-sm text-gray-600">
                    ${lease.rent_psf}/SF Current
                  </div>
                  
                  <div className="flex gap-1 mt-2">
                    <Button size="sm" variant="outline">
                      Contact
                    </Button>
                    <Button size="sm">
                      Renewal Strategy
                    </Button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
```

### **Auto-Population Status Component**
```tsx
function AutoPopulationStatus() {
  const { data: autoCreatedStats } = useQuery({
    queryKey: ['auto-created-stats'],
    queryFn: () => getAutoCreatedStats()
  });

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base flex items-center gap-2">
          <Bot className="h-4 w-4" />
          AI Auto-Population Statistics
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-4 gap-4 text-center text-sm">
          <div>
            <div className="text-2xl font-bold text-blue-600">
              {autoCreatedStats?.properties || 0}
            </div>
            <div className="text-gray-600">Properties</div>
          </div>
          <div>
            <div className="text-2xl font-bold text-green-600">
              {autoCreatedStats?.companies || 0}
            </div>
            <div className="text-gray-600">Companies</div>
          </div>
          <div>
            <div className="text-2xl font-bold text-purple-600">
              {autoCreatedStats?.contacts || 0}
            </div>
            <div className="text-gray-600">Contacts</div>
          </div>
          <div>
            <div className="text-2xl font-bold text-orange-600">
              {autoCreatedStats?.spaces || 0}
            </div>
            <div className="text-gray-600">Spaces</div>
          </div>
        </div>
        
        {autoCreatedStats?.last_auto_creation && (
          <div className="text-xs text-gray-500 mt-3 text-center">
            Last auto-creation: {formatRelativeTime(autoCreatedStats.last_auto_creation)}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
```

---

## Data Management & Real-time Features

### **Supabase Integration**
```tsx
// Real-time lead updates
function useLeadUpdates() {
  const [leads, setLeads] = useState<Lead[]>([]);
  
  useEffect(() => {
    const subscription = supabase
      .from('leads')
      .on('*', payload => {
        if (payload.eventType === 'INSERT') {
          setLeads(prev => [...prev, payload.new]);
        } else if (payload.eventType === 'UPDATE') {
          setLeads(prev => prev.map(lead => 
            lead.id === payload.new.id ? payload.new : lead
          ));
        }
      })
      .subscribe();
    
    return () => subscription.unsubscribe();
  }, []);
  
  return leads;
}

// AI opportunity notifications  
function useAIOpportunityAlerts() {
  useEffect(() => {
    const subscription = supabase
      .from('ai_opportunities')
      .on('INSERT', payload => {
        if (payload.new.confidence_score >= 90) {
          showNotification({
            title: "High Confidence Opportunity",
            description: payload.new.opportunity_title,
            action: () => router.push(`/leads/${payload.new.id}`)
          });
        }
      })
      .subscribe();
    
    return () => subscription.unsubscribe();
  }, []);
}
```

### **Row Level Security Implementation**
```sql
-- Admin team access to AI features
CREATE POLICY admin_ai_access ON ai_agents
FOR ALL USING (
  EXISTS (
    SELECT 1 FROM users 
    WHERE users.id = auth.uid() 
    AND users.user_type = 'admin_team'
  )
);

-- Team isolation for standard features
CREATE POLICY team_leads_access ON leads  
FOR ALL USING (
  team_id IN (
    SELECT team_id FROM users
    WHERE users.id = auth.uid()
  )
);
```

---

## Communication Integration

### **Resend Email Integration**
```tsx
// Email campaign component
function EmailCampaignBuilder() {
  const [campaign, setCampaign] = useState<CampaignConfig>();
  
  const sendCampaign = async () => {
    await fetch('/api/campaigns/send', {
      method: 'POST',
      body: JSON.stringify({
        template_id: campaign.template_id,
        recipients: campaign.recipients,
        personalization: campaign.personalization
      })
    });
  };
  
  return (
    <div className="space-y-4">
      <TemplateSelector />
      <RecipientSelector />
      <PersonalizationEditor />
      <CampaignPreview />
      <Button onClick={sendCampaign}>Send Campaign</Button>
    </div>
  );
}
```

### **Twilio SMS Integration**
```tsx
// SMS campaign component
function SMSCampaignBuilder() {
  const sendSMS = async (message: string, recipients: Contact[]) => {
    await fetch('/api/sms/send', {
      method: 'POST',
      body: JSON.stringify({
        message,
        recipients: recipients.map(r => r.mobile),
        campaign_id: campaign.id
      })
    });
  };
  
  return (
    <div className="space-y-4">
      <SMSMessageEditor />
      <SMSRecipientList />
      <SMSPreview />
      <Button onClick={() => sendSMS(message, recipients)}>
        Send SMS Campaign
      </Button>
    </div>
  );
}
```

---

## Mobile Experience

### **Progressive Web App Features**
```tsx
// Service worker for offline functionality
function registerServiceWorker() {
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/sw.js');
  }
}

// Mobile-optimized components
function MobileLeadCard({ lead }: { lead: Lead }) {
  return (
    <Card className="p-4 mb-4">
      <div className="flex justify-between items-start mb-2">
        <h3 className="font-semibold text-lg truncate">
          {lead.title}
        </h3>
        <Badge variant={getStatusVariant(lead.status)}>
          {lead.status}
        </Badge>
      </div>
      
      <div className="space-y-2 text-sm text-gray-600">
        <div className="flex justify-between">
          <span>AI Score:</span>
          <span className="font-medium">{lead.ai_confidence_score}</span>
        </div>
        <div className="flex justify-between">
          <span>Revenue:</span>
          <span className="font-medium">
            {formatCurrency(lead.revenue_potential)}
          </span>
        </div>
      </div>
      
      {/* Mobile action buttons */}
      <div className="flex gap-2 mt-4">
        <Button size="sm" variant="outline">
          Call
        </Button>
        <Button size="sm" variant="outline">
          Text
        </Button>
        <Button size="sm">
          View Details
        </Button>
      </div>
    </Card>
  );
}
```

---

## Performance Optimization

### **Code Splitting & Lazy Loading**
```tsx
// Lazy load admin-only components
const AIAgentsPage = lazy(() => import('./ai-agents/page'));
const MarketIntelPage = lazy(() => import('./market-intel/page'));

// Route-based code splitting
function AdminRoute({ children }: { children: React.ReactNode }) {
  const { userType } = useAuth();
  
  if (userType !== 'admin_team') {
    return <Redirect to="/dashboard" />;
  }
  
  return (
    <Suspense fallback={<PageSkeleton />}>
      {children}
    </Suspense>
  );
}
```

### **Data Loading Optimization**
```tsx
// Infinite scroll for large datasets
function useInfiniteLeads() {
  return useInfiniteQuery({
    queryKey: ['leads'],
    queryFn: ({ pageParam = 0 }) =>
      supabase
        .from('leads')
        .select('*')
        .range(pageParam * 50, (pageParam + 1) * 50 - 1),
    getNextPageParam: (lastPage, allPages) =>
      lastPage.length === 50 ? allPages.length : undefined,
  });
}

// Optimistic updates for better UX
function useOptimisticLeadUpdate() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: updateLead,
    onMutate: async (newLead) => {
      await queryClient.cancelQueries(['leads']);
      const previousLeads = queryClient.getQueryData(['leads']);
      
      queryClient.setQueryData(['leads'], old => 
        old?.map(lead => 
          lead.id === newLead.id ? { ...lead, ...newLead } : lead
        )
      );
      
      return { previousLeads };
    },
    onError: (err, newLead, context) => {
      queryClient.setQueryData(['leads'], context?.previousLeads);
    },
  });
}
```

---

## Security Implementation

### **Authentication & Authorization**
```tsx
// Route protection
function ProtectedRoute({ 
  children, 
  requiredUserType 
}: { 
  children: React.ReactNode;
  requiredUserType?: 'admin_team' | 'standard_saas';
}) {
  const { user, userType, loading } = useAuth();
  
  if (loading) return <LoadingSpinner />;
  if (!user) return <Redirect to="/login" />;
  
  if (requiredUserType && userType !== requiredUserType) {
    return <UnauthorizedPage />;
  }
  
  return <>{children}</>;
}

// API route protection  
export async function POST(request: Request) {
  const session = await getServerSession();
  
  if (!session) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }
  
  // Check user permissions
  const user = await getUserFromSession(session);
  if (user.user_type !== 'admin_team') {
    return NextResponse.json({ error: 'Forbidden' }, { status: 403 });
  }
  
  // Process request
  return NextResponse.json({ success: true });
}
```

---

## Deployment & DevOps

### **Vercel Deployment Configuration**
```json
{
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/next"
    }
  ],
  "env": {
    "NEXT_PUBLIC_SUPABASE_URL": "@supabase_url",
    "NEXT_PUBLIC_SUPABASE_ANON_KEY": "@supabase_anon_key",
    "SUPABASE_SERVICE_ROLE_KEY": "@supabase_service_key",
    "RESEND_API_KEY": "@resend_api_key",
    "TWILIO_ACCOUNT_SID": "@twilio_account_sid",
    "TWILIO_AUTH_TOKEN": "@twilio_auth_token"
  },
  "functions": {
    "app/api/**": {
      "runtime": "nodejs18.x"
    }
  }
}
```

### **Performance Monitoring**
```tsx
// Analytics tracking
function trackUserAction(action: string, properties: Record<string, any>) {
  // Track user interactions
  analytics.track(action, {
    ...properties,
    user_type: user.user_type,
    team_id: user.team_id,
    timestamp: new Date().toISOString()
  });
}

// Error boundary with reporting
function ErrorBoundary({ children }: { children: React.ReactNode }) {
  return (
    <Sentry.ErrorBoundary fallback={ErrorFallback}>
      {children}
    </Sentry.ErrorBoundary>
  );
}
```

---

## Success Metrics & KPIs

### **User Experience Metrics**
- **Page Load Time**: <2 seconds for all pages
- **Time to Interactive**: <3 seconds
- **Mobile Performance**: 90+ Lighthouse score
- **User Engagement**: Session duration >10 minutes
- **Feature Adoption**: 80%+ monthly active feature usage

### **Business Impact Metrics**
- **Lead Conversion Rate**: AI leads → Deals
- **Revenue Per User**: Monthly recurring revenue
- **User Retention**: 90%+ monthly retention
- **Customer Satisfaction**: 4.5+ star rating
- **Competitive Advantage**: Unique AI features not available elsewhere

### **Technical Performance**
- **Uptime**: 99.9% availability
- **Database Performance**: <100ms query response time
- **API Response Time**: <500ms average
- **Error Rate**: <0.1% of requests
- **Security**: Zero security incidents

FlowAI represents the future of commercial real estate brokerage - a platform where AI agents work alongside human brokers to create predictive opportunities, automate relationship nurturing, and generate unprecedented revenue growth through strategic intelligence and systematic execution.