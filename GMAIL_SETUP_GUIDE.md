# Gmail App Password Setup Guide for VitalizeAI

## Current Issue
The Gmail app password authentication is failing with error: **535 - Username and Password not accepted**

This means the current app password (`xtjnzpvpohqyrtft`) is either:
- Expired or revoked
- Incorrect
- The Gmail account has disabled app passwords

## How to Fix

### Step 1: Enable 2-Step Verification
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Sign in with `nutrilogic79@gmail.com`
3. Under "Signing in to Google", click on **2-Step Verification**
4. Follow the prompts to enable it if not already enabled

### Step 2: Generate New App Password
1. Go to [Google App Passwords](https://myaccount.google.com/apppasswords)
2. Sign in with `nutrilogic79@gmail.com`
3. In the "Select app" dropdown, choose **Mail**
4. In the "Select device" dropdown, choose **Windows Computer**
5. Click **Generate**
6. Google will display a 16-character password (e.g., `abcd efgh ijkl mnop`)
7. **Copy this password** (you can remove spaces or keep them, Django will handle it)

### Step 3: Update VitalizeAI Settings
1. Open `c:\Users\T470S\Desktop\SEM4PROJECT\nutrilogic\settings.py`
2. Find the line: `EMAIL_HOST_PASSWORD = 'xtjnzpvpohqyrtft'`
3. Replace the old password with your new 16-character password
4. Remove any spaces from the password
5. Example: `EMAIL_HOST_PASSWORD = 'abcdefghijklmnop'`

### Step 4: Switch to SMTP Backend
1. In the same `settings.py` file, find these lines:
   ```python
   # For development - prints emails to console (CURRENTLY ACTIVE)
   EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
   
   # For production - sends actual emails via Gmail SMTP (UNCOMMENT AFTER FIXING PASSWORD)
   # EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   ```

2. Comment out the console backend and uncomment the SMTP backend:
   ```python
   # For development - prints emails to console
   # EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
   
   # For production - sends actual emails via Gmail SMTP
   EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   ```

### Step 5: Test Email Configuration
1. Run the test script:
   ```
   python test_email.py
   ```
2. Check for success message: ✅ SUCCESS! Test email sent successfully!
3. Check the inbox of `nutrilogic79@gmail.com` for the test email

### Step 6: Test Password Reset Flow
1. Start the development server: `python manage.py runserver`
2. Navigate to: `http://127.0.0.1:8000/users/password-reset/`
3. Enter a registered email address
4. Check the email inbox for the password reset email
5. Click the reset link and set a new password
6. Log in with the new password to verify it works

## Current Configuration (Console Backend)

For now, the system is configured to print emails to the console instead of sending them via Gmail. This allows you to test the password reset flow without fixing the Gmail authentication.

When you request a password reset, the email will appear in the terminal/console where the Django server is running.

## Troubleshooting

### Email still not sending after updating password
- Verify 2-Step Verification is enabled
- Make sure you're using an **App Password**, not your regular Gmail password
- Check if Gmail has blocked the login attempt (check your email for security alerts)
- Try generating a new app password

### Can't access App Passwords page
- 2-Step Verification must be enabled first
- Make sure you're signed in to the correct Google account

### Email goes to spam
- This is normal for development. Mark it as "Not Spam"
- For production, consider using a dedicated email service like SendGrid or Amazon SES
