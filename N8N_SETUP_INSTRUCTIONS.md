# N8N Commercial Real Estate Email Campaign Setup

## Overview
This automated workflow sends a 3-email sequence to 244 commercial property owners over 30 days, using your Microsoft Outlook account (jgrijalva@lee-associates.com).

## Quick Stats
- **Total Contacts**: 244 (after deduplication)
- **Daily Volume**: ~40 contacts per day (6 batches over 6 business days)
- **Email Sequence**: 3 emails over 14 days per contact
- **Rate Limiting**: 2-5 minutes between each email
- **Schedule**: Monday-Friday, 9 AM Pacific

## Setup Steps

### 1. Upload Files to N8N Cloud

**Upload these files to your n8n cloud instance:**
```
processed_property_contacts.csv  (your cleaned contact data)
n8n_automated_cre_workflow.json (the workflow)
```

### 2. Configure Environment Variables

In n8n Cloud, go to Settings > Environment Variables and add:

```
CAMPAIGN_START_DATE = 2025-09-18  (or your desired start date)
CSV_FILE_PATH = /data/processed_property_contacts.csv
```

### 3. Setup Microsoft Outlook OAuth2

1. In n8n, go to **Credentials** > **Add Credential**
2. Select **Microsoft Outlook OAuth2 API**
3. Follow the OAuth setup process with your jgrijalva@lee-associates.com account
4. Make sure to grant **Mail.Send** permissions

### 4. Import the Workflow

1. Go to **Workflows** > **Import from File**
2. Upload `n8n_automated_cre_workflow.json`
3. The workflow will be named: "Automated CRE Email Campaign - 30 Day Sequence"

### 5. Configure the Workflow

1. Open the imported workflow
2. Click on each **Microsoft Outlook** node and select your OAuth2 credential
3. Verify the CSV file path in the **Load All Contacts** node
4. Test the workflow with a single execution

## How It Works

### Daily Automation
- **Trigger**: Runs every weekday at 9 AM Pacific
- **Smart Batching**: Automatically determines which emails to send based on:
  - Day 1-6: Email 1 to new batches
  - Day 8+: Email 2 to contacts from 7 days ago
  - Day 15+: Email 3 to contacts from 14 days ago

### Email Sequence
1. **Email 1**: "Institutional Buyer Seeking Off-Market CA Commercial Properties"
2. **Email 2** (7 days later): "CA Commercial Market Update + Previous Inquiry"
3. **Email 3** (7 days later): "Final Outreach - Institutional Buyer Opportunity"

### Rate Limiting
- Random 2-5 minute delays between each email
- Processes all email types (1, 2, 3) in parallel
- Respects business hours and weekdays only

### Progress Tracking
- Updates CSV file with send dates
- Logs all email activity
- Prevents duplicate sends

## Email Content Features

### Personalization
- Uses first names: "Dear Roger" vs "Dear Property Owner"
- Includes specific property details in each email
- Professional Lee & Associates branding

### Professional Elements
- Sale-leaseback positioning as an option
- Realistic 30-45 day closing timelines
- CRE compliance disclaimers
- Professional contact signatures

## Monitoring & Management

### Check Progress
1. View **Executions** in n8n to see daily runs
2. Check the updated CSV file for send tracking
3. Monitor your Outlook sent folder

### Pause/Resume
- **Pause**: Disable the Schedule Trigger
- **Resume**: Re-enable the Schedule Trigger
- **Stop**: Delete or archive the workflow

### Response Handling
- Replies will go to jgrijalva@lee-associates.com
- Manually update CSV if someone responds (set `responded = true`)

## Expected Timeline

```
Week 1: Send Email 1 to all 244 contacts (Days 1-6)
Week 2: Send Email 2 to Week 1 contacts (Days 8-13)
Week 3: Send Email 3 to Week 1 contacts (Days 15-20)
Week 4: Buffer for responses and manual follow-up
```

## Troubleshooting

### Common Issues
1. **OAuth Expired**: Re-authenticate Microsoft Outlook credential
2. **Rate Limiting**: n8n handles this automatically with random delays
3. **File Path**: Ensure CSV file is uploaded to correct path
4. **Timezone**: Workflow uses system timezone, adjust cron if needed

### Manual Overrides
- Change `CAMPAIGN_START_DATE` to reset the day calculation
- Modify batch sizes by editing the contact filtering logic
- Adjust rate limiting by changing the Wait node duration

## Compliance Notes

### Professional Standards
- CRE-appropriate messaging and timelines
- Lee & Associates branding and disclaimers
- Professional contact information
- Proper unsubscribe language

### Email Deliverability
- Uses your authenticated Microsoft account
- Rate limiting protects domain reputation
- Professional content reduces spam risk
- Personalization improves engagement

## Success Metrics to Track

1. **Email Delivery Rate**: Should be 95%+ with Outlook
2. **Open Rates**: Target 20-30% for commercial outreach
3. **Response Rate**: Target 2-5% for institutional buyer inquiries
4. **Meeting Conversions**: Track calls scheduled from responses

Start the workflow and let it run automatically! The system will handle all timing, personalization, and progress tracking.