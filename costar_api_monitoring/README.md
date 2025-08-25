# CoStar API Network Monitor

A PyDoll-powered tool for monitoring and documenting CoStar's API endpoints by capturing live network traffic.

## Overview

This tool logs into CoStar, enables network monitoring, and passively captures all API requests to `product.costar.com/*` as you browse the platform manually. It automatically generates comprehensive API documentation from the captured traffic.

## Features

- **🔐 Automated Login**: Uses existing CoStar credentials from your .env file
- **🔍 Smart Monitoring**: Captures only JSON API requests to product.costar.com (ignores static assets)
- **📋 Auto Documentation**: Generates complete API documentation with examples
- **💾 Data Export**: Saves requests, responses, and documentation in multiple formats
- **👆 Manual Control**: You browse CoStar normally while the script captures everything

## Setup

1. **Prerequisites**:
   - Python 3.8+
   - Chrome browser installed
   - CoStar credentials in `.env` file:
     ```
     COSTAR_USERNAME=your_username
     COSTAR_PW=your_password
     ```

2. **Dependencies**: Already included in main project `requirements.txt`

## Usage

### Quick Start
```bash
cd costar_api_monitoring
python run_api_monitor.py
```

### Process Flow
1. **Login**: Script opens Chrome and auto-fills your credentials
2. **QR Authentication**: Scan QR code with your mobile device
3. **Monitoring**: Once logged in, browse CoStar normally
4. **Capture**: All API calls are automatically logged
5. **Documentation**: Press Ctrl+C to generate final API docs

### Output Files

All data is saved to `sessions/api_monitoring_YYYYMMDD_HHMMSS/`:

- **requests_*.json**: All captured HTTP requests
- **responses_*.json**: All captured HTTP responses  
- **request_response_map_*.json**: Request/response correlation
- **discovered_endpoints_*.txt**: Simple endpoint list
- **documentation/api_documentation_*.md**: Complete API docs

## Example Output

The tool captures and documents JSON API traffic:

```
📤 POST https://product.costar.com/bff2/property/search/list-spaces
📥 200 https://product.costar.com/bff2/property/search/list-spaces
📤 GET https://product.costar.com/pds/leaseDeals/12345
📥 200 https://product.costar.com/pds/leaseDeals/12345
```

**Filtering Logic:**
- ✅ JSON API requests (`application/json` content-type)
- ✅ API endpoints containing `/api/`, `/bff/`, `/pds/`
- ✅ POST/PUT/PATCH requests (likely to carry JSON data)
- ❌ Static assets (images, CSS, JS files)
- ❌ HTML page requests

Generated documentation includes:
- HTTP methods and endpoints
- Request headers and payloads
- Response headers and bodies
- JSON schema examples
- Error responses

## Use Cases

- **API Discovery**: Map out CoStar's complete API surface
- **Integration Planning**: Understand data structures and endpoints
- **Testing**: Capture real API examples for development
- **Documentation**: Generate comprehensive API reference

## Technical Details

- **Built with**: PyDoll browser automation
- **Authentication**: Supports CoStar's QR code 2FA flow
- **Filtering**: Only captures product.costar.com requests
- **Storage**: JSON + Markdown formats
- **Real-time**: Live logging with periodic auto-saves

## Troubleshooting

- **Login Issues**: Check your .env credentials
- **Chrome Problems**: Ensure Chrome is installed and updated
- **Network Issues**: Verify internet connectivity
- **QR Code**: Make sure you scan within the timeout period

Check `costar_api_monitor.log` for detailed error information.