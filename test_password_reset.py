"""
Test password reset email rendering
"""
import os
import sys
import django

# Add the project directory to the path
sys.path.append('c:/Users/T470S/Desktop/SEM4PROJECT')

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutrilogic.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.template.loader import render_to_string
from django.conf import settings

print("=" * 60)
print("Testing Password Reset Email Templates")
print("=" * 60)

# Get or create a test user
user, created = User.objects.get_or_create(
    username='testuser',
    defaults={'email': 'test@example.com'}
)
if created:
    user.set_password('testpass123')
    user.save()
    print(f"✅ Created test user: {user.username}")
else:
    print(f"✅ Using existing test user: {user.username}")

# Generate reset token
token = default_token_generator.make_token(user)
uid = urlsafe_base64_encode(force_bytes(user.pk))

print(f"\nUser ID (encoded): {uid}")
print(f"Token: {token}")

# Test email context
context = {
    'email': user.email,
    'domain': '127.0.0.1:8000',
    'site_name': 'VitalizeAI',
    'uid': uid,
    'user': user,
    'token': token,
    'protocol': 'http',
}

print("\n" + "=" * 60)
print("Testing Email Subject Template")
print("=" * 60)
try:
    subject = render_to_string('registration/password_reset_subject.txt', context)
    subject = ''.join(subject.splitlines())  # Remove newlines
    print(f"✅ Subject: {subject}")
except Exception as e:
    print(f"❌ Error rendering subject: {e}")

print("\n" + "=" * 60)
print("Testing Plain Text Email Template")
print("=" * 60)
try:
    email_body = render_to_string('registration/password_reset_email.txt', context)
    print("✅ Plain text email rendered successfully:")
    print("-" * 60)
    print(email_body)
    print("-" * 60)
except Exception as e:
    print(f"❌ Error rendering plain text email: {e}")

print("\n" + "=" * 60)
print("Testing HTML Email Template")
print("=" * 60)
try:
    html_email = render_to_string('registration/password_reset_email.html', context)
    print(f"✅ HTML email rendered successfully ({len(html_email)} characters)")
    print("Preview (first 500 chars):")
    print("-" * 60)
    print(html_email[:500])
    print("-" * 60)
except Exception as e:
    print(f"❌ Error rendering HTML email: {e}")

print("\n" + "=" * 60)
print("Testing Actual Email Sending")
print("=" * 60)
from django.core.mail import send_mail

try:
    send_mail(
        subject=subject,
        message=email_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
    print("✅ Email sent successfully!")
    print(f"Backend: {settings.EMAIL_BACKEND}")
    if 'console' in settings.EMAIL_BACKEND:
        print("⚠️  Using console backend - check console output above for email content")
    else:
        print(f"📧 Email sent to: {user.email}")
except Exception as e:
    print(f"❌ Error sending email: {e}")

print("=" * 60)
