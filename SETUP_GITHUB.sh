#!/bin/bash
# Quick setup script for GitHub repository
# Run this AFTER creating the repository on GitHub

echo "=== GitHub Repository Setup ==="
echo ""
echo "Your GitHub username: leslieuc"
echo ""
read -p "Enter your GitHub repository name (e.g., visualizeCSV): " REPO_NAME

if [ -z "$REPO_NAME" ]; then
    echo "Error: Repository name cannot be empty"
    exit 1
fi

echo ""
echo "Setting up remote repository..."
echo ""

# Add remote (HTTPS)
git remote add origin https://github.com/leslieuc/$REPO_NAME.git

# Rename branch to main
git branch -M main

echo ""
echo "✅ Remote added successfully!"
echo ""
echo "Next steps:"
echo "1. Make sure you've created the repository on GitHub.com"
echo "2. Choose your authentication method:"
echo ""
echo "   Option A - Personal Access Token:"
echo "   git push -u origin main"
echo "   (When prompted, use your GitHub username and Personal Access Token as password)"
echo ""
echo "   Option B - SSH (if you have SSH keys set up):"
echo "   git remote set-url origin git@github.com:leslieuc/$REPO_NAME.git"
echo "   git push -u origin main"
echo ""
echo "To check your remote:"
echo "   git remote -v"
echo ""

