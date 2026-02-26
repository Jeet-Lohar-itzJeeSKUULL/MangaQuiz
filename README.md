📚 MangaQuiz
A Role-Based Online Test & Quiz Management Platform (Django)

🚀 MangaQuiz is a full-stack web application built using Django that enables instructors to create, assign, and manage tests while allowing students to attempt quizzes with auto-save functionality and real-time result publishing.

Designed with scalability, clean UI, and role-based architecture in mind, MangaQuiz simulates a real-world online examination platform.

🌟 Key Features
🔐 Authentication & Authorization

  OTP-based secure authentication
  
  Role-based access control:
  
    👨‍🏫 Instructor
    
    🎓 Student
    
    🛠 Admin
  
  Custom user roles and permissions

📝 Test Management (Instructor)

  Create Tests with:
  
    Title
    
    Description
    
    Duration
    
    Total Marks
    
    Passing Criteria
  
  Add / Edit / Delete Questions
  
  Question types supported:
  
    MCQs
    
    Multiple correct options
  
  Assign tests to selected students
  
  Publish / Unpublish results
  
  View submissions dashboard
  
  Track student performance

🧠 Student Panel

  View assigned tests
  
  Attempt test with:
  
    Timer support
    
    Auto-save answers
    
    Navigation between questions
  
  Submit test
  
  View results (after publishing)
  
  See marks and evaluation

📊 Admin Panel

  Manage:
  
    Users
    
    Roles
    
    Tests
    
    Submissions
  
  Full Django Admin integration
  
  Custom Admin dashboard enhancements

🏗️ Project Architecture

MangaQuiz follows a clean modular architecture:

    MangaQuiz/
    │
    ├── accounts/        # Authentication & Role management
    ├── exams/           # Test & Question logic
    ├── submissions/     # Answer storing & evaluation
    ├── dashboard/       # Instructor & Student dashboards
    ├── templates/       # HTML templates
    ├── static/          # CSS, JS, Images
    └── manage.py

⚙️ Tech Stack

Layer	            Technology Used
Backend	          Django (Python)
Frontend	        HTML, CSS, Bootstrap
Database	        SQLite (Development)
Auth	            OTP-based login
Hosting	          Ready for deployment (Render / Railway / VPS)

🔄 Core Functional Flow

  1. User registers (OTP verified)
  
  2. Role assigned (Student / Instructor)
  
  3. Instructor creates test
  
  4. Instructor adds questions
  
  5. Instructor assigns test
  
  6. Student attempts test
  
  7. Auto-save stores responses
  
  8. Instructor reviews submissions
  
  9. Instructor publishes results
  
  10. Student views results
 
🧩 Advanced Features Implemented

  ✅ Auto-save mechanism for test attempts
  
  ✅ Role-based dashboard rendering
  
  ✅ Result publish / unpublish toggle
  
  ✅ Submissions tracking per student
  
  ✅ Clean UI for question adding
  
  ✅ Protected test access (only assigned students)
  
  ✅ Timer-based submission handling
  
  ✅ Dynamic total marks calculation
  
  ✅ Secure backend validations

🔒 Security Considerations

  CSRF Protection enabled
  
  Role-based route protection
  
  Authenticated test access
  
  Server-side validation for submissions
  
  OTP verification for login security

🧪 How to Run Locally
1️⃣ Clone the Repository

    git clone https://github.com/your-username/MangaQuiz.git
    cd MangaQuiz

2️⃣ Create Virtual Environment

    python -m venv venv
    source venv/bin/activate   # Mac/Linux
    venv\Scripts\activate      # Windows

3️⃣ Install Dependencies

    pip install -r requirements.txt

4️⃣ Apply Migrations

    python manage.py makemigrations
    python manage.py migrate

5️⃣ Create Superuser

    python manage.py createsuperuser

6️⃣ Run Server

    python manage.py runserver

Open:

    http://127.0.0.1:8000/

🧠 What This Project Demonstrates

  Strong Django fundamentals
  
  Role-based system architecture
  
  Real-world exam management logic
  
  Backend validation skills
  
  Clean database modeling
  
  UI/UX structuring
  
  End-to-end workflow implementation
  
  Production-level thinking

📌 Future Improvements

  Randomized question order
  
  Negative marking logic
  
  Full test analytics dashboard
  
  CSV / Excel export of results
  
  Deployment on cloud
  
  Docker containerization
  
  REST API version (DRF)

📈 Learning Outcomes

  Through this project, I gained practical experience in:
  
  Designing scalable Django apps
  
  Managing relational database models
  
  Implementing real-time logic like auto-save
  
  Handling role-based authorization
  
  Building structured dashboard systems
  
  Debugging production-level issues

👨‍💻 Developer

    Jeet Lohar
    Backend Developer | Django | Python | Full Stack Enthusiast

⭐ Why MangaQuiz Stands Out

  Unlike basic CRUD projects, MangaQuiz simulates a real examination platform with:
  
  Complete lifecycle from creation → assignment → attempt → evaluation
  
  Role-based architecture
  
  Real-world workflow implementation
  
  Clean modular codebase
  
  Practical scalability
