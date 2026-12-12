# Event Ticket Booking System

## Project Overview

The Event Ticket Booking System is a full-stack web application that allows users to explore upcoming events, book tickets, and manage their bookings. Administrators can create, update, and delete events, as well as manage available seats.
## Key Features

### User Features
- User registration and login.
- Secure JWT-based authentication.
- Browse upcoming events.
- Search events by name, venue, and category.
- Filter events by date range and ticket price.
- Book multiple tickets.
- View personal booking history.
- Cancel eligible bookings.

### Admin Features
- Create new events.
- Update existing events.
- Delete events.
- Add seats to existing events.
- Manage event information.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, HTML5, CSS3 |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Prerequisites

Make sure the following are installed:

- Python 3.11+
- Node.js and npm
- Git

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd event-ticket-booking-system
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend

python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file from the example:

```powershell
Copy-Item .env.example .env
```

Configure your SECRET_KEY in the `.env` file.

Start the backend server:

```bash
uvicorn app.main:app --reload
```

Backend URL: http://localhost:8000

API Documentation: http://localhost:8000/docs

The SQLite database is created automatically when the application starts.

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend

npm install

npm run dev
```

Frontend URL: http://localhost:5173

### 4. Run Tests

From the project root:

```bash
cd backend

python -m pytest tests/ -v
```

## Application Screenshots

### Login
![Login](screenshots/login.png)

### Registration
![Registration](screenshots/Register.png)

### Events Dashboard
![Events Dashboard](screenshots/events-dashboard.png)

### Search and Filters
![Search and Filters](screenshots/search_filters.png)

### Ticket Booking
![Ticket Booking](screenshots/booking.png)

### My Bookings
![My Bookings](screenshots/my_bookings.png)

### Admin - Add Events
![Admin Add Events](screenshots/admin_add_events.png)

### Admin - Edit Events
![Admin Edit Events](screenshots/admin_edit_events.png)

## Test Report

- Total tests passed: 80
- Test status: All tests passed successfully.
- Testing framework: Pytest

## My AI Usage

### AI Tool Used
- ChatGPT

### How I Used AI
- Discussed the project requirements and planned the application structure.
- Used AI assistance to understand backend API development with FastAPI.
- Received guidance on authentication, database operations, and business logic.
- Used AI assistance to identify bugs and resolve implementation issues.
- Discussed and improved backend test cases using Pytest.
- Received guidance on React components, frontend integration, and UI improvements.
- Used AI assistance to prepare project documentation and README content.

### Reflection
AI helped me understand unfamiliar concepts, troubleshoot errors, and work through implementation challenges more efficiently. I reviewed the suggestions, applied changes to my project, and tested the functionality locally. This process improved my understanding of full-stack development and debugging.
