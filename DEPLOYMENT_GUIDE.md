# JFM Scraper - PythonAnywhere Deployment Guide

This guide will help you deploy your JFM Scraper to PythonAnywhere and set up automated daily execution at midday (EAT timezone).

## 📋 Prerequisites

1. **PythonAnywhere Account**: Sign up at [pythonanywhere.com](https://pythonanywhere.com)
2. **Football-Data.org API Key**: Get your free API key from [football-data.org](https://www.football-data.org/client/register)
3. **Email Account**: Gmail or other SMTP-enabled email account

## 🚀 Step 1: Upload Files to PythonAnywhere

1. **Create a new web app**:
   - Go to PythonAnywhere Dashboard
   - Click "Web" → "Add a new web app"
   - Choose "Manual configuration"
   - Select Python version (3.8+ recommended)

2. **Upload your files**:
   - Go to "Files" tab
   - Navigate to your app directory (e.g., `/home/yourusername/mysite/`)
   - Upload all files from your local project:
     - `football_matches.py`
     - `app.py`
     - `requirements.txt`
     - `deploy.py`
     - `.env` (if using)

## ⚙️ Step 2: Install Dependencies

1. Open a Bash console in PythonAnywhere
2. Navigate to your project directory:
   ```bash
   cd /home/yourusername/your-app-directory
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🔧 Step 3: Configure Environment Variables

1. Go to PythonAnywhere Dashboard
2. Click "Web" → Click on your web app
3. Go to "Environment variables" section
4. Add the following variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `FOOTBALL_DATA_KEY` | Your API key from football-data.org | `1234567890abcdef` |
| `SMTP_SERVER` | SMTP server address | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP port | `587` |
| `SENDER_EMAIL` | Your email address | `your-email@gmail.com` |
| `SENDER_PASSWORD` | App password (not regular password) | `your-app-password` |
| `RECIPIENT_EMAIL` | Email to receive alerts | `recipient@example.com` |

### Gmail Setup Notes:
- Use Gmail app password, not your regular password
- Enable 2-factor authentication on your Gmail account
- Generate app password: Google Account → Security → App passwords

## 📧 Step 4: Set Up Email Configuration

For Gmail SMTP:
- **Server**: `smtp.gmail.com`
- **Port**: `587`
- **Security**: TLS (STARTTLS)

For other email providers, check their SMTP documentation.

## ⏰ Step 5: Configure Automated Scheduling

1. **Set up cron job for midday execution**:
   - Go to PythonAnywhere Dashboard
   - Click "Tasks" → "Add a new scheduled task"
   - Configure as follows:

   **Command:**
   ```bash
   cd /home/yourusername/your-app-directory && python football_matches.py
   ```

   **Time:**
   - **Minute**: `0` (at the start of the hour)
   - **Hour**: `9` (9 AM UTC = 12 PM EAT)
   - **Day**: `*` (every day)
   - **Month**: `*` (every month)
   - **Day of week**: `*` (every day of week)

2. **Why 9 AM UTC?**
   - East Africa Time (EAT) = UTC + 3 hours
   - 12:00 PM EAT = 9:00 AM UTC
   - This ensures your scraper runs at exactly midday in your timezone

## 🌐 Step 6: Set Up Web Interface (Optional)

1. **Configure WSGI file**:
   - In your web app configuration, set:
   - **Source code**: `/home/yourusername/your-app-directory`
   - **WSGI configuration file**: `/home/yourusername/your-app-directory/app.py`

2. **Access your web interface**:
   - Your web app URL will be: `https://yourusername.pythonanywhere.com/`
   - This provides a monitoring dashboard for your scraper

## 🧪 Step 7: Testing

1. **Test the scraper manually**:
   ```bash
   cd /home/yourusername/your-app-directory
   python football_matches.py
   ```

2. **Check logs**:
   - Go to "Files" → Navigate to your project directory
   - Open `football_scraper.log` to see execution logs

3. **Test email**:
   - Check if you receive the email with today's matches
   - Verify the email content and formatting

## 📊 Step 8: Monitoring

1. **Log Monitoring**:
   - Check `football_scraper.log` regularly
   - Look for error messages or warnings

2. **Web Dashboard** (if configured):
   - Visit your web app URL
   - Use the "Run Scraper Now" button for manual testing
   - View recent logs and status

3. **Cron Job Monitoring**:
   - Check "Tasks" section to see if scheduled tasks are running
   - Monitor execution times and success/failure

## 🔧 Troubleshooting

### Common Issues:

1. **API Rate Limits**:
   - The scraper includes retry logic for rate limiting
   - Check logs for "Rate limit exceeded" messages
   - Consider upgrading to paid API plan if needed

2. **Email Authentication**:
   - Verify app password is correct
   - Check SMTP server settings
   - Ensure less secure app access is enabled (if required)

3. **Cron Job Not Running**:
   - Check if the command path is correct
   - Verify Python path and virtual environment
   - Check system logs for errors

4. **No Matches Found**:
   - Verify API key is working
   - Check if there are actually matches scheduled for today
   - Review timezone handling

### Getting Help:

1. **Check Logs**: Always start with the log files
2. **PythonAnywhere Support**: Use their help system
3. **API Documentation**: Check football-data.org documentation
4. **Email Provider**: Verify SMTP settings with your email provider

## 📈 Maintenance

1. **Regular Updates**:
   - Keep dependencies updated: `pip install -r requirements.txt --upgrade`
   - Monitor API usage and costs
   - Review and rotate API keys periodically

2. **Performance Monitoring**:
   - Track execution time in logs
   - Monitor email delivery success
   - Check for API response times

3. **Backup**:
   - Regularly backup your code and configuration
   - Keep copies of environment variables
   - Archive old log files

## 🎯 Success Checklist

- [ ] Files uploaded to PythonAnywhere
- [ ] Dependencies installed
- [ ] Environment variables configured
- [ ] Email settings tested
- [ ] Cron job scheduled for 9 AM UTC
- [ ] Manual test successful
- [ ] Email received with match data
- [ ] Logs show successful execution
- [ ] Web interface working (optional)

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review the logs in `football_scraper.log`
3. Test individual components (API, email, scheduling)
4. Contact PythonAnywhere support if needed

---

**Happy scraping! 🏈** Your football matches scraper will now run automatically every day at midday EAT and send you email alerts with the best matches to watch!