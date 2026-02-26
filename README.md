# 🎯 MangaQuiz

### 🚀 A Production-Ready Role-Based Online Examination Platform

<p align="center">

![Django](https://img.shields.io/badge/Django-4.x-green?style=for-the-badge\&logo=django)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![Bootstrap](https://img.shields.io/badge/Frontend-Bootstrap-purple?style=for-the-badge\&logo=bootstrap)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?style=for-the-badge\&logo=sqlite)
![Status](https://img.shields.io/badge/Project-Active-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</p>

---

## 📌 Overview

**MangaQuiz** is a full-stack web-based examination management system built using **Django**.

It enables:

* 👨‍🏫 Instructors to create, manage, and assign tests
* 🎓 Students to attempt exams with auto-save and timer functionality
* 🛠 Admin to manage users and system-level controls

The system simulates a real-world online testing platform with secure authentication, role-based access control, real-time submission tracking, and controlled result publishing.

---

# 🏗️ System Architecture

```
MangaQuiz/
│
├── accounts/        # OTP authentication & role management
├── exams/           # Test & Question management logic
├── submissions/     # Answer storage & evaluation engine
├── dashboard/       # Instructor & Student dashboards
├── templates/       # HTML UI templates
├── static/          # CSS, JS, Assets
└── manage.py
```

### 🔹 Architecture Highlights

* Modular Django app structure
* Clear separation of concerns
* Role-based routing logic
* Secure backend validation layer
* Dynamic marks calculation engine

---

# ✨ Core Features

## 🔐 Authentication & Authorization

* OTP-based secure login
* Custom role system:

  * 👨‍🏫 Instructor
  * 🎓 Student
  * 🛠 Admin
* Role-protected routes
* CSRF protection enabled
* Secure session handling

---

## 📝 Instructor Panel

### Test Creation Engine

* Create tests with Title, Description, Duration, Total Marks, and Passing Criteria

### Question Management

* Add / Edit / Delete questions
* Supports:

  * Single Correct MCQs
  * Multiple Correct Options
* Automatic total marks calculation

### Assignment & Monitoring

* Assign tests to selected students
* View submissions dashboard
* Track performance per student
* Publish / Unpublish results dynamically

---

## 🧠 Student Panel

* View assigned tests
* Attempt exam with:

  * ⏳ Timer-based submission
  * 💾 Auto-save answers
  * 🔄 Question navigation
* Secure submission system
* View marks after result publication

---

## 📊 Admin Panel

* Manage Users, Roles, Tests, and Submissions
* Enhanced Django Admin integration
* System-level moderation controls

---

# 🔄 Application Workflow

* 1️⃣ User registers → OTP verification
* 2️⃣ Role assigned (Instructor / Student)
* 3️⃣ Instructor creates test
* 4️⃣ Instructor adds questions
* 5️⃣ Instructor assigns test
* 6️⃣ Student attempts exam (Auto-save enabled)
* 7️⃣ Submission stored securely
* 8️⃣ Instructor reviews responses
* 9️⃣ Instructor publishes results
* 🔟 Student views marks

---

# 🧩 Advanced Functionalities

* ✅ Auto-save mechanism for in-progress exams
* ✅ Timer-based submission enforcement
* ✅ Result publish/unpublish control
* ✅ Protected test access (only assigned students)
* ✅ Backend validation to prevent tampering
* ✅ Dynamic total marks computation
* ✅ Submission tracking system
* ✅ Role-based dashboard rendering

---

# ⚙️ Tech Stack

| Layer      | Technology                   |
| ---------- | ---------------------------- |
| Backend    | Django (Python)              |
| Frontend   | HTML, CSS, Bootstrap         |
| Database   | SQLite (Development)         |
| Auth       | OTP-Based Verification       |
| Deployment | Render / Railway / VPS Ready |

---

# 🛡️ Security Implementation

* CSRF protection enabled
* Role-based route guarding
* Server-side validation
* Authenticated test access
* OTP-based login verification
* Restricted direct URL manipulation

---

# 📸 Screenshots

> Add screenshots inside a `/screenshots` folder and link them here.

```
## Instructor Dashboard
![Instructor Dashboard](screenshots/instructor_dashboard.png)

## Student Exam Interface
![Student Panel](screenshots/student_panel.png)
```

---

# 🚀 Local Setup Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/MangaQuiz.git
cd MangaQuiz
```

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

## 6️⃣ Run Development Server

```bash
python manage.py runserver
```

Visit:
[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

# 📈 What This Project Demonstrates

* Advanced Django application structuring
* Role-based system architecture
* Real-world exam workflow logic
* Secure backend validation techniques
* Modular app design
* Scalable project planning
* Production-ready mindset

---

# 🔮 Future Enhancements

* Randomized question shuffling
* Negative marking implementation
* Analytics dashboard with performance charts
* CSV / Excel export of results
* REST API version using Django REST Framework
* Docker containerization
* Cloud deployment with CI/CD

---

# 👨‍💻 Developer

**Jeet Lohar**
Backend Developer | Django | Python | Full Stack Enthusiast

---

# ⭐ Why MangaQuiz Is Not Just Another CRUD Project

Unlike basic CRUD applications, MangaQuiz implements:

* A complete examination lifecycle
* Role-based permission system
* Real-time exam handling logic
* Submission tracking architecture
* Instructor-level moderation control
* Secure evaluation system

It reflects production-level thinking and real-world platform simulation rather than a simple academic project.

---

# 📜 License

This project is licensed under the MIT License.
