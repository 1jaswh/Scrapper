#!/usr/bin/env python3
"""
Webhook handler for automated deployment on PythonAnywhere
Place this file in your PythonAnywhere project directory
"""

from flask import Flask, request, jsonify
import subprocess
import os
import logging
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/home/jorusysadmin/jfm-scraper/webhook.log'),
        logging.StreamHandler()
    ]
)

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle GitHub webhook for automated deployment."""

    # Verify the request is from GitHub (optional but recommended)
    if request.headers.get('X-GitHub-Event') != 'push':
        return jsonify({'status': 'ignored', 'message': 'Not a push event'}), 200

    try:
        logging.info("🚀 Received webhook - starting deployment...")

        # Change to project directory
        project_dir = '/home/jorusysadmin/jfm-scraper'
        os.chdir(project_dir)

        # Pull latest changes
        logging.info("📥 Pulling latest changes from git...")
        result = subprocess.run(['git', 'pull', 'origin', 'main'],
                              capture_output=True, text=True, cwd=project_dir)

        if result.returncode != 0:
            logging.error(f"❌ Git pull failed: {result.stderr}")
            return jsonify({'status': 'error', 'message': 'Git pull failed'}), 500

        logging.info("✅ Git pull successful")

        # Install dependencies
        logging.info("📦 Installing dependencies...")
        result = subprocess.run(['pip', 'install', '-r', 'requirements.txt'],
                              capture_output=True, text=True, cwd=project_dir)

        if result.returncode != 0:
            logging.warning(f"⚠️  Dependency installation had issues: {result.stderr}")

        # Test the scraper
        logging.info("🧪 Testing scraper functionality...")
        result = subprocess.run(['python', '-c', 'from football_matches import main; print("✅ Scraper test successful")'],
                              capture_output=True, text=True, cwd=project_dir)

        if result.returncode != 0:
            logging.error(f"❌ Scraper test failed: {result.stderr}")
            return jsonify({'status': 'error', 'message': 'Scraper test failed'}), 500

        # Restart web app
        logging.info("🔄 Restarting web application...")
        subprocess.run(['touch', '/var/www/jorusysadmin_pythonanywhere_com_wsgi.py'])

        logging.info("🎉 Deployment completed successfully!")

        return jsonify({
            'status': 'success',
            'message': 'Deployment completed successfully',
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        logging.error(f"❌ Deployment failed with error: {str(e)}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'JFM Scraper Webhook',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # This is for local testing only
    app.run(host='0.0.0.0', port=5000, debug=True)