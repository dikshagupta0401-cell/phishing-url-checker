from flask import Flask, render_template, request

app = Flask(__name__)

SUSPICIOUS_WORDS = ['login', 'verify', 'account', 'secure', 'update', 
                     'confirm', 'banking', 'signin', 'password', 'free', 'bonus']

def check_url(url):
    score = 0
    reasons = []

    if not url.startswith('https://'):
        score += 2
        reasons.append("URL HTTPS use nahi karta (insecure)")

    if '@' in url:
        score += 3
        reasons.append("URL mein '@' symbol hai (redirect trick ho sakta hai)")

    if url.count('.') > 3:
        score += 2
        reasons.append("Bahut zyada dots hain URL mein (subdomain trick)")

    if url.count('-') > 2:
        score += 1
        reasons.append("Bahut zyada hyphens hain (fake domain jaisa)")

    if len(url) > 75:
        score += 2
        reasons.append("URL bahut lamba hai (suspicious)")

    for word in SUSPICIOUS_WORDS:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious word mila: '{word}'")

    import re
    ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'
    if re.search(ip_pattern, url):
        score += 3
        reasons.append("URL mein IP address hai domain name ki jagah")

    if score >= 6:
        result = "⚠️ Likely Phishing"
    elif score >= 3:
        result = "⚠️ Suspicious"
    else:
        result = "✅ Safe"

    return result, score, reasons

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    score = None
    reasons = []
    url = ""

    if request.method == 'POST':
        url = request.form['url']
        result, score, reasons = check_url(url)

    return render_template('index.html', result=result, score=score, 
                            reasons=reasons, url=url)

if __name__ == '__main__':
    app.run(debug=True)