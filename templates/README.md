# 🔍 Phishing URL Checker

A simple web application built for HackDevengers 1.0 that helps users identify potentially malicious/phishing URLs before clicking on them.

## Problem
Phishing attacks are one of the most common cybersecurity threats, tricking users into clicking malicious links disguised as legitimate websites.

## Solution
This tool analyzes a given URL against multiple red-flag indicators commonly found in phishing links:
- Missing HTTPS
- Presence of '@' symbol
- Excessive dots/hyphens in domain
- Unusually long URLs
- Suspicious keywords (login, verify, secure, etc.)
- Use of IP address instead of domain name

Based on these checks, it calculates a risk score and classifies the URL as **Safe**, **Suspicious**, or **Likely Phishing**.

## Tech Stack
- Python (Flask) — Backend logic
- HTML/CSS — Frontend

## How to Run
1. Install Flask: `pip install flask`
2. Run: `python app.py`
3. Open browser: `http://127.0.0.1:5000`

## Built By
Diksha Gupta — B.Voc Cybersecurity & Forensics, B.K. Birla College