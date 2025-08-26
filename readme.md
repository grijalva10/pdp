
  Market Intelligence & Lead Generation

  Build Proprietary Deal Pipeline:
  - Monitor forSale.schemas.details for new listings before they hit public markets
  - Track price changes, days on market, and seller motivation indicators
  - Identify off-market opportunities through ownership change patterns

  Tenant Rep Goldmine:
  - Use leaseComps.schemas.* to build comprehensive rent comps database
  - Track lease expirations 12-18 months out for proactive outreach
  - Identify tenants expanding/contracting based on space changes

  Competitive Intelligence

  Market Positioning:
  - Analyze comparable broker performance through propertyContacts_Info
  - Track which brokers are winning deals in specific submarkets
  - Identify underperforming listings to approach sellers

  Investment Analysis:
  - Build automated cap rate and NOI tracking from assessment.schemas.parcel
  - Create market trend reports showing price per SF movements
  - Identify value-add opportunities through building data mismatches

  Client Services & Retention

  Automated Market Reports:
  - Generate custom property reports combining all schema data
  - Create "neighborhood watch" alerts for client properties
  - Track nearby comparable sales/leases automatically

  Prospecting Automation:
  - Identify property owners nearing refinancing based on loan data
  - Find expanding tenants needing more space
  - Target developers through permit and construction data



## Search for lease deals and get data - outdated

  Step 1: Login to CoStar
  - Open browser, fill credentials, wait for QR code scan

  Step 2: Search for lease deals
  - POST to /pds/leasedeal/search with Irvine, CA criteria
  - Extract lease deal IDs from response

  Step 3: Get lease deal details
  - For each ID: GET /pds/leaseDeals/{id}
  - Save individual lease deal data

  Step 4: Get contacts
  - For each ID: GET /pds/leaseDeals/{id}/contacts
  - Save individual contact data

  Step 5: Save & cleanup
  - Create summary files, print statistics, close browser