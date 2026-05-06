# 🛡️ FraudShield — Digital Arrest Fraud Detection & Prevention System

**BCA Final Year Project**
Sneha Rajput (23/SCA/BCA/117) · Arpita Arora (23/SCA/BCA/072) · Laiba Noor (23/SCA/BCA/092)
*Under supervision of Dr. Stuti Tandon, Manav Rachna University — Feb 2026*

---

## 📁 Project Structure

```
fraudshield/
├── app.py                  ← Main Flask application (backend + routes + DB)
├── requirements.txt        ← Python dependencies
├── ml_model/
│   ├── __init__.py
│   └── detector.py         ← NLP + ML fraud detection engine
├── templates/
│   ├── base.html           ← Shared layout (navbar, footer)
│   ├── index.html          ← Homepage
│   ├── scam_checker.html   ← AI Scam Checker tool
│   ├── dashboard.html      ← User analytics dashboard
│   ├── login.html          ← Login page
│   ├── register.html       ← Register page
│   ├── safety_tips.html    ← Safety tips page
│   ├── recovery_guide.html ← Recovery guide
│   └── report_scam.html    ← Report a scam page
├── static/
│   ├── css/style.css       ← Full dark-theme stylesheet
│   └── js/main.js          ← Frontend interactions
└── instance/
    └── fraudshield.db      ← SQLite database (auto-created on first run)
```

---

## 🚀 How to Run (Step by Step)

### Step 1 — Make sure Python is installed
Open your terminal / command prompt and type:
```
python --version
```
You need **Python 3.8 or higher**. Download from https://python.org if needed.

---

### Step 2 — Open this project folder in terminal
```
cd path/to/fraudshield
```
*(Replace `path/to/fraudshield` with the actual folder location)*

---

### Step 3 — Create a virtual environment (recommended)
```
python -m venv venv
```

Activate it:
- **Windows:**  `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

---

### Step 4 — Install dependencies
```
pip install -r requirements.txt
```
This installs Flask, SQLAlchemy, scikit-learn, pandas, etc.

---

### Step 5 — Run the application
```
python app.py
```

You will see:
```
✅ FraudShield DB initialised
🚀 FraudShield running at http://127.0.0.1:5000
```

---

### Step 6 — Open in browser
Go to: **http://127.0.0.1:5000**

---

## 🔑 Features

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Landing page with stats, scam types, live alerts |
| Scam Checker | `/scam-checker` | AI-powered message analysis |
| Dashboard | `/dashboard` | User analytics (login required) |
| Safety Tips | `/safety-tips` | Prevention strategies |
| Recovery Guide | `/recovery-guide` | Post-scam recovery steps |
| Report Scam | `/report-scam` | Submit scam reports |
| Register | `/register` | Create account |
| Login | `/login` | Login to account |

## 🔌 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/check-scam` | Analyze text for scam probability |
| POST | `/api/report-scam` | Submit a scam report |
| GET  | `/api/dashboard-stats` | Live stats JSON |
| GET  | `/api/recent-checks` | User's check history |
| GET  | `/api/recent-reports` | Community reports |

---

## 🧠 Tech Stack

- **Backend:** Python, Flask, SQLAlchemy
- **Database:** SQLite (auto-created, no setup needed)
- **ML/NLP:** Custom NLP keyword scoring + scikit-learn (Random Forest)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Icons:** Font Awesome 6.5

---

## 📞 Emergency Contact
National Cyber Crime Helpline: **1930** | cybercrime.gov.in
