"""
Messaging service for sending donation confirmations and reminders.
Supports SMS and WhatsApp notifications.
"""

from datetime import datetime, timedelta
from app.extensions import db
from app.models.logs import Message
from app.models.donor import Donor
from app.models.funds import Donation
from sqlalchemy import and_
import logging

logger = logging.getLogger(__name__)


class MessagingService:
    """Service for handling donor notifications via SMS and WhatsApp."""
    
    @staticmethod
    def format_amount(amount):
        """Format amount in PKR with thousands separator."""
        return f"PKR {amount:,.2f}"
    
    @staticmethod
    def create_donation_confirmation_message(donation):
        """
        Create a thank you message for a donation received.
        
        Args:
            donation: Donation object
            
        Returns:
            str: Formatted message text
        """
        donor_name = donation.donor.name.split()[0]  # First name only
        amount_text = MessagingService.format_amount(donation.amount)
        date_text = donation.date_received.strftime('%d %B %Y')
        
        message = (
            f"Assalamu Alaikum {donor_name},\n\n"
            f"JazakAllah Khair for your generous donation of {amount_text} "
            f"received on {date_text}.\n\n"
            f"May Allah accept your contribution and bless you abundantly.\n\n"
            f"Receipt #{donation.receipt_number or 'N/A'}\n"
            f"Masjid Fund Management"
        )
        
        return message
    
    @staticmethod
    def create_pledge_reminder_message(donor):
        """
        Create a reminder message for monthly pledge.
        
        Args:
            donor: Donor object
            
        Returns:
            str: Formatted message text
        """
        donor_name = donor.name.split()[0]  # First name only
        amount_text = MessagingService.format_amount(donor.monthly_pledge)
        pledge_day = donor.pledge_day_of_month
        
        message = (
            f"Assalamu Alaikum {donor_name},\n\n"
            f"This is a friendly reminder about your monthly pledge of {amount_text}, "
            f"typically due on the {pledge_day}th of each month.\n\n"
            f"JazakAllah Khair for your continued support!\n\n"
            f"Masjid Fund Management"
        )
        
        return message
    
    @staticmethod
    def create_message_record(donor_id, message_type, channel, text):
        """
        Create a message record in the database.
        
        Args:
            donor_id: ID of the donor
            message_type: 'confirmation' or 'reminder'
            channel: 'sms' or 'whatsapp'
            text: Message text
            
        Returns:
            Message: Created message object
        """
        message = Message(
            donor_id=donor_id,
            message_type=message_type,
            channel=channel,
            text=text,
            status='pending'
        )
        
        db.session.add(message)
        db.session.commit()
        
        logger.info(f"Created {message_type} message for donor {donor_id} via {channel}")
        return message
    
    @staticmethod
    def send_donation_confirmation(donation, simulate=True):
        """
        Send donation confirmation to donor.
        
        Args:
            donation: Donation object
            simulate: If True, just creates message record without actual sending
            
        Returns:
            Message: Created message object or None
        """
        donor = donation.donor
        
        # Check if donor has active status and a phone number
        if not donor.is_active or not donor.phone:
            logger.warning(f"Cannot send message to donor {donor.id}: inactive or no phone")
            return None
        
        # Get donor's preferred channel
        channel = donor.preferred_channel.lower()
        if channel not in ['sms', 'whatsapp']:
            logger.warning(f"Invalid channel '{channel}' for donor {donor.id}, defaulting to SMS")
            channel = 'sms'
        
        # Create message text
        message_text = MessagingService.create_donation_confirmation_message(donation)
        
        # Create message record
        message = MessagingService.create_message_record(
            donor_id=donor.id,
            message_type='confirmation',
            channel=channel,
            text=message_text
        )
        
        if simulate:
            # In simulation mode, mark as sent immediately
            message.status = 'simulated'
            message.sent_at = datetime.utcnow()
            message.provider_response = 'Simulated send - no actual message sent'
            db.session.commit()
            logger.info(f"Simulated sending confirmation message {message.id}")
        else:
            # TODO: Integrate with actual SMS/WhatsApp provider (Twilio, etc.)
            # For now, just mark as pending
            logger.info(f"Message {message.id} queued for sending")
        
        return message
    
    @staticmethod
    def send_pledge_reminder(donor, simulate=True):
        """
        Send pledge reminder to donor.
        
        Args:
            donor: Donor object
            simulate: If True, just creates message record without actual sending
            
        Returns:
            Message: Created message object or None
        """
        # Check if donor has active status, monthly pledge, and phone number
        if not donor.is_active or not donor.monthly_pledge or donor.monthly_pledge <= 0 or not donor.phone:
            logger.warning(f"Cannot send reminder to donor {donor.id}: inactive, no pledge, or no phone")
            return None
        
        # Check if reminder was sent recently (within last 25 days)
        recent_reminder = Message.query.filter(
            and_(
                Message.donor_id == donor.id,
                Message.message_type == 'reminder',
                Message.sent_at >= datetime.utcnow() - timedelta(days=25)
            )
        ).first()
        
        if recent_reminder:
            logger.info(f"Skipping reminder for donor {donor.id}: sent recently on {recent_reminder.sent_at}")
            return None
        
        # Get donor's preferred channel
        channel = donor.preferred_channel.lower()
        if channel not in ['sms', 'whatsapp']:
            channel = 'sms'
        
        # Create message text
        message_text = MessagingService.create_pledge_reminder_message(donor)
        
        # Create message record
        message = MessagingService.create_message_record(
            donor_id=donor.id,
            message_type='reminder',
            channel=channel,
            text=message_text
        )
        
        if simulate:
            # In simulation mode, mark as sent immediately
            message.status = 'simulated'
            message.sent_at = datetime.utcnow()
            message.provider_response = 'Simulated send - no actual message sent'
            db.session.commit()
            logger.info(f"Simulated sending reminder message {message.id}")
        else:
            # TODO: Integrate with actual SMS/WhatsApp provider
            logger.info(f"Reminder message {message.id} queued for sending")
        
        return message
    
    @staticmethod
    def get_donors_needing_reminders():
        """
        Get list of donors who need pledge reminders.
        
        Returns:
            list: List of Donor objects who need reminders
        """
        today = datetime.utcnow()
        current_day = today.day
        
        # Get active donors with monthly pledges
        donors = Donor.query.filter(
            and_(
                Donor.is_active == True,
                Donor.monthly_pledge > 0,
                Donor.phone.isnot(None)
            )
        ).all()
        
        donors_needing_reminder = []
        
        for donor in donors:
            # Check if it's around their pledge day (±2 days)
            pledge_day = donor.pledge_day_of_month
            if abs(current_day - pledge_day) <= 2:
                # Check if they haven't donated this month yet
                current_month_start = today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                donation_this_month = Donation.query.filter(
                    and_(
                        Donation.donor_id == donor.id,
                        Donation.date_received >= current_month_start
                    )
                ).first()
                
                if not donation_this_month:
                    donors_needing_reminder.append(donor)
        
        return donors_needing_reminder
    
    @staticmethod
    def get_message_history(donor_id=None, limit=50):
        """
        Get message history.
        
        Args:
            donor_id: If provided, filter by donor ID
            limit: Maximum number of messages to return
            
        Returns:
            list: List of Message objects
        """
        query = Message.query.order_by(Message.id.desc())
        
        if donor_id:
            query = query.filter(Message.donor_id == donor_id)
        
        return query.limit(limit).all()
    
    @staticmethod
    def get_message_stats():
        """
        Get messaging statistics.
        
        Returns:
            dict: Statistics about messages
        """
        total_messages = Message.query.count()
        confirmations = Message.query.filter_by(message_type='confirmation').count()
        reminders = Message.query.filter_by(message_type='reminder').count()
        
        pending = Message.query.filter_by(status='pending').count()
        sent = Message.query.filter(Message.status.in_(['sent', 'simulated'])).count()
        failed = Message.query.filter_by(status='failed').count()
        
        return {
            'total': total_messages,
            'confirmations': confirmations,
            'reminders': reminders,
            'pending': pending,
            'sent': sent,
            'failed': failed
        }


# Convenience functions for easy import and use
def send_donation_thank_you(donation):
    """Send thank you message for donation."""
    return MessagingService.send_donation_confirmation(donation, simulate=True)


def send_pledge_reminder_to_donor(donor):
    """Send pledge reminder to specific donor."""
    return MessagingService.send_pledge_reminder(donor, simulate=True)


def send_reminders_to_all_due_donors():
    """Send reminders to all donors who need them."""
    donors = MessagingService.get_donors_needing_reminders()
    results = []
    
    for donor in donors:
        message = MessagingService.send_pledge_reminder(donor, simulate=True)
        if message:
            results.append(message)
    
    return results
