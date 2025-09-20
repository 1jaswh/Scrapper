# JFM Scraper

This tool fetches today's football matches worldwide, categorizes them by league and importance, filters for matches likely to have at least one goal in halftime, and sends the results via email.

## 🚀 Deployment Ready

This project is fully configured for deployment on **PythonAnywhere** with automated daily execution at **midday EAT (12:00 PM)**.

### Quick Deploy (PythonAnywhere)

1. **Sign up** at [pythonanywhere.com](https://pythonanywhere.com)
2. **Upload files** to your PythonAnywhere directory
3. **Install dependencies**: `pip install -r requirements.txt`
4. **Set environment variables** (see DEPLOYMENT_GUIDE.md)
5. **Configure cron job**: `0 9 * * *` (9 AM UTC = 12 PM EAT)
6. **Test**: Run manually and check email

**Note**: The scraper will run automatically every day at 12:00 PM EAT and send you email alerts with the best football matches to watch!

## 📁 Project Structure

```
VS Projects/Python/Scapper/
├── football_matches.py    # Main scraper script (improved for production)
├── app.py                 # Web monitoring interface
├── deploy.py              # Deployment helper script
├── requirements.txt       # Python dependencies
├── DEPLOYMENT_GUIDE.md    # Complete deployment instructions
├── cron_config.txt        # Cron job configuration
├── .env                   # Environment variables (local development)
└── README.md              # This file
```

## 🛠️ Local Development Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Get API key** from [Football-Data.org](https://www.football-data.org/client/register) (free tier available).

3. **Configure environment**:
   - Copy `.env.example` to `.env`
   - Add your API key and email settings

4. **Run locally**:
   ```bash
   python football_matches.py
   ```

5. **Start web interface** (optional):
   ```bash
   python app.py
   ```

## ✨ Features

- **Smart Filtering**: Categorizes matches by importance and predicts halftime goals
- **Priority System**: Prioritizes high importance matches and limits to top 5 matches
- **Email Alerts**: Automated daily email with prioritized matches
- **Production Ready**: Enhanced error handling, retry logic, and logging
- **Web Monitoring**: Optional web interface for status monitoring
- **Automated Scheduling**: Runs daily at 12:00 PM EAT on PythonAnywhere
- **Robust Error Handling**: Handles API limits, network issues, and email failures

## 📧 Email Configuration

Supports Gmail and other SMTP providers:
- **Gmail**: Use app password (not regular password)
- **Other providers**: Check their SMTP documentation

## 📊 Monitoring

- **Logs**: Check `jfm_scraper.log` for execution details
- **Web Dashboard**: Access via PythonAnywhere web app
- **Email Delivery**: Monitor for successful email sending
- **Cron Status**: Check PythonAnywhere scheduled tasks

## 🔧 Production Features

- **Retry Logic**: Handles API rate limits and temporary failures
- **Comprehensive Logging**: Detailed execution logs with timestamps
- **Error Recovery**: Graceful handling of network and API issues
- **Environment Validation**: Checks for required configuration
- **Performance Monitoring**: Tracks execution time and success rates
- **Smart Prioritization**: Limits to 5 matches with high importance priority

## 📊 Match Prioritization System

The scraper now intelligently prioritizes matches:

1. **High Priority First**: Major league matches (England, Spain, Italy, Germany, France, etc.) are prioritized
2. **Limited Selection**: Only the top 5 matches are included in emails to reduce clutter
3. **Clear Indicators**: Email clearly shows [HIGH] and [LOW] priority matches
4. **Quality Focus**: Maintains prediction accuracy while improving readability

**Email Format:**
```
🏆 HIGH PRIORITY MATCHES:
• [HIGH] Arsenal vs Chelsea (Premier League) at 15:00 UTC

📋 ADDITIONAL MATCHES:
• [LOW] Team A vs Team B (La Liga) at 14:00 UTC
```

## 📖 Documentation

- **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)**: Complete PythonAnywhere deployment guide
- **[cron_config.txt](cron_config.txt)**: Cron job configuration reference
- **Logs**: Check `jfm_scraper.log` for detailed execution information

## 🏈 Major Leagues Supported

High Importance: England, Spain, Italy, Germany, France, Netherlands, Portugal, Brazil, Argentina

## ⚠️ Notes

- **API Limits**: Free tier has rate limits - included retry logic handles this
- **Email Authentication**: Use app passwords for Gmail, not regular passwords
- **Timezone**: Automated execution at 9 AM UTC (12 PM EAT)
- **Dependencies**: All requirements included in `requirements.txt`

## 🎯 Perfect For

- Football enthusiasts who want daily match alerts
- Sports bettors looking for halftime goal opportunities
- Anyone wanting automated sports data processing
- Learning Python deployment and automation

---

**Ready to deploy!** Follow the [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for step-by-step instructions.