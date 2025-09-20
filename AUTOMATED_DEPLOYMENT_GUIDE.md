# 🚀 Automated Deployment Guide for JFM Scraper

This guide will help you set up automated deployment so that every change you make locally is automatically deployed to PythonAnywhere.

## 📋 What You'll Get

- ✅ **Zero Manual Work**: Push to git = automatic deployment
- ✅ **Version Control**: Full history of all changes
- ✅ **Instant Updates**: Changes deploy immediately
- ✅ **Backup**: Git serves as backup of your code
- ✅ **Easy Rollback**: Revert changes if needed

## 🛠️ Files Created

1. **`.gitignore`** - Excludes sensitive files from version control
2. **`deploy.sh`** - Automated deployment script
3. **`webhook.py`** - Webhook handler for GitHub integration
4. **`setup_deployment.py`** - One-click setup script
5. **`AUTOMATED_DEPLOYMENT_GUIDE.md`** - This guide

## 🚀 Quick Start (3 Steps)

### Step 1: Run Setup Script
```bash
cd "VS Projects/Python/Scapper"
python setup_deployment.py
```
Enter your PythonAnywhere username when prompted.

### Step 2: Set Up PythonAnywhere
```bash
# SSH into PythonAnywhere:
ssh YOUR_USERNAME@ssh.pythonanywhere.com

# Create git repository:
mkdir -p jfm-scraper
cd jfm-scraper
git init --bare
exit
```

### Step 3: Test Deployment
```bash
# From your local project directory:
./deploy.sh
```

## 📖 Detailed Setup Instructions

### Phase 1: Local Setup

#### 1. Initialize Git Repository
```bash
cd "VS Projects/Python/Scapper"
git init
git add .
git commit -m "Initial setup for automated deployment"
```

#### 2. Set Up SSH Key (if not already done)
```bash
# Generate SSH key
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"

# Add to PythonAnywhere
# Go to: PythonAnywhere Dashboard → Account → SSH Keys → Add
# Paste the contents of ~/.ssh/id_rsa.pub
```

#### 3. Configure Deployment Script
Edit `deploy.sh` and replace `YOUR_USERNAME` with your actual PythonAnywhere username.

### Phase 2: PythonAnywhere Setup

#### 4. Create Remote Repository
```bash
ssh YOUR_USERNAME@ssh.pythonanywhere.com
mkdir -p jfm-scraper
cd jfm-scraper
git init --bare
exit
```

#### 5. Add Remote Origin
```bash
cd "VS Projects/Python/Scapper"
git remote add origin ssh://git@ssh.pythonanywhere.com/home/YOUR_USERNAME/jfm-scraper.git
git push -u origin main
```

#### 6. Set Up Webhook (Optional - For GitHub Integration)
If you want to deploy automatically when you push to GitHub:

1. Upload `webhook.py` to your PythonAnywhere project
2. Go to your GitHub repository → Settings → Webhooks
3. Add webhook URL: `https://YOUR_USERNAME.pythonanywhere.com/webhook`
4. Content type: `application/json`
5. Events: Select `Just the push event`

### Phase 3: Testing

#### 7. Test Manual Deployment
```bash
./deploy.sh
```

#### 8. Verify Deployment
- Check your PythonAnywhere web app is updated
- Visit `https://YOUR_USERNAME.pythonanywhere.com/`
- Check logs: `tail -f jfm_scraper.log`

## 🎯 Usage

### Making Changes

1. **Make your changes** to the code locally
2. **Test locally** (optional):
   ```bash
   python football_matches.py
   ```
3. **Commit and deploy**:
   ```bash
   git add .
   git commit -m "Your descriptive commit message"
   ./deploy.sh
   ```

### Quick Commands

```bash
# Quick deployment
./deploy.sh

# Check git status
git status

# View recent commits
git log --oneline -5

# Rollback to previous commit
git reset --hard HEAD~1
./deploy.sh
```

## 🔧 Troubleshooting

### Common Issues

#### "Permission denied (publickey)"
- Set up SSH key properly
- Check PythonAnywhere SSH keys section
- Verify you're using the correct username

#### "Could not resolve hostname"
- Check your PythonAnywhere username is correct
- Verify SSH access works: `ssh YOUR_USERNAME@ssh.pythonanywhere.com`

#### "Git push failed"
- Check if remote repository exists on PythonAnywhere
- Verify SSH key is working
- Try: `ssh -T git@ssh.pythonanywhere.com`

#### Scraper not working after deployment
- Check logs: `tail -f jfm_scraper.log`
- Test manually: `python football_matches.py`
- Verify environment variables are set in PythonAnywhere

### Getting Help

1. **Check logs**: Always check `jfm_scraper.log` first
2. **Test locally**: Run `python football_matches.py` on PythonAnywhere
3. **Verify environment**: Check your `.env` file settings
4. **Contact support**: PythonAnywhere has excellent support

## 📊 Monitoring

### Check Deployment Status
```bash
# View recent logs
tail -f jfm_scraper.log

# Check webhook logs (if using webhooks)
tail -f webhook.log

# Check git log
git log --oneline -5
```

### Health Checks
- Web interface: `https://YOUR_USERNAME.pythonanywhere.com/`
- Manual test: `python football_matches.py`
- Email test: Check your email after scheduled run (12:00 PM EAT)

## 🎉 Success Indicators

- ✅ `./deploy.sh` runs without errors
- ✅ Web interface shows updated content
- ✅ Logs show successful deployment
- ✅ Email notifications continue working
- ✅ No manual intervention needed for deployments

## 🚨 Security Notes

- Never commit `.env` files (already in `.gitignore`)
- Use strong SSH keys
- Keep your PythonAnywhere credentials secure
- Regularly update your deployment scripts

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review the logs
3. Test manually on PythonAnywhere
4. Contact PythonAnywhere support if needed

---

**🎯 You're all set!** Your JFM Scraper now has automated deployment. Every time you make changes and run `./deploy.sh`, your code will be automatically updated on PythonAnywhere.

Happy coding! 🚀