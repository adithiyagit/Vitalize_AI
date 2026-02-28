"""
Test script to verify email configuration for VitalizeAI password reset.
Run this to check if the email settings are working correctly.
"""

import os
import sys
import django

# Add the project directory to the path
sys.path.append('c:/Users/T470S/Desktop/SEM4PROJECT')

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutrilogic.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

print("=" * 60)
print("VitalizeAI Email Configuration Test")
print("=" * 60)
print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
print(f"EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
print(f"EMAIL_HOST_PASSWORD: {'*' * len(settings.EMAIL_HOST_PASSWORD)}")
print(f"DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
print("=" * 60)

# Test sending an email
try:
    print("\nAttempting to send test email...")
    send_mail(
        subject='VitalizeAI Email Test',
        message='This is a test email from VitalizeAI. If you receive this, the email configuration is working correctly!',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['nutrilogic79@gmail.com'],  # Send to self for testing
        fail_silently=False,
    )
    print("✅ SUCCESS! Test email sent successfully!")
    print("Check the inbox of nutrilogic79@gmail.com")
except Exception as e:
    print(f"❌ ERROR: Failed to send email")
    print(f"Error details: {str(e)}")
    print("\nPossible issues:")
    print("1. App password might be incorrect")
    print("2. Gmail account might need 2-Step Verification enabled")
    print("3. 'Less secure app access' might need to be enabled")
    print("4. Network/firewall might be blocking SMTP")

print("=" * 60)
