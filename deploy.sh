#!/bin/bash
# Automated deployment script for JFM Scraper to PythonAnywhere
# Replace jorusysadmin with your actual PythonAnywhere username

set -e  # Exit on any error

# Configuration - UPDATE THESE VALUES
PYTHONANYWHERE_USERNAME="jorusysadmin"  # Replace with your PythonAnywhere username
REMOTE_REPO="ssh://git@ssh.pythonanywhere.com/home/${PYTHONANYWHERE_USERNAME}/jfm-scraper.git"
LOCAL_BRANCH="main"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 JFM Scraper - Automated Deployment to PythonAnywhere${NC}"
echo "=" * 60

# Check if git repository exists
if [ ! -d ".git" ]; then
    echo -e "${RED}❌ Not a git repository. Please run: git init${NC}"
    exit 1
fi

# Check if there are uncommitted changes
if [ -n "$(git status --porcelain)" ]; then
    echo -e "${YELLOW}⚠️  You have uncommitted changes. Please commit them first.${NC}"
    echo "Uncommitted files:"
    git status --porcelain
    read -p "Do you want to commit all changes now? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git add .
        git commit -m "Auto-commit before deployment: $(date)"
        echo -e "${GREEN}✅ Changes committed${NC}"
    else
        echo -e "${RED}❌ Please commit your changes first${NC}"
        exit 1
    fi
fi

echo -e "${YELLOW}📤 Pushing to PythonAnywhere...${NC}"

# Push to PythonAnywhere
if git push $REMOTE_REPO $LOCAL_BRANCH; then
    echo -e "${GREEN}✅ Code pushed successfully to PythonAnywhere${NC}"

    # Trigger deployment on PythonAnywhere via SSH
    echo -e "${YELLOW}🔄 Triggering deployment on PythonAnywhere...${NC}"

    ssh -o StrictHostKeyChecking=no -o ConnectTimeout=10 ${PYTHONANYWHERE_USERNAME}@ssh.pythonanywhere.com << EOF
        echo "🔄 Pulling latest changes..."
        cd /home/${PYTHONANYWHERE_USERNAME}/jfm-scraper
        git pull origin main

        echo "🔄 Installing dependencies..."
        pip install -r requirements.txt

        echo "🧪 Testing scraper..."
        python -c "from football_matches import main; print('✅ Scraper import successful')"

        echo "🔄 Restarting web app..."
        touch /var/www/${PYTHONANYWHERE_USERNAME}_pythonanywhere_com_wsgi.py

        echo "✅ Deployment completed successfully on PythonAnywhere"
EOF

    echo -e "${GREEN}🎉 Deployment completed successfully!${NC}"
    echo -e "${BLUE}📧 Your JFM Scraper is now updated on PythonAnywhere${NC}"
    echo -e "${BLUE}🌐 Web interface: https://${PYTHONANYWHERE_USERNAME}.pythonanywhere.com/${NC}"

else
    echo -e "${RED}❌ Git push failed${NC}"
    echo -e "${YELLOW}💡 Troubleshooting tips:${NC}"
    echo "   1. Check your SSH key is set up on PythonAnywhere"
    echo "   2. Verify your PythonAnywhere username is correct"
    echo "   3. Check if the remote repository exists on PythonAnywhere"
    exit 1
fi