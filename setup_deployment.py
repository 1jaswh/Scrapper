#!/usr/bin/env python3
"""
Setup script for automated deployment to PythonAnywhere
Run this script to configure your project for automated deployment
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a shell command and handle errors."""
    print(f"[..] {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"[OK] {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] {description} failed: {e.stderr}")
        return False

def main():
    """Main setup function."""
    print("JFM Scraper - Automated Deployment Setup")
    print("=" * 50)

    # Check if we're in the right directory
    if not Path("football_matches.py").exists():
        print("[ERROR] Please run this script from the JFM Scraper project directory")
        sys.exit(1)

    # Get PythonAnywhere username
    username = input("Enter your PythonAnywhere username: ").strip()
    if not username:
        print("[ERROR] Username is required")
        sys.exit(1)

    print(f"[INFO] Setting up automated deployment for user: {username}")

    # Update deployment files with username
    files_to_update = [
        ("deploy.sh", f"PYTHONANYWHERE_USERNAME=\"{username}\""),
        ("webhook.py", f"/home/{username}/jfm-scraper/webhook.log"),
        ("webhook.py", f"/home/{username}/jfm-scraper"),
        ("webhook.py", f"/var/www/{username}_pythonanywhere_com_wsgi.py"),
        ("webhook.py", f"/var/www/{username}_pythonanywhere_com_wsgi.py")
    ]

    for file_path, replacement in files_to_update:
        if Path(file_path).exists():
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Simple string replacement (you may need to adjust based on exact context)
                content = content.replace("YOUR_USERNAME", username)

                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)

                print(f"[OK] Updated {file_path}")
            except UnicodeDecodeError:
                # Fallback to reading without encoding if UTF-8 fails
                with open(file_path, 'r') as f:
                    content = f.read()

                content = content.replace("YOUR_USERNAME", username)

                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)

                print(f"[OK] Updated {file_path}")

    # Make deploy.sh executable
    if run_command("chmod +x deploy.sh", "Making deploy.sh executable"):
        print("[OK] Deployment script is ready")

    # Initialize git repository
    if not Path(".git").exists():
        if run_command("git init", "Initializing git repository"):
            print("[OK] Git repository initialized")

        # Create initial commit
        run_command("git add .", "Adding files to git")
        run_command('git commit -m "Initial setup for automated deployment"', "Creating initial commit")

    # Create deployment guide
    deployment_guide = f"""# Automated Deployment Guide for JFM Scraper

## Setup Complete! Here's what you need to do:

### 1. PythonAnywhere Setup:
```bash
# SSH into PythonAnywhere and run:
ssh {username}@ssh.pythonanywhere.com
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
- Add URL: https://{username}.pythonanywhere.com/webhook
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
"""

    with open("AUTOMATED_DEPLOYMENT_GUIDE.md", "w", encoding='utf-8') as f:
        f.write(deployment_guide)

    print("[OK] Setup completed successfully!")
    print("[INFO] Check AUTOMATED_DEPLOYMENT_GUIDE.md for next steps")

if __name__ == "__main__":
    main()