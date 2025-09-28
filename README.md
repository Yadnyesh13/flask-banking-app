# 💳 Flask Banking Portal

A secure, responsive banking portal built with Flask — designed for internal employee use to manage ATM-related account data. Inspired by real-world banking workflows, this app includes authentication, form entry, data management, and a professional UI.

---

## 🚀 Features

- 🔐 Employee Signup & Login (with bcrypt password hashing)
- 🧾 ATM Account Data Entry (name, account head, number, mobile, etc.)
- 📋 Previous Data View with Inline Edit/Delete
- 🏦 Branch-based data isolation
- 🎨 Bank-themed UI with responsive design
- 📜 Scrolling notice bar for employee alerts
- 🧠 Session-based access control

---

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** HTML, CSS, Bootstrap 5
- **Security:** bcrypt for password hashing
- **Deployment-ready:** Apache + mod_wsgi or Gunicorn + Nginx

---

## 📦 Installation

```bash
git clone https://github.com/Yadnyesh13/flask-banking-app.git
cd flask-banking-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
