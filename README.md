# Employee Leave & Payroll Management System

A web-based Employee Leave & Payroll Management System developed using **Python and Django**. This application provides a centralized platform to manage employee records, leave applications, approvals, and monthly payroll information.

## Key Features

### 1. Employee Management
- Add, view, search, and manage employee records.
- Maintain employee information, departments, and designations.
- Manage employee details through an administrative interface.

### 2. Leave Management
- Submit employee leave applications.
- View and track leave requests.
- Approve or reject leave applications.
- Monitor leave application statuses.

### 3. Payroll Management
- Generate monthly payroll records.
- Automatically calculate net salary.
- Include bonuses and deductions.
- Prevent duplicate monthly payroll records.
- Update payroll payment status.

### 4. Authentication & Employee Portal
- Login and logout functionality.
- Staff-only administrative access.
- Dedicated employee self-service portal.
- Employees can view their own leave and payroll records.
- Employees can submit leave applications.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap | Frontend design |
| Git & GitHub | Version control |

## Project Structure

```text
employee-leave-payroll-management/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── employees/
├── leaves/
├── payroll/
├── templates/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### Prerequisites
- Python installed
- Git installed

### 1. Clone the repository

```bash
git clone https://github.com/AnubhavThakur12/employee-leave-payroll-management.git
cd employee-leave-payroll-management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory, alongside `manage.py`.

Add:

```env
DJANGO_SECRET_KEY=your_generated_secret_key
```

Generate a secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Keep your `.env` file private. Never upload it to GitHub.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Learning Outcomes

This project provided practical experience with:

- Django application development.
- Database models and Django ORM.
- CRUD operations.
- User authentication and access control.
- Form handling and input validation.
- Payroll calculations and data management.
- Git and GitHub version control.

## Future Improvements

- Employee profile editing.
- Dashboard charts and analytics.
- Automated payroll reports.
- Improved automated testing.
- Production deployment and security hardening.

## Project Status

Developed as an educational web development project to demonstrate practical Python and Django skills. Additional testing and security configuration are required before production deployment.

## Repository

[View the project on GitHub](https://github.com/AnubhavThakur12/employee-leave-payroll-management)
