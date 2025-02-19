# Task Management System

A web-based Task Management System built with Django that allows users to manage their tasks efficiently.

## Features

- User Registration and Authentication
- Task Creation and Management
- Priority Levels (High, Medium, Low)
- Task Status Tracking (Progress, Pending, Completed)
- Responsive Dashboard Interface

## Setup Instructions

1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate the virtual environment:
   ```
   # Windows
   .\venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Configure MySQL database in settings.py

5. Run migrations:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Create superuser:
   ```
   python manage.py createsuperuser
   ```

7. Run the development server:
   ```
   python manage.py runserver
   ```

## Project Structure

- `task_management/` - Main project directory
- `tasks/` - Task management application
- `templates/` - HTML templates
- `static/` - Static files (CSS, JS, images)
