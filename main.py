import os
import time
import pandas as pd

from dotenv import load_dotenv
from email.message import EmailMessage
import smtplib

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

df = pd.read_csv("emails.csv")

with open("email_template.txt", "r", encoding="utf-8") as f:
    template = f.read()

subject = template.splitlines()[0].replace("Subject:", "").strip()
body = "\n".join(template.splitlines()[1:]).strip()

for _, row in df.iterrows():

    email = row["email"]
    company = row["company"]

    msg = EmailMessage()

    msg["From"] = EMAIL_ADDRESS
    msg["To"] = email
    msg["Subject"] = subject

    personalized_body = f"""
Dear {company} Team,

{body}
"""

    msg.set_content(personalized_body)

    with open("Kerolos_Fady_CV.pdf", "rb") as cv:
        msg.add_attachment(
            cv.read(),
            maintype="application",
            subtype="pdf",
            filename="Kerolos_Fady_CV.pdf"
        )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print(f"[SUCCESS] {company} -> {email}")

    except Exception as ex:
        print(f"[FAILED] {company} -> {email}")
        print(ex)

    time.sleep(180)