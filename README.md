# arXiv Weekly Digest

Automatically receive a weekly email digest with titles from arXiv's Biological Physics and Quantitative Biology categories.

## Features

- Fetches papers from the last 7 days
- Titles-only format (no abstracts)
- Single weekly email combining both categories
- Runs automatically via GitHub Actions (free)
- No server or maintenance required

## Setup Instructions

### Option 1: GitHub Actions (Recommended - Free & Automatic)

#### Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Name it something like `arxiv-digest`
3. Make it private (recommended) or public

#### Step 2: Upload Files

Upload these files to your repository:
- `arxiv_weekly_digest.py`
- `requirements.txt`
- `.github/workflows/weekly-digest.yml`

You can do this via:
- GitHub web interface (Upload files button)
- Git command line
- GitHub Desktop

#### Step 3: Set Up Email (Gmail Example)

**For Gmail:**

1. Go to your Google Account settings
2. Enable 2-Factor Authentication (required)
3. Generate an App Password:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Other (Custom name)"
   - Name it "arXiv Digest"
   - Copy the 16-character password

**For other email providers:**

Most providers support SMTP. Common settings:
- Gmail: `smtp.gmail.com:587`
- Outlook: `smtp-mail.outlook.com:587`
- Yahoo: `smtp.mail.yahoo.com:587`

#### Step 4: Configure GitHub Secrets

1. In your repository, go to Settings → Secrets and variables → Actions
2. Click "New repository secret" and add these secrets:

| Secret Name | Value | Example |
|-------------|-------|---------|
| `RECIPIENT_EMAIL` | Your email address | `yourname@gmail.com` |
| `SENDER_EMAIL` | Email used to send | `yourname@gmail.com` |
| `SENDER_PASSWORD` | App password from Step 3 | `abcd efgh ijkl mnop` |
| `SMTP_SERVER` | SMTP server address | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP port | `587` |

#### Step 5: Enable GitHub Actions

1. Go to the "Actions" tab in your repository
2. If prompted, enable GitHub Actions
3. You should see "arXiv Weekly Digest" workflow

#### Step 6: Test It

1. Go to Actions tab
2. Click "arXiv Weekly Digest" workflow
3. Click "Run workflow" button (on the right)
4. Select branch (main/master)
5. Click "Run workflow"
6. Wait 30-60 seconds and check your email

The workflow will now run automatically every Monday at 9:00 AM UTC.

#### Step 7: Adjust Schedule (Optional)

To change when emails arrive, edit `.github/workflows/weekly-digest.yml`:

```yaml
schedule:
  - cron: '0 9 * * 1'  # Monday 9 AM UTC
```

Cron format: `minute hour day-of-month month day-of-week`

Examples:
- `'0 14 * * 1'` - Monday 2 PM UTC
- `'0 9 * * 5'` - Friday 9 AM UTC
- `'30 8 * * 1'` - Monday 8:30 AM UTC

Convert UTC to your timezone: https://www.timeanddate.com/worldclock/converter.html

### Option 2: Run Locally (Manual)

#### Setup

1. Install Python 3.12+ from https://python.org
2. Open terminal/command prompt
3. Navigate to the directory with the script
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

#### Set Environment Variables

**Linux/Mac:**
```bash
export RECIPIENT_EMAIL="yourname@gmail.com"
export SENDER_EMAIL="yourname@gmail.com"
export SENDER_PASSWORD="your-app-password"
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
```

**Windows (PowerShell):**
```powershell
$env:RECIPIENT_EMAIL="yourname@gmail.com"
$env:SENDER_EMAIL="yourname@gmail.com"
$env:SENDER_PASSWORD="your-app-password"
$env:SMTP_SERVER="smtp.gmail.com"
$env:SMTP_PORT="587"
```

**Windows (Command Prompt):**
```cmd
set RECIPIENT_EMAIL=yourname@gmail.com
set SENDER_EMAIL=yourname@gmail.com
set SENDER_PASSWORD=your-app-password
set SMTP_SERVER=smtp.gmail.com
set SMTP_PORT=587
```

#### Run Script

```bash
python arxiv_weekly_digest.py
```

#### Schedule Weekly Runs

**Linux/Mac (crontab):**
```bash
crontab -e
```
Add this line to run every Monday at 9 AM:
```
0 9 * * 1 cd /path/to/script && /usr/bin/python3 arxiv_weekly_digest.py
```

**Windows (Task Scheduler):**
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger: Weekly, Monday, 9:00 AM
4. Action: Start a program
5. Program: `python`
6. Arguments: `C:\path\to\arxiv_weekly_digest.py`
7. Set environment variables in task properties

## Customization

### Change RSS Feeds

Edit `arxiv_weekly_digest.py` and modify these lines:

```python
BIO_PHYSICS_FEED = "https://rss.arxiv.org/rss/physics.bio-ph"
QUANT_BIO_FEED = "https://rss.arxiv.org/rss/q-bio"
```

Available arXiv feeds: https://info.arxiv.org/help/rss.html

### Change Time Window

Default is 7 days. To change, edit this line:

```python
cutoff_date = datetime.now() - timedelta(days=7)  # Change 7 to your preference
```

### Email Format

The `format_digest()` function controls email layout. Modify as needed for different formatting.

## Troubleshooting

**"Missing required environment variables"**
- Check that all secrets are set correctly in GitHub
- For local runs, verify environment variables are exported

**"Authentication failed"**
- For Gmail, ensure you're using an App Password, not your regular password
- Verify 2FA is enabled on your Google account
- Check SMTP server and port are correct

**"No papers found"**
- This is normal if no papers were submitted in the last 7 days
- The script will still send an email showing 0 papers

**GitHub Actions not running**
- Check Actions tab is enabled in repository settings
- Verify the workflow file is in `.github/workflows/` directory
- Check workflow runs in Actions tab for error logs

**Wrong timezone for emails**
- GitHub Actions runs in UTC
- Convert your local time to UTC for the cron schedule
- Use: https://www.timeanddate.com/worldclock/converter.html

## Cost

GitHub Actions provides 2,000 free minutes per month. This workflow uses less than 1 minute per week, so it's completely free.

## Security Notes

- Never commit passwords or secrets to the repository
- Always use GitHub Secrets for sensitive data
- Use App Passwords instead of main account passwords
- Consider making repository private

## License

MIT License - Feel free to modify and use as needed.
