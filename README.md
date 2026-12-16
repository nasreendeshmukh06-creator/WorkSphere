# WorkSphere — Django Task Management System

WorkSphere is a web-based task management application developed using Django and Django REST Framework. It enables users to create, manage, update, and track their tasks through an authenticated web interface and REST API.

## Features

- **User Authentication:** User registration, login, and logout.
- **Task Management:** Create, view, update, and delete tasks.
- **User-Based Ownership:** Each user can access and manage only their own tasks.
- **Task Organization:** Manage task priorities, statuses, and due dates.
- **Dashboard:** Dedicated dashboard for authenticated users.
- **REST API:** API endpoints for task creation, retrieval, updating, and deletion.
- **API Authentication:** Protected API endpoints accessible to authenticated users.
- **API Testing:** Automated tests covering API operations, authentication, and ownership restrictions.
- **Frontend Interface:** Built using HTML, CSS, and JavaScript.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| Django REST Framework | REST API development |
| SQLite | Relational database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

## Project Structure

```text
WorkSphere/
├── config/
├── workspace/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## REST API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | Retrieve authenticated user's tasks |
| POST | `/api/tasks/` | Create a new task |
| GET | `/api/tasks/<task_id>/` | Retrieve a specific task |
| PUT | `/api/tasks/<task_id>/` | Replace a task |
| PATCH | `/api/tasks/<task_id>/` | Partially update a task |
| DELETE | `/api/tasks/<task_id>/` | Delete a task |

All API endpoints require authentication. Users can only access and modify their own tasks.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nasreendeshmukh06-creator/WorkSphere.git
cd WorkSphere
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory:

```env
SECRET_KEY=your_django_secret_key
```

Use a secure Django secret key. Never upload your `.env` file to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account (optional)

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Running Tests

Run the automated test suite using:

```bash
python manage.py test
```

The test suite covers API operations, authentication, and user-based task ownership restrictions.

## Key Learning Outcomes

- Understanding Django project and application architecture.
- Designing database models and relationships.
- Performing database operations using Django ORM.
- Implementing function-based and class-based views.
- Handling HTTP requests and responses.
- Implementing authentication and authorization.
- Developing REST APIs using Django REST Framework.
- Working with serializers and HTTP methods.
- Writing automated API tests.
- Integrating frontend templates, CSS, and JavaScript.

## Future Improvements

- Deployment to a production hosting environment.
- Advanced task filtering and search.
- Enhanced dashboard analytics.
- Additional API capabilities.

---

**Project:** WorkSphere  
**Framework:** Django  
**Language:** Python