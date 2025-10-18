# Messaging System Documentation

## Overview
The Fund Management App now includes an automated messaging system for sending donation confirmations and pledge reminders to donors via SMS and WhatsApp.

## Features

### 1. Automatic Donation Confirmations
- **Triggered**: Automatically when a donation is recorded
- **Recipient**: The donor who made the donation
- **Channel**: Uses donor's preferred communication channel (SMS or WhatsApp)
- **Content**: Thank you message with donation details and receipt number

### 2. Pledge Reminders
- **Manual**: Send to individual donors from their profile page
- **Bulk**: Send to all donors who need reminders
- **Smart Timing**: Only sends if:
  - Donor has an active monthly pledge
  - It's around their pledge day (±2 days)
  - They haven't donated this month yet
  - No reminder sent in the last 25 days

### 3. Message History
- View all messages sent
- Filter by donor
- Track message status (sent, pending, failed)
- Statistics dashboard

## User Guide

### Viewing Messages

#### All Messages
1. Click **Messages** in the navigation menu
2. View statistics: Total, Confirmations, Reminders, Sent, Pending, Failed
3. Browse message list with filters

#### Donor-Specific Messages
1. Go to a donor's profile page
2. Click **Messages** button
3. View all messages sent to that donor

### Sending Messages

#### Automatic Confirmation (on Donation)
- **When**: Automatically sent when you record a new donation
- **Who Can**: Manager or Admin (when adding donation)
- **Message Example**:
  ```
  Assalamu Alaikum Ahmed,
  
  JazakAllah Khair for your generous donation of PKR 5,000.00 
  received on 15 October 2025.
  
  May Allah accept your contribution and bless you abundantly.
  
  Receipt #D-001
  Masjid Fund Management
  ```

#### Manual Reminder (Single Donor)
- **From**: Donor profile page
- **Who Can**: Manager or Admin
- **Steps**:
  1. Go to donor's profile
  2. Click "Send Reminder" button
  3. Confirm the action
- **Message Example**:
  ```
  Assalamu Alaikum Ahmed,
  
  This is a friendly reminder about your monthly pledge of PKR 10,000.00, 
  typically due on the 15th of each month.
  
  JazakAllah Khair for your continued support!
  
  Masjid Fund Management
  ```

#### Bulk Reminders (All Due Donors)
- **From**: Messages page
- **Who Can**: Manager or Admin
- **Steps**:
  1. Go to Messages page
  2. Click "Send Bulk Reminders" button
  3. Confirm the action
- **Result**: System automatically:
  - Identifies donors whose pledge is due (±2 days)
  - Checks if they've donated this month
  - Sends reminder if criteria met
  - Skips donors who received reminder recently

## Message Types

### Confirmation Messages
- **Type**: Donation thank you
- **Trigger**: New donation recorded
- **Badge Color**: Green
- **Icon**: Check circle
- **Includes**: Donor name, amount, date, receipt number

### Reminder Messages
- **Type**: Pledge reminder
- **Trigger**: Manual or bulk send
- **Badge Color**: Blue
- **Icon**: Bell
- **Includes**: Donor name, pledge amount, pledge day

## Message Channels

### SMS
- **Icon**: Chat bubble
- **When**: Donor's preferred channel is "SMS"
- **Delivery**: Via SMS gateway (when integrated)

### WhatsApp
- **Icon**: WhatsApp logo (green)
- **When**: Donor's preferred channel is "WhatsApp"
- **Delivery**: Via WhatsApp Business API (when integrated)

## Message Status

| Status | Badge | Meaning |
|--------|-------|---------|
| Sent | Green | Message successfully delivered |
| Simulated | Green | Message created (simulation mode) |
| Pending | Yellow | Queued for sending |
| Failed | Red | Delivery failed |

## Current Mode: Simulation

⚠️ **Important**: The system is currently in **simulation mode**.

### What This Means:
- Messages are created and stored in the database
- No actual SMS or WhatsApp messages are sent
- All messages are marked as "simulated"
- You can test all functionality safely
- No costs incurred

### Why Simulation Mode?
- Requires integration with SMS/WhatsApp provider (e.g., Twilio)
- Requires API credentials and setup
- May incur costs per message
- Allows testing without provider setup

## Integration with Real Messaging (Future)

To enable actual message sending, you'll need to:

### Option 1: Twilio (Recommended)
1. **Sign up**: Create account at https://www.twilio.com
2. **Get credentials**: Account SID, Auth Token, Phone Number
3. **Update code**: Modify `app/messaging.py` to integrate Twilio
4. **Install**: `pip install twilio`
5. **Configure**: Add credentials to environment variables

### Option 2: Other Providers
- **Africa's Talking** (Good for Pakistan/Asia)
- **MSG91** (India/Pakistan)
- **WhatsApp Business API** (Official)
- **WATI** (WhatsApp automation)

## Permission Requirements

| Action | Admin | Manager | Viewer |
|--------|-------|---------|--------|
| View messages | ✅ | ✅ | ✅ |
| View message details | ✅ | ✅ | ✅ |
| Send single reminder | ✅ | ✅ | ❌ |
| Send bulk reminders | ✅ | ✅ | ❌ |
| Auto-confirmation (on donation) | ✅ | ✅ | ❌ |

## Database Structure

### Messages Table
- **id**: Unique message ID
- **donor_id**: Foreign key to donor
- **message_type**: 'confirmation' or 'reminder'
- **channel**: 'sms' or 'whatsapp'
- **text**: Message content
- **status**: 'pending', 'sent', 'simulated', 'failed'
- **provider_response**: Response from SMS/WhatsApp provider
- **sent_at**: Timestamp of sending

## API Endpoints (Routes)

| Route | Method | Permission | Description |
|-------|--------|------------|-------------|
| `/messages` | GET | All users | View message list |
| `/messages/donor/<id>` | GET | All users | View donor messages |
| `/messages/send-reminder/<id>` | POST | Manager/Admin | Send reminder to donor |
| `/messages/send-bulk-reminders` | POST | Manager/Admin | Send bulk reminders |
| `/messages/preview/<id>` | GET | All users | Preview message |

## Configuration Options

### In `app/messaging.py`:

```python
# Change simulation mode
simulate=True  # Default: True (no actual sending)
simulate=False # Set to False when provider integrated

# Message templates can be customized in:
create_donation_confirmation_message()
create_pledge_reminder_message()
```

### Customization:
- Edit message templates to change wording
- Add organization name/branding
- Include additional information
- Change date formats
- Add Arabic text

## Troubleshooting

### Messages not appearing
**Check**:
- Donor has phone number
- Donor is active
- Donor has preferred channel set

### Can't send reminder
**Possible reasons**:
- Donor has no monthly pledge
- Reminder sent recently (< 25 days)
- Donor already donated this month
- Not within pledge day window (±2 days)

### Bulk reminders sent 0 messages
**Check**:
- Are donors' pledge days close to today?
- Have they already donated this month?
- Were reminders sent recently?

## Best Practices

### 1. Donor Setup
- Always enter phone numbers
- Set preferred communication channel
- Configure monthly pledge and pledge day
- Keep donors active

### 2. Timing
- Send bulk reminders weekly (catches all pledge days)
- Don't spam - system prevents duplicate reminders
- Check message history before manual send

### 3. Content
- Keep messages concise and respectful
- Include essential information only
- Use Islamic greetings appropriately
- Always include organization name

### 4. Testing
- Test with your own phone number first
- Verify message content in preview
- Check simulation mode works correctly
- Review message history regularly

## Statistics Dashboard

The Messages page shows:
- **Total Messages**: All messages ever sent
- **Confirmations**: Donation thank you messages
- **Reminders**: Pledge reminder messages
- **Sent**: Successfully delivered messages
- **Pending**: Waiting to be sent
- **Failed**: Delivery failures

## Future Enhancements

Potential features to add:
- [ ] Scheduled reminders (cron job)
- [ ] Custom message templates per donor
- [ ] Email notifications
- [ ] Message delivery reports
- [ ] Unsubscribe option
- [ ] Two-way messaging
- [ ] Message analytics
- [ ] Cost tracking per message
- [ ] Retry failed messages
- [ ] Message queue management

## Example Workflow

### Recording a Donation
1. Manager logs in
2. Goes to Donations → Record Donation
3. Fills form: Donor, Amount, Date, Method
4. Clicks Submit
5. **System automatically**:
   - Saves donation to database
   - Creates confirmation message
   - "Sends" message (simulation)
   - Shows success with message notification
6. Donor sees thank you message (in real implementation)

### Sending Monthly Reminders
1. Admin logs in on the 15th of month
2. Goes to Messages page
3. Clicks "Send Bulk Reminders"
4. **System automatically**:
   - Finds donors with pledge day around 15th (13-17)
   - Checks if they donated this month
   - Creates reminder messages for those who haven't
   - Marks messages as sent
   - Shows count of reminders sent

## Support

For questions or issues:
1. Check this documentation
2. View message in preview mode to debug
3. Check donor profile completeness
4. Review message history for patterns
5. Verify permissions for your role

---

**Version**: 1.0  
**Last Updated**: October 2025  
**Status**: Simulation Mode (No actual messages sent)
