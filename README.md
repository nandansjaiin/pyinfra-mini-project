# Pyinfra Mini Project – DevOps Automation

## Project Overview

This project demonstrates infrastructure automation using Pyinfra and Python on Ubuntu Linux.

The project automates Nginx installation, website deployment and service management.

## Technologies Used

- Ubuntu Linux (WSL2)
- Python 3
- Pyinfra
- Git and GitHub
- Nginx

## Project Architecture

Windows → WSL2 Ubuntu → Python → Pyinfra → Nginx → Website

## Project Structure

```text
pyinfra-project/
├── inventory.py
├── deploy.py
├── website/
│   └── index.html
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd pyinfra-project
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Pyinfra

```bash
pip install pyinfra
```

## Deployment

Preview automation:

```bash
pyinfra inventory.py deploy.py --dry
```

Execute automation:

```bash
pyinfra inventory.py deploy.py
```

## Verification

```bash
sudo systemctl status nginx
curl http://localhost
```

## Key DevOps Concepts

- Infrastructure Automation
- Infrastructure as Code
- Python Automation
- Linux Administration
- Nginx Configuration
- Idempotency
- Git Version Control

## Project Outcome

Successfully automated Nginx installation and static website deployment using Pyinfra.
