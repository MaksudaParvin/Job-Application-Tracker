# Job Application Tracker

A web-based Job Application Tracker built with **Django** and **Bootstrap 5**. This application helps users organize and manage their job applications by tracking application status, interview schedules, offers, and more.

---

## Features

- Dashboard with application statistics
  - Total Applications
  - Applied
  - Interview
  - Offer
  - Accepted
  - Rejected
- Add a new job application
- View all job applications
- Update existing applications
- Delete applications
- View application details
- Form validation using Django ModelForm
- Success messages after Create, Update, and Delete
- Custom Middleware for request logging
- Responsive UI using Bootstrap 5
- SQLite database

---

## Technologies Used

- Python 3.13.1
- Django
- Bootstrap 5
- HTML5
- CSS3
- SQLite3

---

## Project Structure

```
Job_Tracker/
│
├── job_tracker/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── jobs/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── middleware.py
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── templates/
│   ├── base.html
│   ├── navbar.html
│   ├── footer.html
│   └── home.html
│
├── static/
│   └── css/
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Job-Application-Tracker.git
```

### Navigate to the project folder

```bash
cd Job-Application-Tracker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install django
```

### Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Run the Server

```bash
python manage.py runserver
```

Open your browser:

```
http://127.0.0.1:8000/
```

---

## Dashboard

The dashboard displays:

- Total Applications
- Applied
- Interview
- Offer
- Accepted
- Rejected

---

## CRUD Operations

The application supports full CRUD functionality:

- Create Job Application
- Read/View Applications
- Update Application
- Delete Application

---

## Model Fields

Each Job Application contains:

- Company Name
- Position
- Job Location
- Salary
- Status
- Application Date
- Deadline
- Notes
- Created At
- Updated At

---

## Form Validation

The application validates:

- Company Name is required
- Position is required
- Salary cannot be negative
- Deadline cannot be earlier than Application Date
- Notes have a maximum length

---

## Custom Middleware

A custom middleware logs every request including:

- Current Date & Time
- HTTP Method
- Requested URL

Example:

```
----------------------------------------
Time : 2026-07-25 08:45 PM
Method : GET
Path : /jobs/
----------------------------------------
```

---

## Screenshots

### Dashboard

(Add Dashboard Screenshot Here)

### Job List

(Add Job List Screenshot Here)

### Add Application

(Add Add Application Screenshot Here)

---

## Author

**Maksuda Parvin**

Department of Computer Science and Engineering (CSE)

Bangladesh University of Business and Technology (BUBT)

---

## License

This project is developed for educational purposes.