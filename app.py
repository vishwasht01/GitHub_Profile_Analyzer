from dotenv import load_dotenv
import os
import requests
from flask import Flask, render_template, request

load_dotenv()
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')

app = Flask(__name__)


def fetch_github_profile(username):
    """Fetches a user's GitHub profile data."""
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    return None


def fetch_github_repos(username):
    """Fetches all public repositories for a user, handling pagination."""
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{username}/repos?per_page=100&page={page}"
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            break
        page_data = response.json()
        if not page_data:
            break
        repos.extend(page_data)
        page += 1
    return repos


def analyze_repos(repos):
    """
    Analyzes repository data safely.
    Uses .get() to prevent crashes if keys are missing.
    """
    total_stars = sum(repo.get('stargazers_count', 0) for repo in repos)
    total_forks = sum(repo.get('forks_count', 0) for repo in repos)
    languages = {}
    for repo in repos:
        lang = repo.get('language', None)  # Safely get language
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
    return {
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": languages
    }


def compute_score(stats, user_data):
    """
    Calculates a standardized profile score, a tier, and a normalized score out of 100.
    """
    # Raw score calculation (same as before)
    raw_score = (stats["total_stars"] * 2) + stats["total_forks"] + (user_data.get("followers", 0) * 3) + user_data.get("public_repos", 0)

    # Tier assignment based on raw score
    if raw_score >= 10000:
        tier = "Diamond"
        normalized_score = 90 + (raw_score - 10000) / (raw_score + 1000) # Closer to 100
    elif raw_score >= 5000:
        tier = "Platinum"
        normalized_score = 80 + (raw_score - 5000) / 500
    elif raw_score >= 1000:
        tier = "Gold"
        normalized_score = 60 + (raw_score - 1000) / 200
    elif raw_score >= 200:
        tier = "Silver"
        normalized_score = 40 + (raw_score - 200) / 40
    elif raw_score >= 50:
        tier = "Bronze"
        normalized_score = 20 + (raw_score - 50) / 8
    else:
        tier = "Newcomer"
        normalized_score = raw_score / 2.5

    # Ensure normalized score is capped at 100
    normalized_score = min(int(normalized_score), 100)

    return {
        "raw": raw_score,
        "tier": tier,
        "normalized": normalized_score
    }

@app.route('/')
def home():
    """Renders the homepage."""
    return render_template("index.html")


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Handles the profile analysis request with robust error handling.
    """
    username = request.form['username']
    try:
        user_data = fetch_github_profile(username)
        if user_data:
            repos = fetch_github_repos(username)
            stats = analyze_repos(repos)
            score = compute_score(stats, user_data)
            return render_template(
                'result.html',
                data=user_data,
                repos=repos,
                stats=stats,
                score=score
            )
        else:
            # User not found, return to homepage with an error message
            return render_template('index.html', error=f"GitHub user '{username}' not found.")

    except Exception as e:
        # Catch any other unexpected errors (e.g., API issues, data parsing errors)
        print(f"An error occurred for username '{username}': {e}")  # For your debugging
        return render_template('index.html', error="An unexpected error occurred. Please try again.")


if __name__ == '__main__':
    app.run(debug=True)
