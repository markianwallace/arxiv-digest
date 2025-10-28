# Quick Start Guide - arXiv Weekly Digest

## Fastest Setup (5 minutes)

### 1. Get Your Files
You have 5 files:
- `arxiv_weekly_digest.py` - Main script
- `requirements.txt` - Dependencies
- `test_digest.py` - Test without sending email
- `.github/workflows/weekly-digest.yml` - GitHub automation
- `README.md` - Full documentation

### 2. Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `arxiv-digest`
3. Private or Public (your choice)
4. Click "Create repository"

### 3. Upload Files
Click "uploading an existing file" and drag all 5 files/folders

### 4. Get Gmail App Password
1. Go to https://myaccount.google.com/apppasswords
2. If prompted, enable 2-Factor Authentication first
3. App name: "arXiv Digest"
4. Copy the 16-character password (looks like: `abcd efgh ijkl mnop`)

### 5. Add Secrets to GitHub
1. In your repository: Settings → Secrets and variables → Actions
2. Click "New repository secret" five times to add:

```
RECIPIENT_EMAIL = your.email@gmail.com
SENDER_EMAIL = your.email@gmail.com
SENDER_PASSWORD = abcdefghijklmnop (your app password, no spaces)
SMTP_SERVER = smtp.gmail.com
SMTP_PORT = 587
```

### 6. Test It Now
1. Go to "Actions" tab
2. Click "arXiv Weekly Digest"
3. Click "Run workflow" → "Run workflow"
4. Wait 30 seconds
5. Check your email inbox

### 7. Done!
It will now run automatically every Monday at 9 AM UTC.

## Change Email Day/Time

Edit `.github/workflows/weekly-digest.yml`:

```yaml
- cron: '0 9 * * 1'  # Monday 9 AM UTC
```

Common options:
- Monday 9 AM UTC: `'0 9 * * 1'`
- Friday 2 PM UTC: `'0 14 * * 5'`
- Sunday 8 AM UTC: `'0 8 * * 0'`

Convert to your timezone: https://www.timeanddate.com/worldclock/converter.html

## Using Other Email Providers

### Outlook/Hotmail
```
SMTP_SERVER = smtp-mail.outlook.com
SMTP_PORT = 587
```
Use your Outlook password (no app password needed)

### Yahoo
```
SMTP_SERVER = smtp.mail.yahoo.com
SMTP_PORT = 587
```
Generate app password at: https://login.yahoo.com/account/security

### ProtonMail
```
SMTP_SERVER = smtp.protonmail.com
SMTP_PORT = 587
```
Requires ProtonMail Bridge (desktop only)

## Troubleshooting

**Not receiving emails?**
- Check Actions tab for error logs
- Verify all 5 secrets are set correctly
- For Gmail, confirm 2FA is enabled and app password is correct

**Want to test locally first?**
```bash
pip install feedparser
python test_digest.py
```

This shows what the email will look like without sending it.

**Change to daily instead of weekly?**
Edit the script's `timedelta(days=7)` to `timedelta(days=1)` and change the cron to:
```yaml
- cron: '0 9 * * *'  # Every day at 9 AM UTC
```
