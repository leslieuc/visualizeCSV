# Publishing to GitHub

This guide will help you publish this project to GitHub.

## Step 1: Create Initial Commit

```bash
git commit -m "Initial commit: CSV visualization dashboard with enhanced CSV support"
```

## Step 2: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Choose a repository name (e.g., `visualizeCSV` or `csv-visualizer`)
5. Add a description: "Interactive CSV data visualization dashboard with Streamlit and Dash"
6. Choose **Public** (or Private if you prefer)
7. **DO NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

## Step 3: Configure Git (First Time Only)

If you haven't configured git with your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 4: Choose Authentication Method

GitHub requires authentication. You have **two options**:

### Option A: Personal Access Token (PAT) - Recommended for HTTPS

**Step 1:** Create a Personal Access Token on GitHub:
1. Go to GitHub.com → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name (e.g., "CSV Visualizer Project")
4. Select scopes: Check `repo` (full control of private repositories)
5. Click "Generate token"
6. **Copy the token immediately** (you won't see it again!)

**Step 2:** Use HTTPS URL with your token:
```bash
# Add the remote repository (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Rename branch to 'main'
git branch -M main

# Push your code (GitHub will prompt for username and password)
# Username: YOUR_USERNAME
# Password: PASTE_YOUR_TOKEN_HERE (not your GitHub password!)
git push -u origin main
```

**Tip:** You can also embed the token in the URL (less secure but convenient):
```bash
git remote add origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/REPO_NAME.git
```

### Option B: SSH Keys - Recommended for Frequent Use

**Step 1:** Check if you have SSH keys:
```bash
ls -la ~/.ssh/id_*.pub
```

**Step 2a:** If you have keys, copy your public key:
```bash
cat ~/.ssh/id_rsa.pub
# or
cat ~/.ssh/id_ed25519.pub
```

**Step 2b:** If you don't have keys, generate one:
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
# Press Enter to accept default location
# Optionally set a passphrase for extra security
```

**Step 3:** Add SSH key to GitHub:
1. Copy your public key: `cat ~/.ssh/id_ed25519.pub` (or `id_rsa.pub`)
2. Go to GitHub.com → Settings → SSH and GPG keys
3. Click "New SSH key"
4. Paste your public key and save

**Step 4:** Use SSH URL:
```bash
# Add the remote repository (replace YOUR_USERNAME and REPO_NAME)
git remote add origin git@github.com:YOUR_USERNAME/REPO_NAME.git

# Rename branch to 'main'
git branch -M main

# Push your code (no password needed if SSH key is set up)
git push -u origin main
```

**Test SSH connection:**
```bash
ssh -T git@github.com
# Should say: "Hi YOUR_USERNAME! You've successfully authenticated..."
```

## Step 5: Verify

Visit your repository on GitHub to verify all files are uploaded correctly.

## Optional: Add Topics/Tags

On your GitHub repository page, click the gear icon next to "About" and add topics like:
- `csv`
- `data-visualization`
- `streamlit`
- `python`
- `dashboard`
- `data-analysis`

## Optional: Add Badges

You can add badges to your README.md for:
- License
- Python version
- Streamlit version

Example:
```markdown
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
```

## Notes

- The `venv/` folder is already excluded by `.gitignore`
- The `output/` folder is also excluded (generated files)
- Only source code and documentation are included

