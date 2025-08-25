# CoStar Lease Deals Collector

## Overview

This script automatically logs into CoStar and collects lease deal data for a specified geographic area (currently configured for Irvine, CA) and date range.

## What It Does

1. **Login**: Uses the same login process as the main CoStar monitor
2. **Search**: Executes a POST request to find lease deals matching specific criteria
3. **Collect Details**: For each lease deal found, retrieves detailed information
4. **Collect Contacts**: For each lease deal, retrieves associated contact information
5. **Save Data**: Organizes all data in structured folders and files

## Search Parameters

The script is currently configured to search for:
- **Location**: Irvine, CA (City ID: 25931)
- **Space Use**: Office space (SpaceUses: [1])
- **Lease Expiration**: Between August 22, 2025 and August 22, 2027
- **Geographic Bounds**: Specific lat/lng coordinates around Irvine

## API Endpoints Used

1. **Search**: `POST https://product.costar.com/pds/leasedeal/search`
2. **Details**: `GET https://product.costar.com/pds/leaseDeals/{id}`
3. **Contacts**: `GET https://product.costar.com/pds/leaseDeals/{id}/contacts`

## File Structure

```
lease_deals_sessions/
└── lease_deals_20250122_143022/
    ├── lease_deals/
    │   ├── lease_deal_257697771_20250122_143025.json
    │   ├── lease_deal_280026721_20250122_143026.json
    │   └── ...
    ├── contacts/
    │   ├── contacts_257697771_20250122_143027.json
    │   ├── contacts_280026721_20250122_143028.json
    │   └── ...
    ├── logs/
    ├── search_results_20250122_143024.json
    ├── all_lease_deals_20250122_143030.json
    ├── all_contacts_20250122_143030.json
    └── summary_20250122_143030.txt
```

## Setup

1. **Environment Variables**: Ensure your `.env` file contains:
   ```env
   COSTAR_USERNAME=your_username
   COSTAR_PW=your_password
   ```

2. **Dependencies**: Same as the main CoStar monitor:
   - pydoll
   - python-dotenv
   - All other dependencies from the main project

## Usage

```bash
python lease_deals.py
```

The script will:
1. Open Chrome browser
2. Navigate to CoStar login page
3. Fill in credentials automatically
4. Wait for QR code authentication (you must scan with mobile device)
5. Execute the lease deal search
6. Collect all lease deal details and contacts
7. Save everything to organized folder structure

## Data Collected

### Search Results
- Complete response from the lease deal search API
- Contains lease deal IDs and basic information

### Lease Deal Details
For each lease deal ID found:
- Property information
- Lease terms and conditions  
- Financial details
- Space specifications
- Building information

### Contacts
For each lease deal:
- Contact person information
- Company details
- Contact methods
- Role in the transaction

## Customization

To modify the search parameters, edit the `search_payload` in `lease_deals.py`:

```python
self.search_payload = {
    "Lease": {
        "LeaseDeal": {
            "LeaseExpirationDate": {
                "Minimum": "2025/08/22",  # Change dates
                "Maximum": "2027/08/22"
            }
        }
    },
    "Geography": {
        "Filter": {
            "Ids": [25931],  # Change city ID
            # ... other parameters
        }
    }
}
```

## Logging

- Console output shows progress
- Log file created: `lease_deals.log`
- Session-specific logs in the session folder

## Error Handling

- Rate limiting between API calls (1 second delays)
- Individual failures logged but don't stop the entire collection
- Browser cleanup on exit
- Data saved even if collection is interrupted

## Testing

Run the test script to verify configuration:
```bash
python test_lease_deals.py
```

This shows the configuration without actually running the data collection.

## Security Notes

- Uses secure credential handling via environment variables
- Maintains session cookies automatically
- Follows the same security practices as the main monitor script