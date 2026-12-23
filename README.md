# LearnHub Ã¢â‚¬â€œ Learning Management System

LearnHub is a Django-based Learning Management System (LMS) that allows students to enroll in courses, instructors to manage courses and learning materials, and administrators to manage the platform.

## Features

- User registration and authentication
- Role-based access control
- Student, Instructor, and Admin dashboards
- Course creation, editing, deletion, and publishing
- Student course enrollment
- Enrollment management
- Learning material management
- Custom Django permissions
- Request logging middleware
- Automated tests

## User Roles

| Role | Responsibilities |
|---|---|
| Admin | Manage users, courses, and enrollments |
| Instructor | Create and manage their courses and materials |
| Student | Browse courses, enroll, and access learning materials |

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML
- CSS
- Bootstrap
- python-dotenv

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd LearnHub
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=learnhub
DB_USER=postgres
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Replace the example values with your own local configuration. Never commit your `.env` file.

### 5. Create the PostgreSQL database

Create a PostgreSQL database named `learnhub` and ensure your database credentials match the `.env` configuration.

### 6. Apply migrations

```powershell
python manage.py migrate
```

### 7. Create a superuser

```powershell
python manage.py createsuperuser
```

### 8. Set up role groups

```powershell
python manage.py create_groups
```

### 9. Run the development server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Running Tests

Run the automated test suite:

```powershell
python manage.py test
```

The project currently includes 30 automated tests covering its main applications and functionality.

## Project Structure

```text
LearnHub/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ accounts/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ config/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ courses/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ dashboard/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ enrollments/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ materials/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ static/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ templates/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ manage.py
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ requirements.txt
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ .gitignore
Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ README.md
```

## Security

- Sensitive configuration is stored in environment variables.
- `.env` and the local database are excluded from Git.
- Role-based permissions protect restricted functionality.
- Authentication is required for protected operations.

## Project Status

The project is developed as a local Django application using PostgreSQL. It includes automated tests for core functionality.
