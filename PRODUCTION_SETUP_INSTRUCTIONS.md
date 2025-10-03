# Production CRE Email Campaign Setup Guide

## Overview
This is a **production-ready** email campaign system that uses Microsoft Excel Online for real-time progress tracking and prevents duplicate emails.

## Files You Have
1. `n8n_production_excel_workflow.json` - Production workflow
2. `CRE_Campaign_Contacts.xlsx` - Your 244 contacts in Excel format
3. This setup guide

## Step-by-Step Setup

### Step 1: Upload Excel File to OneDrive

1. **Upload to OneDrive:**
   - Go to onedrive.live.com
   - Upload `CRE_Campaign_Contacts.xlsx`
   - Note the file location/path

2. **Share the File:**
   - Right-click the file in OneDrive
   - Click "Share"
   - Make sure your Microsoft account has edit permissions
   - Copy the file ID from the URL (you'll need this)

### Step 2: Setup n8n Cloud

1. **Import Workflow:**
   - Go to your n8n Cloud dashboard
   - Import `n8n_production_excel_workflow.json`

2. **Configure Microsoft Excel Credentials:**
   - Go to Credentials in n8n
   - Add "Microsoft Excel OAuth2 API" credential
   - Authenticate with your Microsoft account
   - Grant permissions for Excel access

3. **Configure Microsoft Outlook Credentials:**
   - Add "Microsoft Outlook OAuth2 API" credential
   - Authenticate with jgrijalva@lee-associates.com
   - Grant Mail.Send permissions

### Step 3: Configure Workflow Nodes

#### A. Set Campaign Start Date
1. Open the **"Calculate Campaign Day"** node
2. Change this line: `const campaignStart = new Date('2025-09-18');`
3. Set your actual campaign start date

#### B. Configure Excel Nodes
1. **"Read Contacts from Excel" node:**
   - Select your Excel credential
   - Choose your uploaded Excel file
   - Select "Contacts" worksheet
   - Set "Data starts in row: 2"
   - Set "First row contains headers: Yes"

2. **"Update Excel Progress" node:**
   - Select same Excel credential
   - Choose same Excel file
   - Select "Contacts" worksheet
   - Set lookup column to "email"

#### C. Configure Outlook Node
1. **"Send Email via Outlook" node:**
   - Select your Outlook credential
   - Verify sender is set to: jgrijalva@lee-associates.com

### Step 4: Test the Workflow

1. **Manual Test:**
   - Run the workflow manually first
   - Check if it reads your Excel data correctly
   - Verify email formatting looks good

2. **Small Batch Test:**
   - Temporarily modify the Excel file to have only 2-3 contacts
   - Run a full test including email sending
   - Verify Excel gets updated after emails are sent

3. **Enable Schedule:**
   - Once testing is successful, enable the daily schedule
   - The workflow will run automatically at 9 AM (Mon-Fri)

## How the Production System Works

### Daily Automation
```
9 AM Daily Trigger →
Calculate Campaign Day →
Read All Contacts from Excel →
Determine Today's Emails →
Send Emails (with 2-5 min delays) →
Update Excel Progress →
Log Results
```

### Email Sequence Logic
- **Day 1-6:** Send Email 1 to batches 1-6 (if not already sent)
- **Day 8+:** Send Email 2 to contacts where Email 1 was sent 7+ days ago
- **Day 15+:** Send Email 3 to contacts where Email 2 was sent 7+ days ago

### Progress Tracking
The Excel file gets updated in real-time:
- ✅ `email1_sent` → TRUE when Email 1 is sent
- ✅ `email1_sent_date` → Timestamp of when sent
- ✅ `email2_sent` → TRUE when Email 2 is sent
- ✅ `email2_sent_date` → Timestamp of when sent
- ✅ `email3_sent` → TRUE when Email 3 is sent
- ✅ `email3_sent_date` → Timestamp of when sent

### Built-in Safeguards
- **No Duplicate Emails:** Excel tracking prevents re-sending
- **Rate Limiting:** 2-5 minute delays between emails
- **Business Hours:** Only runs on weekdays
- **Error Handling:** Failed sends don't mark as "sent"

## Monitoring Your Campaign

### View Progress in Excel
- Open your Excel file in OneDrive anytime
- See real-time updates as emails are sent
- Track which contacts are in which stage
- Manually mark responses in the `responded` column

### View Execution Logs in n8n
- Check daily execution history
- See how many emails were sent each day
- Monitor any errors or issues

### Expected Timeline
```
Week 1 (Days 1-6):   Send Email 1 to all 244 contacts
Week 2 (Days 8-13):  Send Email 2 to Week 1 contacts
Week 3 (Days 15-20): Send Email 3 to Week 1 contacts
Week 4+:              Monitor responses, manual follow-up
```

## Campaign Management

### Pause Campaign
- In n8n, disable the "Daily 9 AM" trigger node
- Campaign stops immediately

### Resume Campaign
- Re-enable the trigger node
- Campaign continues from where it left off

### Handle Responses
- When someone responds, manually update Excel:
  - Set `responded` = TRUE
  - Set `response_date` = today's date
- This prevents further emails to that contact

### Monitor Performance
Track these metrics in your Excel file:
- **Email 1 Response Rate:** Count of `responded=TRUE` after Email 1
- **Email 2 Response Rate:** Additional responses after Email 2
- **Email 3 Response Rate:** Additional responses after Email 3
- **Total Response Rate:** All responses / 244 contacts

## Troubleshooting

### Common Issues
1. **Excel Permission Error:** Re-authenticate Excel credential
2. **Outlook Permission Error:** Re-authenticate Outlook credential
3. **File Not Found:** Verify Excel file path in workflow
4. **No Emails Sending:** Check campaign start date calculation

### Support
- Check n8n execution logs for detailed error messages
- Verify Excel file has correct column names
- Ensure all credentials are properly authenticated

## Success Metrics to Track

1. **Delivery Rate:** Should be 95%+ with Outlook
2. **Open Rates:** Target 20-30% for commercial outreach
3. **Response Rate:** Target 2-5% for institutional buyer inquiries
4. **Meeting Conversions:** Track calls scheduled from responses

## Security & Compliance

- ✅ Professional Lee & Associates branding
- ✅ CRE compliance disclaimers included
- ✅ Proper unsubscribe language
- ✅ Rate limiting protects domain reputation
- ✅ Secure Microsoft OAuth authentication

This production system will reliably deliver your $50M institutional buyer opportunity to all 244 prospects over the next 30 days with full progress tracking and no duplicate email risks.