# 📊 Student Performance Predictor

A comprehensive Django-based web application for predicting and tracking student academic performance with AI-powered features.

## ✨ Features

### For Students & Parents:
- **📋 Attendance Tracker** - Real-time attendance tracking with percentage calculations
- **🤖 CoPilot Notes Summarizer** - AI-powered note summarization and exam-focused topic extraction
- **📊 Digital Learning Analytics** - Track study progress, performance metrics, and subject-wise analysis
- **🎯 AI Personal Study Plan** - Personalized study task planning and management
- **⏰ Daily Reminders** - Set custom reminders to maintain study consistency
- **⚡ Progress & Early Alerts** - Monitor overall progress and receive early performance alerts

### For Teachers:
- **📋 Attendance Management** - Mark and track attendance for multiple sections
- **📊 Class Analytics** - Monitor class performance and student metrics

## 🎨 Design

The application features a modern, colorful, and attractive UI with:
- Gradient backgrounds and smooth transitions
- Interactive cards and components
- Responsive design for all devices
- Intuitive navigation
- Color-coded status indicators

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository** (or if you already have the files):
   ```bash
   cd student_performance
   ```

2. **Create and activate virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (admin account):
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Main site: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## 📁 Project Structure

```
student_performance/
├── attendance/              # Attendance tracking application
├── notes_analyzer/          # Notes summarization & analysis
├── analytics/               # Learning analytics & performance tracking
├── study_plan/              # Study task management
├── reminders_alerts/        # Reminders and alert system
├── users/                   # Authentication & user management
├── templates/               # HTML templates
├── static/css/              # CSS styling
├── manage.py
└── db.sqlite3              # Database (SQLite by default)
```

## 🔐 Authentication

Three user types supported:
1. **Student** - Access to all learning features
2. **Teacher** - Manage attendance and analytics
3. **Parent** - Monitor student progress (same view as student)

Register with college email for verification. USN field is optional for students.

## 💾 Database

Currently uses **SQLite** for development. To switch to PostgreSQL or MySQL:

Edit `student_performance/settings.py` and modify the `DATABASES` configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Install required package: `pip install psycopg2-binary`

## 📤 Deploying to GitHub

1. **Initialize git repository** (if not already done):
   ```bash
   git init
   ```

2. **Add all files**:
   ```bash
   git add .
   ```

3. **Create initial commit**:
   ```bash
   git commit -m "Initial commit: Student Performance Predictor"
   ```

4. **Add remote repository**:
   ```bash
   git remote add origin https://github.com/your-username/student-performance-predictor.git
   ```

5. **Push to GitHub**:
   ```bash
   git branch -M main
   git push -u origin main
   ```

## 🛠️ Production Deployment

Before deploying to production:

1. Change `DEBUG = False` in `settings.py`
2. Set `SECRET_KEY` to a strong, unique value
3. Configure `ALLOWED_HOSTS`
4. Switch to a production database (PostgreSQL recommended)
5. Use a production WSGI server (Gunicorn, uWSGI, etc.)
6. Set up SSL/TLS certificates
7. Configure static and media file serving

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn student_performance.wsgi:application --bind 0.0.0.0:8000
```

## 🔮 Future Enhancements

- Integrate OpenAI/Hugging Face for advanced AI note summarization
- Real-time notifications via email or SMS
- Advanced analytics with data visualization (Charts, graphs)
- Mobile app version
- VTU question paper integration for exam preparation
- Predictive models for student success
- Integration with LMS platforms
- Parent-teacher communication portal
- Student recommendation system

## 📊 API Endpoints

Main URLs:
- `/register/` - User registration
- `/login/` - User login
- `/dashboard/` - Main dashboard
- `/attendance/` - Attendance tracking
- `/notes/` - Notes management
- `/analytics/` - Learning analytics
- `/study-plan/` - Study tasks
- `/reminders/` - Reminders & alerts

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit pull requests.

## 📝 License

This project is open source and available under the MIT License.

## 💬 Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the development team.

## 👨‍💻 Developed By

Student Performance Predictor Team

---

**Made with ❤️ for academic excellence**