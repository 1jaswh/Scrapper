#!/usr/bin/env python3
"""
Deployment script for Football Scraper on PythonAnywhere
Run this script to set up the application on PythonAnywhere
"""

import os
import sys
from pathlib import Path

def check_environment():
    """Check if all required environment variables are set."""
    required_vars = [
        'FOOTBALL_DATA_KEY',
        'SMTP_SERVER',
        'SMTP_PORT',
        'SENDER_EMAIL',
        'SENDER_PASSWORD',
        'RECIPIENT_EMAIL'
    ]

    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set these in your PythonAnywhere environment variables.")
        return False

    print("✅ All required environment variables are set")
    return True

def create_directories():
    """Create necessary directories."""
    dirs = ['logs', 'static', 'templates']
    for dir_name in dirs:
        Path(dir_name).mkdir(exist_ok=True)
        print(f"✅ Created directory: {dir_name}")

def install_dependencies():
    """Install Python dependencies."""
    print("📦 Installing Python dependencies...")
    os.system("pip install -r requirements.txt")
    print("✅ Dependencies installed")

def test_scraper():
    """Test the scraper functionality."""
    print("🧪 Testing scraper functionality...")
    try:
        from football_matches import main
        result = main()
        if result:
            print("✅ Scraper test successful")
        else:
            print("⚠️  Scraper test completed with warnings")
    except Exception as e:
        print(f"❌ Scraper test failed: {e}")
        return False
    return True

def create_wsgi_file():
    """Create WSGI configuration file for web app."""
    wsgi_content = '''import sys
import os

# Add your project directory to the Python path
project_home = '/home/yourusername/your-app-directory'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables
os.environ.setdefault('FLASK_APP', 'app.py')
os.environ.setdefault('FLASK_ENV', 'production')

from app import app as application
'''

    with open('passenger_wsgi.py', 'w') as f:
        f.write(wsgi_content)

    print("✅ Created WSGI configuration file")

def main():
    """Main deployment function."""
    print("🚀 Starting JFM Scraper Deployment")
    print("=" * 50)

    if not check_environment():
        sys.exit(1)

    create_directories()
    install_dependencies()

    if test_scraper():
        create_wsgi_file()
        print("\n" + "=" * 50)
        print("🎉 Deployment preparation completed!")
        print("\nNext steps:")
        print("1. Upload all files to PythonAnywhere")
        print("2. Set up environment variables in PythonAnywhere dashboard")
        print("3. Configure cron job for daily execution")
        print("4. Set up web app with WSGI file")
        print("5. Test the web interface")
    else:
        print("❌ Deployment failed - scraper test unsuccessful")
        sys.exit(1)

if __name__ == "__main__":
    main()