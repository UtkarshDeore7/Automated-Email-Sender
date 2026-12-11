import os
import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ==========================================================
# 1. DUMMY DATASET (Requirement: At least 3 recipients)
# ==========================================================
# As per guidelines, using sample data for testing purposes
recipients_data = [
    {"name": "Client Rahul", "email": "rahul.test@example.com"},
    {"name": "Partner Sneha", "email": "sneha.test@example.com"},
    {"name": "Team Amit", "email": "amit.test@example.com"}
]

# ==========================================================
# 2. SENDER CONFIGURATION
# ==========================================================
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "your_email@gmail.com")
# Use the 16-digit App Password generated from Google Account
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "YOUR_APP_PASSWORD_HERE")

def execute_email_automation():
    print("Initializing Automated Email System...")

    # ======================================================
    # 3. SCHEDULING (Requirement: Future delivery)
    # ======================================================
    # Simulating a scheduled delay before sending
    print("System Status: Waiting 10 seconds for scheduled start...")
    time.sleep(10)

    for person in recipients_data:
        try:
            # ==============================================
            # 4. CUSTOMIZATION (Requirement: Unique content)
            # ==============================================
            message = MIMEMultipart()
            message['From'] = SENDER_EMAIL
            message['To'] = person['email']
            message['Subject'] = f"Scheduled Business Update - {person['name']}"
            
            body = f"Hello {person['name']},\n\nThis is a scheduled routine email sent using my Python script for my Vaidsys Technologies internship project."
            message.attach(MIMEText(body, 'plain'))

            # ==============================================
            # 5. SMTP SERVER CONNECTION
            # ==============================================
            # Connecting to Gmail SMTP server on port 587
            session = smtplib.SMTP('smtp.gmail.com', 587)
            session.starttls()  # Secure the connection
            session.login(SENDER_EMAIL, SENDER_PASSWORD)
            session.send_message(message)
            session.quit()
            
            print(f"Delivery Successful: {person['name']}")

        except Exception as error_msg:
            # ==============================================
            # 6. ERROR HANDLING (Requirement: Failure notifications)
            # ==============================================
            print(f"Delivery Failed for {person['name']}. Error: {error_msg}")

if __name__ == "__main__":
    execute_email_automation()
    print("Execution Completed.")
