# Email OTP Verification System (Gmail API)

A Python-based Email OTP (One-Time Password) verification system built using the Gmail API and OAuth 2.0.  
This project demonstrates secure email-based verification with OTP expiry, resend functionality, and retry limits.

---

## 🚀 Features

- Email OTP delivery using Gmail API
- OAuth 2.0 authentication (no SMTP, no passwords)
- OTP expiry time: **10 minutes**
- OTP resend with **60-second cooldown**
- Maximum **3 retry attempts**
- Old OTP invalidated on resend
- Virtual environment (venv) support
- Secure handling of credentials (not committed)

---

## 🛠 Tech Stack

- Python 3.10+
- Gmail API
- Google OAuth 2.0
- Virtual Environment (venv)

---

## 📁 Project Structure

```
EMAIL-OTP/
├── email_otp.py
├── requirements.txt
├── README.md
├── .gitignore
├── credentials.json   # NOT committed (local only)
├── token.json         # Auto-generated (local only)
└── venv/              # Virtual environment (ignored)
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/email-otp-gmail-api.git
cd email-otp-gmail-api
```

---

### 2️⃣ Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

---

### 4️⃣ Google Cloud configuration

1. Go to **Google Cloud Console**
2. Create a new project
3. Enable **Gmail API**
4. Configure **OAuth consent screen**
   - User type: External
   - Add your Gmail as a **Test User**
5. Create **OAuth Client ID**
   - Application type: Desktop App
6. Download the file and rename it to:
   ```
   credentials.json
   ```
7. Place it in the project root directory

⚠️ **Do NOT upload `credentials.json` to GitHub**

---

### 5️⃣ Run the application
```bash
python email_otp.py
```

On first run:
- A browser window will open
- Sign in with your Gmail
- Click **Advanced → Go to app (unsafe) → Allow**
- OTP email will be sent

---

## 🔐 How It Works

1. User enters an email address
2. A 6-digit OTP is generated
3. OTP is sent via Gmail API
4. User can:
   - Enter OTP
   - Resend OTP after cooldown
5. OTP expires after 10 minutes
6. Verification fails after 3 wrong attempts

---

## ⚠️ Important Notes

- This project uses Gmail API in **Testing mode**
- Only developer-approved test users can authorize the app
- Not intended for production without Google OAuth verification
- Designed for **learning, college projects, and demonstrations**

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👤 Author

**Tanmay Sahu**

---

## ⭐ Acknowledgements

- Google Gmail API documentation
- Python official documentation

