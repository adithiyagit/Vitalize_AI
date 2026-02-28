"""
Test password reset with real user email: adithiyavinu.b@gmail.com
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
from django.core.mail import send_mail
from django.contrib.auth.forms import PasswordResetForm
from django.conf import settings

print("=" * 60)
print("Testing Password Reset with Real Email")
print("=" * 60)

# Check if user exists with this email
target_email = 'adithiyavinu.b@gmail.com'
users = User.objects.filter(email=target_email)

if users.exists():
    user = users.first()
    print(f"✅ Found user: {user.username}")
    print(f"   Email: {user.email}")
else:
    print(f"⚠️  No user found with email: {target_email}")
    print("   Creating a test user with this email...")
    user = User.objects.create_user(
        username='adithiya',
        email=target_email,
        password='testpass123'
    )
    print(f"✅ Created user: {user.username}")

print("\n" + "=" * 60)
print("Sending Password Reset Email")
print("=" * 60)

# Use Django's PasswordResetForm to send the email
form = PasswordResetForm({'email': target_email})
if form.is_valid():
    print("✅ Form is valid")
    
    # This will send the password reset email
    form.save(
        request=None,
        use_https=False,
        from_email=settings.DEFAULT_FROM_EMAIL,
        email_template_name='registration/password_reset_email.txt',
        html_email_template_name='registration/password_reset_email.html',
        subject_template_name='registration/password_reset_subject.txt',
    )
    
    print(f"\n✅ Password reset email sent to: {target_email}")
    print(f"\nEmail Backend: {settings.EMAIL_BACKEND}")
    
    if 'console' in settings.EMAIL_BACKEND:
        print("\n⚠️  CONSOLE BACKEND ACTIVE")
        print("The email content should appear in the console output above.")
        print("\nTo send actual emails:")
        print("1. Follow instructions in GMAIL_SETUP_GUIDE.md")
        print("2. Update EMAIL_HOST_PASSWORD in settings.py")
        print("3. Change EMAIL_BACKEND to 'django.core.mail.backends.smtp.EmailBackend'")
    else:
        print(f"\n✅ Email sent via SMTP to: {target_email}")
        print("Check the inbox (and spam folder) for the password reset email.")
else:
    print("❌ Form validation failed")
    print(f"Errors: {form.errors}")

print("=" * 60)
