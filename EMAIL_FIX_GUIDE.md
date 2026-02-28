# Email Configuration Fix Guide for VitalizeAI

## Problem Identified
Gmail is rejecting the app password with error:
```
535 5.7.8 Username and Password not accepted
```

## Solution Steps

### Option 1: Generate a New App Password (Recommended)

1. **Go to Google Account Settings:**
   - Visit: https://myaccount.google.com/apppasswords
   - Sign in to `nutrilogic79@gmail.com`

2. **Verify 2-Step Verification is Enabled:**
   - If not enabled, go to: https://myaccount.google.com/signinoptions/two-step-verification
   - Enable 2-Step Verification first

3. **Generate New App Password:**
   - Select app: "Mail"
   - Select device: "Windows Computer" or "Other (Custom name)"
   - Click "Generate"
   - **Copy the 16-character password** (it will look like: `abcd efgh ijkl mnop`)

4. **Update Django Settings:**
   - Open: `c:\Users\T470S\Desktop\SEM4PROJECT\nutrilogic\settings.py`
   - Find line 176: `EMAIL_HOST_PASSWORD`
   - Replace with the new password (remove spaces): `'abcdefghijklmnop'`

5. **Test the Configuration:**
   - Run: `python test_email.py`
   - You should see: ✅ SUCCESS! Test email sent successfully!

### Option 2: Use Console Backend for Testing (Temporary)

If you just want to test the password reset flow without actually sending emails:

1. **Open:** `c:\Users\T470S\Desktop\SEM4PROJECT\nutrilogic\settings.py`
2. **Comment out line 171** and **uncomment line 168:**
   ```python
   # For development - prints emails to console
   EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
   
   # For production - sends actual emails via Gmail SMTP
   # EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   ```
3. **Restart the server** - password reset emails will now print to the terminal instead

## Current Configuration

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'nutrilogic79@gmail.com'
EMAIL_HOST_PASSWORD = 'xtjnzpvpohqyrtft'  # ⚠️ This password is being rejected
DEFAULT_FROM_EMAIL = 'VitalizeAI <nutrilogic79@gmail.com>'
```

## Testing

After updating the password, run:
```bash
python test_email.py
```

This will verify the email configuration is working correctly.

## Notes

- App passwords are specific to each device/application
- The old password `xtjn zpvp ohqy rtft` may have been revoked or expired
- Make sure to remove spaces when entering the app password in settings.py
- The Gmail account must have 2-Step Verification enabled to use app passwords
