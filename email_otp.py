import random
import time
import base64
from email.message import EmailMessage
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
OTP_EXPIRY = 600 #10 minutes
RESEND_COOLDOWN = 60 #60 seconds
MAX_RETRIES = 3

def gmail_authenticate():
    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json", SCOPES
    )
    return flow.run_local_server(port=0)

def send_email(service, to_email, otp):
    msg = EmailMessage()
    msg["To"] = to_email
    msg["From"] = "me"
    msg["Subject"] = "Your OTP Code"
    msg.set_content(
        f"Your OTP is: {otp}\n"
        f"Valid for 10 minutes.\n"
        f"Do not share this code."
    )
    encoded_msg = base64.urlsafe_b64encode(
        msg.as_bytes()
    ).decode()
    service.users().messages().send(
        userId="me",
        body={"raw": encoded_msg}
    ).execute()




email = input("Enter your email: ")
creds = gmail_authenticate()
service = build("gmail", "v1", credentials=creds)
otp = random.randint(100000, 999999)
otp_time = time.time()
last_sent = otp_time
attempts = 0
send_email(service, email, otp)
print("OTP sent.")

while True:
    user_input = input("\nEnter OTP or type RESEND: ").strip()
    now = time.time()
    if now - otp_time > OTP_EXPIRY:
        print("OTP expired. Please request a new one.")
        break
    if user_input.upper() == "RESEND":
        if now - last_sent < RESEND_COOLDOWN:
            wait = int(RESEND_COOLDOWN - (now - last_sent))
            print(f"Please wait {wait} seconds before resending.")
            continue
        otp = random.randint(100000, 999999)
        otp_time = time.time()
        last_sent = otp_time
        attempts = 0  #reset retries
        send_email(service, email, otp)
        print("New OTP sent.")
        continue

    if user_input.isdigit() and int(user_input) == otp:
        print("Email verified successfully")
        break
    else:
        attempts += 1
        remaining = MAX_RETRIES - attempts
        print(f"Invalid OTP. Attempts left: {remaining}")
        if attempts >= MAX_RETRIES:
            print("Too many wrong attempts. OTP invalidated.")
            break

"""this program was made for fun purpose only but you can use it in your projects for 
   authentication via email otp. Make sure to handle credentials and sensitive data securely."""