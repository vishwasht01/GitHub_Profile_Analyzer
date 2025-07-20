from dotenv import load_dotenv
import os


load_dotenv()  # Reads .env file
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')


from flask import Flask, render_template, request
import requests


app = Flask(__name__)

def fetch_github_profile(username):
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def fetch_github_repos(username):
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
        this_page = response.json()
        if not this_page:
            break
        repos.extend(this_page)
        page += 1
    return repos

def analyze_repos(repos):
    total_stars = sum(repo['stargazers_count'] for repo in repos)
    total_forks = sum(repo['forks_count'] for repo in repos)
    languages = {}
    for repo in repos:
        lang = repo['language']
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
    return {
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": languages
    }

def compute_score(stats, user_data):
    total_stars = stats["total_stars"]
    total_forks = stats["total_forks"]
    followers = user_data.get("followers", 0)
    public_repos = user_data.get("public_repos", 0)
    score = (total_stars * 2) + total_forks + (followers * 3) + public_repos
    return score

@app.route('/', methods=['GET'])
def home():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    username = request.form['username']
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
        return render_template('index.html', error="GitHub user not found")

if __name__ == '__main__':
    app.run(debug=True)
