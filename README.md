# Employee Leave & Payroll Management System

A web-based Employee Leave and Payroll Management System developed using Python and Django. The application helps organizations manage employee records, leave applications, approvals, and monthly payroll information through a centralized dashboard.

## Features

### Employee Management
- Add and manage employee records.
- View employee information.
- Search employee records.
- Delete employee records.

### Leave Management
- Apply for leave.
- View leave applications.
- Approve or reject leave requests.
- Track leave application status.

### Payroll Management
- Generate monthly payroll records.
- Calculate net salary automatically.
- Include bonuses and deductions.
- Prevent duplicate monthly payroll records.
- Mark payroll records as paid.

### Authentication & Employee Portal
- Secure login and logout functionality.
- Staff-only administrative access.
- Employee self-service portal.
- Employees can apply for leave and view their own leave and payroll records.

## Technologies Used

- **Language:** Python
- **Framework:** Django
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Tools:** Visual Studio Code, Git, GitHub

## Project Structure

```text
EmployeeManagementSystem/
│
├── config/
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

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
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
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Add your own Django secret key:

```env
DJANGO_SECRET_KEY=your_generated_secret_key
```

Never upload your `.env` file or expose your secret key publicly.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Python and Django web development.
- Database design and ORM operations.
- CRUD operations.
- User authentication and authorization.
- Form handling and input validation.
- Payroll calculations.
- Git and GitHub version control.

## Project Status

Educational project developed to demonstrate practical web development skills using Django. It is not intended for production use without further security hardening, testing, and deployment configuration.

## Author

Developed as a Python and Django web development project.
