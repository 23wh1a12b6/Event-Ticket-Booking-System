# PROMPTS.md

Raw AI conversation logs with ChatGPT. GitHub Copilot was used only for functionality verification.

---

## Session 1 — Architecture & Planning

**Prompt**: Plan the architecture for an Event Ticket Booking System using FastAPI, React, Vite, Tailwind CSS, SQLite, SQLAlchemy, JWT authentication, and Pytest. Provide the technology stack, system architecture, backend and frontend folder structures, database design, API endpoints, authentication flow, ticket booking workflow, testing strategy, and implementation plan.

**Response**: ChatGPT provided the architecture plan, technology stack details, system architecture, backend and frontend folder structures, database tables and relationships, API specifications, authentication flow, booking workflow, testing strategy, and implementation roadmap.

---

## Session 2 — Project Scaffold

**Prompt**: Provide the terminal commands and instructions to create the backend and frontend project structure according to the architecture plan. Explain the required dependencies, configuration files, environment variables, and database setup.

**Response**: ChatGPT provided the project directory structure, terminal commands, dependency installation instructions, configuration guidance, SQLite setup, and instructions for running the FastAPI backend and React frontend.

---

## Session 3 — Authentication & Security Foundation (Implementation)

Implement the complete authentication and security functionality.

* Implement user model and validation schemas.
* Implement password hashing and secure password verification.
* Implement JWT-based authentication and token handling.
* Implement authentication dependencies for protected routes.
* Implement user registration and login APIs.
* Add user and admin role-based access.
* Add proper authentication error handling and validation.
* Provide unit and integration test code for authentication flows.
* Follow the existing project structure and coding practices.
* Do not implement event management, booking, frontend, or unrelated features in this stage.

**Response**: ChatGPT provided the implementation code for user models, validation schemas, password hashing, JWT token handling, authentication dependencies, registration and login APIs, role-based authorization, error handling, and authentication tests. It also explained the implementation and helped troubleshoot authentication-related errors.

---

## Session 4 — Event Management & Persistent Database (Implementation)

Implement event management functionality with persistent SQLite database storage.

* Implement event models and validation schemas.
* Configure SQLAlchemy database connectivity.
* Implement event creation, retrieval, updating, and deletion.
* Restrict event management operations to administrators.
* Implement seat management for events.
* Implement event search and filtering by name, category, venue, date, and price.
* Create the required API endpoints.
* Add database persistence.
* Provide unit and integration test code.
* Follow the existing project architecture.

**Response**: ChatGPT provided the implementation code for SQLAlchemy models, database configuration, event schemas, CRUD APIs, admin authorization, seat management, event search and filtering, and related tests. It also provided explanations and debugging guidance for database and API issues.

---

## Session 5 — Ticket Booking & Cancellation (Implementation)

Implement the complete ticket booking and cancellation functionality.

* Implement booking models and validation schemas.
* Implement ticket booking for authenticated users.
* Validate event availability and requested seats.
* Store booking information in SQLite.
* Implement booking history.
* Implement booking cancellation.
* Restore available seats after successful cancellation.
* Prevent users from cancelling bookings belonging to other users.
* Prevent repeated cancellation.
* Add unit and integration test code.
* Follow the existing project architecture.

**Response**: ChatGPT provided the implementation code for booking models, validation schemas, booking APIs, seat availability validation, booking history, cancellation functionality, ownership verification, seat restoration, and related tests. It also explained the booking workflow and helped troubleshoot implementation and test failures.

---

## Session 6 — Frontend Development & Backend Integration

Build and integrate the frontend for the Event Ticket Booking System using React, Vite, and Tailwind CSS.

* Implement login and registration pages.
* Integrate JWT-based authentication.
* Build the event dashboard.
* Implement event search and filtering.
* Implement the ticket booking interface.
* Create the My Bookings page.
* Implement booking cancellation.
* Build admin functionality for event creation, editing, deletion, and seat management.
* Integrate frontend components with FastAPI APIs.
* Add loading states, error handling, and success notifications.
* Implement role-based navigation and protected pages.
* Ensure the frontend production build works correctly.

**Implementation summary**: ChatGPT provided the implementation code for React components, authentication pages, JWT handling, event dashboard, search and filtering, booking interface, booking history, cancellation functionality, admin dashboard, and backend API integration. It also provided explanations and troubleshooting guidance during frontend integration.


---

## Session 7 — Testing & Verification

Verify the completed Event Ticket Booking System.

### Backend Testing

* Run the complete Pytest test suite.
* Verify user registration and login.
* Check JWT authentication and protected routes.
* Test event creation, updating, and deletion.
* Verify event search and filtering.
* Test ticket booking and cancellation.
* Verify booking ownership and seat restoration.
* Check SQLite database persistence.
* Identify and troubleshoot test failures.

### Frontend Verification

* Verify login and registration.
* Check event listing, search, and filters.
* Verify ticket booking and cancellation.
* Check admin event management.
* Run the frontend production build.
* Check for frontend errors.

### Rules

* Do not generate or modify implementation code.
* Do not generate additional test cases.
* Focus only on testing and verification.
* Do not fabricate test results.

**Response**: ChatGPT provided testing commands, verification guidance, and explanations for identifying and troubleshooting errors. The reported verification results were 80 passing backend tests and a successful frontend production build. GitHub Copilot was used only for functionality verification, not code generation or test generation.



---
