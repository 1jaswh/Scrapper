# Automated Deployment Guide for JFM Scraper

## Setup Complete! Here's what you need to do:

### 1. PythonAnywhere Setup:
```bash
# SSH into PythonAnywhere and run:
ssh jorusysadmin@ssh.pythonanywhere.com
mkdir -p jfm-scraper
cd jfm-scraper
git init --bare
```

### 2. Set up SSH Key (if not already done):
- Generate SSH key: `ssh-keygen -t rsa -b 4096`
- Add to PythonAnywhere: Go to Account -> SSH Keys -> Add

### 3. Test Deployment:
```bash
# From your local project directory:
./deploy.sh
```

### 4. Optional - Set up GitHub Webhooks:
- Go to your GitHub repository Settings -> Webhooks
- Add URL: https://jorusysadmin.pythonanywhere.com/webhook
- Content type: application/json
- Events: Just the push event

### 5. Manual Deployment Commands:
```bash
# Quick deployment:
./deploy.sh

# Check git status:
git status

# Add and commit changes:
git add .
git commit -m "Your commit message"
git push
```

## How It Works:

1. **Local Development**: Make changes on your PC
2. **Git Commit**: Commit your changes locally
3. **Auto Deploy**: Run `./deploy.sh` or push to trigger deployment
4. **PythonAnywhere**: Code is automatically updated
5. **Web App Restart**: Your web application is restarted automatically

## Your scraper will continue to run daily at 12:00 PM EAT as scheduled!

## Troubleshooting:

- Check logs: `tail -f jfm_scraper.log`
- Test manually: `python football_matches.py`
- Check webhook logs: `tail -f webhook.log`

Happy coding!
