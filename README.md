# Integrated College Management System (ERP)

## Project Overview

The **Integrated College Management System** is a comprehensive web-based ERP solution designed to digitize and automate the academic and administrative lifecycle of an educational institution. 

Built using the **Django Framework**, this system bridges the communication gap between the three key stakeholders: **Administrators (HODs)**, **Faculty (Staff)**, and **Students**. It features a robust **Role-Based Access Control (RBAC)** system powered by custom middleware to ensure data security and role-specific views.

## Key Features

### Security & Architecture
* **Role-Based Access Control (RBAC):** Implemented custom Django Middleware to automatically route authenticated users (Admin, Staff, Student) to their respective dashboards.
* **Secure Authentication:** Utilizes Django's built-in auth system with hashed passwords and session management.

### Admin (HOD) Module
* **Digital Onboarding:** Add and manage Staff and Students with profile pictures and details.
* **Academic Configuration:** Manage Courses, Subjects, and Academic Sessions.
* **Faculty Management:** Assign subjects to specific staff members.
* **Leave Management:** Review and approve/reject leave applications from Staff and Students.
* **Notifications:** Send direct alerts to Staff or Students.

### Staff (Faculty) Module
* **Attendance System:** Take and update daily attendance for assigned subjects.
* **Result Management:** Upload and edit student exam scores.
* **Library Management:** Manage book inventory and track issued books.
* **Leave Application:** Apply for leave status updates.

### Student Module
* **Performance Tracking:** View attendance percentages and exam results in real-time.
* **Digital Library:** Browse available books.
* **Feedback System:** Send feedback directly to administration.
* **Leave Portal:** Apply for leave and track status.

## Tech Stack

* **Backend:** Python, Django Web Framework
* **Frontend:** HTML5, CSS3, Bootstrap, JavaScript (jQuery for AJAX requests)
* **Database:** SQLite (Development) / MySQL (Production ready)
* **Tools:** VS Code, Git

## Outcomes

| **Login & Security** | **Administrative Control** |
| :---: | :---: |
| ![Login Page](Outcome/Login_Dashboard.jpeg) | ![Admin Dashboard](Outcome/Administrative_Dashboard.jpeg) |
| **Secure Login Interface** | **Admin Dashboard (HOD View)** |

<br>

| **Faculty Management** | **Student Portal** |
| :---: | :---: |
| ![Staff Panel](Outcome/Staff_Panel.jpeg) | ![Student Homepage](Outcome/Student_Homepage.jpeg) |
| **Staff Panel (Attendance & Results)** | **Student Dashboard (Performance Tracking)** |