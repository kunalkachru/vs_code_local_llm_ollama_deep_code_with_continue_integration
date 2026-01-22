# Git & GitHub Setup Guide

This guide walks you through initializing Git, committing your project, and pushing it to GitHub.

---

## Step 1: Check if Git is Installed

```zsh
git --version
```

**Expected output:**
```
git version 2.x.x
```

If not installed, install via Homebrew:
```zsh
brew install git
```

---

## Step 2: Configure Git (One Time on Your Machine)

Tell Git who you are (needed for commit history):

```zsh
git config --global user.name "Your Full Name"
git config --global user.email "your.email@example.com"
```

**Verify:**
```zsh
git config --global user.name
git config --global user.email
```

---

## Step 3: Initialize Git in Your Project

```zsh
cd /Users/kunalkachru/python/testproject

# Initialize a new git repository
git init

# Verify
ls -la | grep git
# Should see: .git
```

---

## Step 4: Check What Will Be Committed

```zsh
git status
```

**You should see:**
- ✅ Files to commit (Pipfile, requirements.txt, jupyter_first_example.ipynb, etc.)
- ✅ Files ignored (venv/, .venv/, __pycache__, etc. — from .gitignore)

---

## Step 5: Add All Files to Git

```zsh
# Add all non-ignored files
git add .

# Verify what's staged
git status
```

**Green output = ready to commit**

---

## Step 6: Make Your First Commit

```zsh
git commit -m "Initial commit: Python algorithm practice project with Pipenv setup"
```

**Good commit message tips:**
- Start with a verb (Initial, Add, Fix, Update, etc.)
- Be descriptive but concise
- Use present tense

---

## Step 7: Create a GitHub Repository

1. Go to **https://github.com/new**
2. **Repository name:** `testproject` (or your preferred name)
3. **Description:** "Python algorithm practice project with Pipenv and Jupyter"
4. **Visibility:** Choose `Public` or `Private`
5. **DO NOT initialize with README** (we already have commits)
6. Click **Create repository**

---

## Step 8: Connect Your Local Repo to GitHub

After creating the GitHub repo, you'll see instructions. Copy the HTTPS URL (looks like):
```
https://github.com/your-username/testproject.git
```

Then run:

```zsh
# Add GitHub as the remote origin
git remote add origin https://github.com/YOUR-USERNAME/testproject.git

# Verify
git remote -v
# Should show:
# origin  https://github.com/YOUR-USERNAME/testproject.git (fetch)
# origin  https://github.com/YOUR-USERNAME/testproject.git (push)
```

**Replace `YOUR-USERNAME` with your actual GitHub username**

---

## Step 9: Push to GitHub

```zsh
# Push your commits to GitHub
git branch -M main
git push -u origin main
```

**What this does:**
- `branch -M main` — Renames the default branch to `main`
- `push -u origin main` — Uploads your commits to GitHub (sets upstream tracking)

**First time?** You may be prompted for authentication:
- **Option A:** Use GitHub password (if enabled)
- **Option B:** Create a Personal Access Token (recommended)
  - Go to GitHub Settings → Developer settings → Personal access tokens
  - Create new token with `repo` scope
  - Paste it when prompted for password

---

## Step 10: Verify on GitHub

1. Go to **https://github.com/YOUR-USERNAME/testproject**
2. You should see:
   - ✅ Your files (Pipfile, requirements.txt, jupyter_first_example.ipynb, etc.)
   - ✅ `.gitignore` file
   - ✅ `.github/copilot-instructions.md`
   - ✅ `CONTINUE_DEV_SETUP.md`
   - ❌ No `venv/` folder (ignored, as intended)

---

## Going Forward: Standard Git Workflow

Every time you make changes:

```zsh
# See what changed
git status

# Stage changes
git add .

# Commit with a message
git commit -m "Your descriptive message"

# Push to GitHub
git push
```

Or in one line:
```zsh
git add . && git commit -m "Your message" && git push
```

---

## Useful Git Commands

```zsh
# See commit history
git log

# See changes in a specific file
git diff filename.py

# Undo last commit (keep changes)
git reset --soft HEAD~1

# See all branches
git branch -a

# Create a new branch
git checkout -b feature-name
```

---

## Troubleshooting

### "fatal: not a git repository"
```zsh
# You're not in the project directory
cd /Users/kunalkachru/python/testproject
git status
```

### "Permission denied" or "Authentication failed"
```zsh
# Use SSH instead of HTTPS (if SSH key is set up)
git remote set-url origin git@github.com:YOUR-USERNAME/testproject.git
git push
```

### "branch 'main' doesn't exist"
```zsh
git branch -M main
git push -u origin main
```

---

## Reference Files

- **Project root:** `/Users/kunalkachru/python/testproject`
- **Git config:** `~/.gitconfig`
- **Local git data:** `.git/` folder (hidden)
- **Ignore rules:** `.gitignore`

---

## Next Steps

1. Complete steps 1–10 above
2. Verify your repo on GitHub
3. Share the GitHub link with teammates
4. Keep committing as you add features!

Happy coding! 🚀
