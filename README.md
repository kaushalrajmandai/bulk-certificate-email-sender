# 📜 Bulk Certificate Email Sender

A lightweight Python script that automatically sends personalized certificates to participants via Gmail — built with zero third-party dependencies.

Originally built for the **Research and Development Club, ITM Skills University** to distribute certificates after a Peer Mentoring Session on Game Design & Development.

---

## ✨ Features

- 📧 Sends personalized emails to each recipient automatically
- 📎 Attaches individual PDF certificates to each email
- 🙍 Replaces `{name}` in the email body with each person's actual name
- ✅ Live terminal progress with success/failure log
- 🔒 Uses Gmail App Password — no OAuth setup needed
- 📦 Zero dependencies — uses only Python built-in libraries

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/your-username/bulk-certificate-email-sender.git
cd bulk-certificate-email-sender
```

### 2. No installs needed
This script uses only Python's built-in libraries (`smtplib`, `email`, `os`).  
Just make sure Python 3 is installed:
```bash
python3 --version
```

### 3. Get a Gmail App Password
> ⚠️ You **cannot** use your regular Gmail password. Google requires an App Password for scripts.

1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Click **Security** → enable **2-Step Verification**
3. Search **App Passwords** → click **Create**
4. Copy the 16-character password generated

### 4. Configure the script
Open `send_certificates.py` and fill in the following:

```python
SENDER_EMAIL    = "your_email@gmail.com"
SENDER_PASSWORD = "xxxx xxxx xxxx xxxx"   # Gmail App Password
CERTS_FOLDER    = "/path/to/your/certs/"  # folder with certificate PDFs
```

Set the filename pattern to match your PDFs:
```python
CERT_FILENAME_PATTERN = "Certificate_{cert}.pdf"
# e.g. Certificate_1.pdf, Certificate_2.pdf ...
```

Edit the subject and email body:
```python
SUBJECT = "Your Certificate of Appreciation"

BODY_TEMPLATE = """Dear {name},
...
"""
```

### 5. Add your recipients
```python
recipients = [
    {"name": "John Doe",   "email": "john@example.com",  "cert": 1},
    {"name": "Jane Smith", "email": "jane@example.com",  "cert": 2},
    # add more...
]
```

### 6. Run it
```bash
python3 send_certificates.py
```

---

## 📺 Example Output

```
=======================================================
  Bulk Certificate Email Sender
=======================================================
  From   : yourname@gmail.com
  Total  : 5 recipients
=======================================================
Connecting to Gmail...

✓ Login successful!

[ 1/5] John Doe (john@example.com)...      ✓ Sent
[ 2/5] Jane Smith (jane@example.com)...    ✓ Sent
[ 3/5] Alice Johnson (alice@example.com)... ✓ Sent
[ 4/5] Bob Williams (bob@example.com)...   ✓ Sent
[ 5/5] Charlie Brown (charlie@example.com)... ✓ Sent

=======================================================
  ✓ 5 emails sent successfully
=======================================================
```

---

## 📁 Project Structure

```
bulk-certificate-email-sender/
├── send_certificates.py   # main script
├── README.md
└── .gitignore
```

---

## 🔒 Security

- Never commit your real email or App Password to GitHub
- Add a `.env` file and use `python-dotenv` if you want to manage credentials more securely

---

## 🛠️ Built With

- Python 3
- `smtplib` — Gmail SMTP connection
- `email` — MIME email construction (text + PDF attachment)
- `os` — file path handling

---

## 👤 Author

**Your Name**  
Member, Research and Development Club  
ITM Skills University – School of Future Tech  
[LinkedIn](https://linkedin.com/in/your-profile) · [GitHub](https://github.com/your-username)

---

## 📄 License

MIT License — free to use, modify, and share.
