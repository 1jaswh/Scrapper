import os
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timezone
from dotenv import load_dotenv
import logging
import time
import sys

# Load environment variables
load_dotenv()

# Constants
API_KEY = os.getenv('FOOTBALL_DATA_KEY')
SMTP_SERVER = os.getenv('SMTP_SERVER')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_PASSWORD = os.getenv('SENDER_PASSWORD')
RECIPIENT_EMAIL = os.getenv('RECIPIENT_EMAIL')

# Major football countries for high importance
MAJOR_COUNTRIES = {'England', 'Spain', 'Italy', 'Germany', 'France', 'Netherlands', 'Portugal', 'Brazil', 'Argentina'}

# Set up logging for production
log_file = os.path.join(os.path.dirname(__file__), 'jfm_scraper.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(sys.stdout)
    ]
)

def get_todays_fixtures():
    """Fetch today's football fixtures from Football-Data.org."""
    max_retries = 3
    retry_delay = 2

    for attempt in range(max_retries):
        try:
            today = datetime.now(timezone.utc).strftime('%Y-%m-%d')
            url = f'https://api.football-data.org/v4/matches'
            headers = {'X-Auth-Token': API_KEY}
            params = {"date": today}

            logging.info(f"Fetching fixtures for {today} (attempt {attempt + 1}/{max_retries})")
            response = requests.get(url, headers=headers, params=params, timeout=30)

            if response.status_code == 200:
                matches = response.json()['matches']
                logging.info(f"Successfully fetched {len(matches)} fixtures")
                return matches
            elif response.status_code == 429:
                # Rate limit exceeded
                if attempt < max_retries - 1:
                    wait_time = retry_delay * (2 ** attempt)  # Exponential backoff
                    logging.warning(f"Rate limit exceeded. Waiting {wait_time} seconds before retry...")
                    time.sleep(wait_time)
                    continue
                else:
                    logging.error("Rate limit exceeded. Max retries reached.")
                    return []
            else:
                logging.error(f"Failed to fetch fixtures: {response.status_code} - {response.text}")
                return []

        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                logging.warning(f"Request failed (attempt {attempt + 1}/{max_retries}): {e}")
                time.sleep(retry_delay)
                continue
            else:
                logging.error(f"Request failed after {max_retries} attempts: {e}")
                return []
        except Exception as e:
            logging.error(f"Unexpected error fetching fixtures: {e}")
            return []

    return []

def categorize_matches(fixtures):
    """Categorize matches by league and importance."""
    categorized = {'high': {}, 'low': {}}
    for fixture in fixtures:
        league = fixture['competition']['name']
        country = fixture['area']['name']
        importance = 'high' if country in MAJOR_COUNTRIES else 'low'
        if league not in categorized[importance]:
            categorized[importance][league] = []
        categorized[importance][league].append(fixture)
    return categorized

def get_league_stats(league_code, season='2023'):
    """Fetch league average halftime goals per match."""
    url = f'https://api.football-data.org/v4/competitions/{league_code}/matches'
    headers = {'X-Auth-Token': API_KEY}
    params = {"limit": 20, "season": season}
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        matches = response.json()['matches']
        total_ht_goals = 0
        count = 0
        for m in matches:
            ht = m['score']['halfTime']
            if ht['home'] is not None and ht['away'] is not None:
                total_ht_goals += ht['home'] + ht['away']
                count += 1
        return total_ht_goals / count if count else 0
    return 0

def get_team_stats(team_id, league_code, season='2023'):
    """Fetch team goals for/against."""
    url = f'https://api.football-data.org/v4/teams/{team_id}/matches'
    headers = {'X-Auth-Token': API_KEY}
    params = {"competitions": league_code, "limit": 20, "season": season}
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        matches = response.json()['matches']
        goals_for = 0
        goals_against = 0
        count = 0
        for m in matches:
            ft = m['score']['fullTime']
            if ft['home'] is not None and ft['away'] is not None:
                if m['homeTeam']['id'] == team_id:
                    goals_for += ft['home']
                    goals_against += ft['away']
                else:
                    goals_for += ft['away']
                    goals_against += ft['home']
                count += 1
        return {'for': goals_for / count if count else 0, 'against': goals_against / count if count else 0}
    return {'for': 0, 'against': 0}

def predict_halftime_goals(home_team, away_team, league_code):
    """Predict if match likely to have at least one halftime goal."""
    league_avg_ht_goals = get_league_stats(league_code)
    home_stats = get_team_stats(home_team, league_code)
    away_stats = get_team_stats(away_team, league_code)
    # Simple model: if league avg HT goals > 0.5 and combined attack > defense
    combined_attack = (home_stats['for'] + away_stats['for']) / 2
    combined_defense = (home_stats['against'] + away_stats['against']) / 2
    return league_avg_ht_goals > 0.5 and combined_attack > combined_defense

def filter_matches(categorized):
    """Filter matches that possibly have at least one halftime goal."""
    filtered = {'high': {}, 'low': {}}
    for importance in categorized:
        for league in categorized[importance]:
            for match in categorized[importance][league]:
                league_code = match['competition']['code']
                if predict_halftime_goals(match['homeTeam']['id'], match['awayTeam']['id'], league_code):
                    if league not in filtered[importance]:
                        filtered[importance][league] = []
                    filtered[importance][league].append(match)
    return filtered

def prioritize_and_limit_matches(filtered_matches, max_matches=5):
    """Prioritize high importance matches and limit total to max_matches."""
    prioritized_matches = []
    high_count = 0
    low_count = 0

    # First pass: collect all high importance matches
    high_matches = []
    for league in filtered_matches['high']:
        for match in filtered_matches['high'][league]:
            high_matches.append((match, 'high'))

    # Second pass: collect low importance matches
    low_matches = []
    for league in filtered_matches['low']:
        for match in filtered_matches['low'][league]:
            low_matches.append((match, 'low'))

    # Prioritize: high importance first, then low importance
    all_matches = high_matches + low_matches

    # Limit to max_matches
    limited_matches = all_matches[:max_matches]

    # Count for logging
    for match, priority in limited_matches:
        if priority == 'high':
            high_count += 1
        else:
            low_count += 1

    logging.info(f"Prioritized matches - High: {high_count}, Low: {low_count}, Total: {len(limited_matches)}")

    return limited_matches

def send_email(subject, body):
    """Send email with the results."""
    max_retries = 3
    retry_delay = 5

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECIPIENT_EMAIL
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    for attempt in range(max_retries):
        try:
            logging.info(f"Sending email (attempt {attempt + 1}/{max_retries})")
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=30)
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            text = msg.as_string()
            server.sendmail(SENDER_EMAIL, RECIPIENT_EMAIL, text)
            server.quit()
            logging.info("Email sent successfully")
            return True

        except smtplib.SMTPAuthenticationError as e:
            logging.error(f"SMTP authentication failed: {e}")
            return False  # Don't retry authentication errors
        except smtplib.SMTPException as e:
            if attempt < max_retries - 1:
                logging.warning(f"SMTP error (attempt {attempt + 1}/{max_retries}): {e}")
                time.sleep(retry_delay)
                continue
            else:
                logging.error(f"Failed to send email after {max_retries} attempts: {e}")
                return False
        except Exception as e:
            if attempt < max_retries - 1:
                logging.warning(f"Unexpected error (attempt {attempt + 1}/{max_retries}): {e}")
                time.sleep(retry_delay)
                continue
            else:
                logging.error(f"Failed to send email after {max_retries} attempts: {e}")
                return False

    return False

def format_email_body(prioritized_matches):
    """Format the prioritized matches into email body with priority indicators."""
    body = "Today's Football Matches with Possible Halftime Goals (Top 5)\n\n"

    if not prioritized_matches:
        body += "No matches found that meet the halftime goal criteria.\n"
        return body

    # Separate high and low priority matches for clear display
    high_priority = [(match, priority) for match, priority in prioritized_matches if priority == 'high']
    low_priority = [(match, priority) for match, priority in prioritized_matches if priority == 'low']

    # High priority section
    if high_priority:
        body += "🏆 HIGH PRIORITY MATCHES:\n"
        for match, priority in high_priority:
            home = match['homeTeam']['name']
            away = match['awayTeam']['name']
            time = match['utcDate']
            league = match['competition']['name']
            body += f"• [HIGH] {home} vs {away} ({league}) at {time}\n"
        body += "\n"

    # Low priority section
    if low_priority:
        body += "📋 ADDITIONAL MATCHES:\n"
        for match, priority in low_priority:
            home = match['homeTeam']['name']
            away = match['awayTeam']['name']
            time = match['utcDate']
            league = match['competition']['name']
            body += f"• [LOW] {home} vs {away} ({league}) at {time}\n"
        body += "\n"

    body += f"Total matches selected: {len(prioritized_matches)}/5\n"
    body += "\n📧 This email contains the top 5 matches prioritized by importance and prediction confidence."

    return body

def main():
    """Main execution function with comprehensive error handling."""
    start_time = datetime.now()
    logging.info("=" * 50)
    logging.info("Starting JFM Scraper")
    logging.info(f"Execution started at: {start_time}")

    # Validate environment variables
    if not API_KEY:
        logging.error("API key not found. Please set FOOTBALL_DATA_KEY in environment variables")
        return False

    if not all([SMTP_SERVER, SENDER_EMAIL, SENDER_PASSWORD, RECIPIENT_EMAIL]):
        logging.error("Missing email configuration. Please check SMTP settings in environment variables")
        return False

    try:
        # Fetch fixtures
        logging.info("Fetching today's fixtures...")
        fixtures = get_todays_fixtures()

        if not fixtures:
            logging.info("No fixtures found for today.")
            return True  # Not an error, just no matches

        logging.info(f"Found {len(fixtures)} total fixtures")

        # Categorize matches
        logging.info("Categorizing matches...")
        categorized = categorize_matches(fixtures)

        # Filter matches
        logging.info("Filtering matches based on criteria...")
        filtered = filter_matches(categorized)

        high_count = sum(len(matches) for matches in filtered['high'].values())
        low_count = sum(len(matches) for matches in filtered['low'].values())

        logging.info(f"Filtered matches - High importance: {high_count}, Low importance: {low_count}")

        if not any(filtered.values()):
            logging.info("No matches meet the halftime goal criteria.")
            return True

        # Prioritize and limit matches
        logging.info("Prioritizing and limiting matches to top 5...")
        prioritized_matches = prioritize_and_limit_matches(filtered)

        if not prioritized_matches:
            logging.info("No matches after prioritization.")
            return True

        # Format and send email
        logging.info("Formatting email...")
        body = format_email_body(prioritized_matches)

        logging.info("Sending email notification...")
        email_sent = send_email("Today's Football Matches Alert", body)

        if email_sent:
            logging.info("✅ Script completed successfully - Email sent")
        else:
            logging.error("❌ Script completed with errors - Email failed to send")

        return email_sent

    except Exception as e:
        logging.error(f"❌ Unexpected error in main execution: {e}")
        return False
    finally:
        end_time = datetime.now()
        duration = end_time - start_time
        logging.info(f"Execution completed in {duration.total_seconds():.2f} seconds")
        logging.info("=" * 50)

if __name__ == "__main__":
    main()