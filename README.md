### VishubhCRUD - Employee Management System

A premium, modern web application for managing employee data, built with Django and a custom CSS design system.

<img width="1347" height="597" alt="image" src="https://github.com/user-attachments/assets/47ba755f-5f0a-4997-8913-3837cd6a2a80" />


## 🚀 Features

### 1. Interactive Dashboard
- **Analytics**: Real-time KPI cards showing Total Employees, Average Salary, and Department counts.
- **Visualizations**: Department distribution chart powered by **Chart.js**.
- **Recent Activity**: detailed view of the latest employee additions.

### 2. Premium Design System
- **Modern UI**: Built from scratch using Vanilla CSS with a focus on typography (Inter font), spacing, and micro-interactions.
- **Responsive**: Fully responsive layout with a sticky sidebar and fluid content areas.
- **Feedback**: Integrated Toast notifications for all actions (Success/Error).

### 3. Advanced Employee Management
- **Search & Filter**: Instantly find employees by Name, Email, or Department.
- **Robust Validation**:
    - Salary range constraints (0 - 1,000,000).
    - Data integrity checks.
- **CRUD**: Intuitive Create, Read, Update, and Delete operations with confirmation modals.

## 🛠️ Technology Stack
- **Backend**: Python, Django 5.x
- **Frontend**: HTML5, Vanilla CSS (Variables/Grid/Flexbox), Chart.js
- **Database**: SQLite (Default) / MySQL Compatible

## ⚡ Quick Start

### Prerequisites
- Python 3.10+
- pip (Python Package Manager)

### Installation

1.  **Clone the Repository**
    ```bash
    git clone <repository-url>
    cd VishubhCRUD
    ```

2.  **Install Dependencies**
    ```bash
    pip install django faker
    ```

3.  **Apply Migrations**
    ```bash
    python manage.py migrate
    ```

4.  **Generate Dummy Data (Optional)**
    Populate the database with 50+ realistic employee records using our custom management command:
    ```bash
    python manage.py populate_db
    ```

5.  **Run the Server**
    ```bash
    python manage.py runserver
    ```

    Access the application at `http://127.0.0.1:8000/`.

## 📂 Project Structure

```
VishubhCRUD/
├── django_mysql_crud/      # Project Configuration
├── employees/              # Main App
│   ├── management/         # Custom Commands (populate_db)
│   ├── templates/          # HTML Templates (Base, Dashboard, Lists)
│   ├── views.py            # Business Logic & Search
│   └── ...
├── static/                 # Static Assets
│   └── css/                # Custom Design System (variables.css, styles.css)
├── db.sqlite3              # Database
└── manage.py               # Entry Point
```

## 🛡️ License
This project is open-source and available under the MIT License.
