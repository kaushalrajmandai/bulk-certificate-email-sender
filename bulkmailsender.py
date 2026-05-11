"""
=============================================================
  Bulk Certificate Email Sender
  Author: Your Name
  GitHub: github.com/your-username

  Description:
  Automatically sends personalized emails with PDF certificates
  attached to each recipient. Uses only Python built-in libraries
  — no pip install required.
=============================================================

HOW TO USE (step by step):
---------------------------
1. Fill in SENDER_EMAIL and SENDER_PASSWORD below
   (read the App Password instructions carefully)

2. Set CERTS_FOLDER to where your certificate PDFs are saved

3. Set CERT_FILENAME_PATTERN to match your PDF naming format
   e.g. if files are "Certificate_1.pdf", use "Certificate_{cert}.pdf"

4. Edit SUBJECT and BODY_TEMPLATE for your event

5. Fill in the recipients list with each person's name, email, cert number

6. Open Terminal and run:
       python3 send_certificates.py

=============================================================
HOW TO GET A GMAIL APP PASSWORD:
----------------------------------
  Gmail blocks regular passwords for scripts. You need an App Password.

  Step 1 → Go to https://myaccount.google.com
  Step 2 → Click "Security" in the left sidebar
  Step 3 → Turn on "2-Step Verification" if it's off
  Step 4 → Search "App Passwords" in the search bar at the top
  Step 5 → Give it a name (e.g. "certificate sender") → click Create
  Step 6 → Copy the 16-character password shown
  Step 7 → Paste it as SENDER_PASSWORD below

  ⚠️  Never share or commit your App Password to GitHub!
=============================================================
"""

import smtplib                                  # for connecting to Gmail's SMTP server
import os                                       # for building file paths
from email.mime.multipart import MIMEMultipart  # email container (text + attachments)
from email.mime.text import MIMEText            # plain text email body
from email.mime.base import MIMEBase            # base class for attachments
from email import encoders                      # for encoding PDF as base64


# ─────────────────────────────────────────────────────────────
#  STEP 1 — YOUR GMAIL CREDENTIALS
#  Replace these with your actual values before running
# ─────────────────────────────────────────────────────────────

SENDER_EMAIL    = "your_email@gmail.com"    # your Gmail address
SENDER_PASSWORD = "xxxx xxxx xxxx xxxx"     # 16-character Gmail App Password (NOT your login password)


# ─────────────────────────────────────────────────────────────
#  STEP 2 — CERTIFICATE PDF FOLDER & FILE NAMING
# ─────────────────────────────────────────────────────────────

# Full path to the folder where your certificate PDFs are stored
# Mac example:     "/Users/yourname/Downloads/certificates/"
# Windows example: "C:\\Users\\yourname\\Downloads\\certificates\\"
CERTS_FOLDER = "/path/to/your/certs/folder"

# Pattern for your PDF filenames — {cert} is replaced by the cert number
# e.g. "Certificate_{cert}.pdf"  →  "Certificate_1.pdf", "Certificate_2.pdf" ...
# e.g. "cert_{cert}.pdf"         →  "cert_1.pdf", "cert_2.pdf" ...
CERT_FILENAME_PATTERN = "Certificate_{cert}.pdf"

# How the attachment will appear in the recipient's inbox
# {name} is replaced by the recipient's name
ATTACHMENT_NAME_PATTERN = "Certificate_{name}.pdf"


# ─────────────────────────────────────────────────────────────
#  STEP 3 — EMAIL SUBJECT AND BODY
#  Use {name} anywhere in BODY_TEMPLATE — it gets replaced
#  automatically with each recipient's actual name
# ─────────────────────────────────────────────────────────────

SUBJECT = "Your Certificate of Appreciation"

BODY_TEMPLATE = """Dear {name},

Congratulations! Please find attached your Certificate of Appreciation
for successfully completing [EVENT NAME] on [DATE].

We appreciate your participation and hope this experience was
valuable for your learning journey.

Warm regards,
[YOUR NAME]
[CLUB / ORGANIZATION NAME]"""


# ─────────────────────────────────────────────────────────────
#  STEP 4 — RECIPIENTS LIST
#
#  Add one entry per person as a dictionary:
#    "name"  → recipient's full name (used in email body + attachment name)
#    "email" → recipient's email address
#    "cert"  → certificate number (must match the number in your PDF filename)
#
#  Replace the example entries below with your actual participants.
# ─────────────────────────────────────────────────────────────

recipients = [
    {"name": "John Doe",       "email": "john.doe@example.com",       "cert": 1},
    {"name": "Jane Smith",     "email": "jane.smith@example.com",     "cert": 2},
    {"name": "Alice Johnson",  "email": "alice.johnson@example.com",  "cert": 3},
    {"name": "Bob Williams",   "email": "bob.williams@example.com",   "cert": 4},
    {"name": "Charlie Brown",  "email": "charlie.brown@example.com",  "cert": 5},
    # Add more recipients here...
    # {"name": "Your Name", "email": "their@email.com", "cert": 6},
]


# ─────────────────────────────────────────────────────────────
#  CORE FUNCTIONS — no need to edit below this line
# ─────────────────────────────────────────────────────────────

def build_email(recipient):
    """
    Builds a complete email with a personalized body and PDF attached.

    MIME (Multipurpose Internet Mail Extensions) is the standard format
    for emails that carry attachments. We use MIMEMultipart to combine
    a text body + a PDF file into one email.
    """
    name     = recipient["name"]
    email    = recipient["email"]
    cert_num = recipient["cert"]

    # Build the full path to the PDF file for this recipient
    cert_filename = CERT_FILENAME_PATTERN.format(cert=cert_num)
    cert_path     = os.path.join(CERTS_FOLDER, cert_filename)

    # Stop early if the PDF doesn't exist — better than a confusing crash
    if not os.path.exists(cert_path):
        raise FileNotFoundError(f"PDF not found: {cert_path}")

    # Create the email container that can hold both text and attachments
    msg            = MIMEMultipart()
    msg["From"]    = SENDER_EMAIL
    msg["To"]      = email
    msg["Subject"] = SUBJECT

    # Swap {name} placeholder in the body with the actual recipient name
    personalized_body = BODY_TEMPLATE.format(name=name)
    msg.attach(MIMEText(personalized_body, "plain"))  # "plain" = no HTML, just text

    # Open the PDF in binary mode ("rb") and attach it to the email
    with open(cert_path, "rb") as f:
        attachment = MIMEBase("application", "octet-stream")  # generic binary type
        attachment.set_payload(f.read())                      # load raw PDF bytes
        encoders.encode_base64(attachment)                    # convert to base64 (safe for email transport)

        # Set the filename the recipient sees when they open the email
        display_name = ATTACHMENT_NAME_PATTERN.format(name=name)
        attachment.add_header("Content-Disposition", f'attachment; filename="{display_name}"')
        msg.attach(attachment)

    return msg


def main():
    """
    Connects to Gmail's SMTP server and sends emails one by one.

    SMTP  = Simple Mail Transfer Protocol (the standard for sending emails)
    SSL   = Secure Sockets Layer (encrypts the connection so it's safe)
    Port 465 = standard SSL port for Gmail
    """
    print("=" * 55)
    print("  Bulk Certificate Email Sender")
    print("=" * 55)
    print(f"  From   : {SENDER_EMAIL}")
    print(f"  Total  : {len(recipients)} recipients")
    print("=" * 55)
    print("Connecting to Gmail...\n")

    sent   = 0
    failed = 0

    try:
        # Open a secure SSL connection to Gmail — "with" auto-closes it when done
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:

            # Log in using your Gmail and App Password
            smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
            print("✓ Login successful!\n")

            # Send one email per recipient
            for i, recipient in enumerate(recipients, start=1):
                name  = recipient["name"]
                email = recipient["email"]

                # flush=True forces the text to print immediately (without newline)
                print(f"[{i:2}/{len(recipients)}] {name} ({email})...", end=" ", flush=True)

                try:
                    msg = build_email(recipient)                         # build the email
                    smtp.sendmail(SENDER_EMAIL, email, msg.as_string())  # send it
                    print("✓ Sent")
                    sent += 1

                except FileNotFoundError as e:
                    print(f"✗ Skipped — {e}")   # PDF was missing
                    failed += 1

                except Exception as e:
                    print(f"✗ Failed  — {e}")   # bad email, network issue, etc.
                    failed += 1

    except smtplib.SMTPAuthenticationError:
        # Wrong email or password
        print("✗ Login failed!")
        print("  → Use a Gmail APP PASSWORD, not your regular password.")
        print("  → See setup instructions at the top of this file.")
        return

    except Exception as e:
        print(f"✗ Connection error: {e}")
        return

    # Summary
    print(f"\n{'=' * 55}")
    print(f"  ✓ {sent} emails sent successfully")
    if failed > 0:
        print(f"  ✗ {failed} failed — check the errors above")
    print("=" * 55)


# Only run main() when this file is executed directly
# (not when imported as a module in another script)
if __name__ == "__main__":
    main()