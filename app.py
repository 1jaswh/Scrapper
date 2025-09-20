from flask import Flask, render_template_string, request, redirect, url_for
import os
import subprocess
import logging
from datetime import datetime
from football_matches import main as run_scraper

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>JFM Scraper Monitor</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; }
        .status { padding: 15px; margin: 20px 0; border-radius: 5px; }
        .success { background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .error { background-color: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .info { background-color: #d1ecf1; color: #0c5460; border: 1px solid #bee5eb; }
        .button { background-color: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 10px; }
        .button:hover { background-color: #0056b3; }
        .logs { background-color: #f8f9fa; padding: 15px; border-radius: 5px; font-family: monospace; white-space: pre-wrap; max-height: 400px; overflow-y: auto; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏈 JFM Scraper</h1>

        <div class="status info">
            <strong>Status:</strong> {{ status }}
            <br><strong>Last Run:</strong> {{ last_run }}
        </div>

        <button class="button" onclick="runScraper()">Run Scraper Now</button>
        <button class="button" onclick="refreshLogs()">Refresh Logs</button>

        <h3>Recent Logs:</h3>
        <div class="logs" id="logs">{{ logs }}</div>
    </div>

    <script>
        function runScraper() {
            fetch('/run-scraper', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert(data.message);
                    refreshLogs();
                });
        }

        function refreshLogs() {
            fetch('/logs')
                .then(response => response.text())
                .then(data => {
                    document.getElementById('logs').textContent = data;
                });
        }

        // Auto-refresh logs every 30 seconds
        setInterval(refreshLogs, 30000);
    </script>
</body>
</html>
"""

def get_last_run_time():
    """Get the last time the scraper was run from logs."""
    try:
        log_file = os.path.join(os.path.dirname(__file__), 'football_scraper.log')
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                lines = f.readlines()
                for line in reversed(lines):
                    if 'Starting Football Matches Scraper' in line:
                        return line.split(' - ')[0]
        return 'Never'
    except Exception as e:
        logger.error(f"Error reading log file: {e}")
        return 'Unknown'

def get_recent_logs():
    """Get recent logs from the log file."""
    try:
        log_file = os.path.join(os.path.dirname(__file__), 'football_scraper.log')
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                lines = f.readlines()
                return ''.join(lines[-50:])  # Last 50 lines
        return 'No logs available'
    except Exception as e:
        logger.error(f"Error reading log file: {e}")
        return f'Error reading logs: {e}'

@app.route('/')
def index():
    """Main dashboard page."""
    last_run = get_last_run_time()
    logs = get_recent_logs()

    # Determine status based on recent logs
    if '✅ Script completed successfully' in logs:
        status = '✅ Running Successfully'
    elif '❌' in logs:
        status = '❌ Error Detected'
    else:
        status = '⏳ Unknown Status'

    return render_template_string(HTML_TEMPLATE,
                                status=status,
                                last_run=last_run,
                                logs=logs)

@app.route('/logs')
def get_logs():
    """API endpoint to get recent logs."""
    return get_recent_logs()

@app.route('/run-scraper', methods=['POST'])
def run_scraper_endpoint():
    """API endpoint to manually run the scraper."""
    try:
        logger.info("Manual scraper execution requested")
        result = run_scraper()

        if result:
            return {'message': '✅ Scraper executed successfully! Check logs for details.'}
        else:
            return {'message': '❌ Scraper execution failed. Check logs for details.'}

    except Exception as e:
        logger.error(f"Error running scraper: {e}")
        return {'message': f'❌ Error running scraper: {str(e)}'}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))