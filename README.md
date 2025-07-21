How to Get a GitHub API Key (Personal Access Token)
1. Log in to GitHub
Go to github.com and log in with your account.

2. Go to Settings
Click your profile picture (top right).
Click Settings.

3. Access "Developer settings"
Scroll down the left sidebar.
Click Developer settings.

4. Go to "Personal access tokens"
In the sidebar, click Personal access tokens.
Choose either Fine-grained tokens (recommended for new tokens) or Classic tokens.

5. Generate a New Token
Click Generate new token.
Give your token a name (note what it’s for).
Set an expiration date (recommended: not "No expiration" for security).
Select the permissions your app needs (e.g., repo, user, etc.).

6. Create the Token
Click Generate token at the bottom.

7. Copy Your Token
Copy the token now! You won’t be able to see it again.
Keep it secret—never share your token or commit it to version control.

8. Use Your Token
GITHUB_API_KEY=your_token_here



## Environment Setup

1. Copy `.env.example` to `.env`.
2. Add your GitHub API key and other required values.
3. Do not commit `.env` to version control.

