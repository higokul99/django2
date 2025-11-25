# CricketAnalystPro

CricketAnalystPro is a comprehensive web application for analyzing cricket player performance. It allows players to manage their profiles and performance data, club owners to manage their clubs and approve player requests, and organizers to manage tournaments and verify match data.

## Features

*   **Custom User Model:** A flexible user model that supports different user types (Player, Club Owner, Organiser, Admin).
*   **Role-Based Access Control:** A robust permission system that restricts access to views and actions based on the user's role.
*   **Player-Club Workflow:** A complete workflow for players to join clubs and for club owners to approve their requests.
*   **Performance Verification Workflow:** A multi-step workflow for players to submit their performance data, for club owners to approve it, and for organizers to verify it.
*   **REST API:** A modern REST API built with Django REST Framework that provides a flexible and powerful way to interact with the application's data.
*   **Customizable Django Admin:** A customized Django admin that provides a user-friendly interface for managing the application's data.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```
2.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Create a `.env` file:**
    ```bash
    cp .env.example .env
    ```
5.  **Run the migrations:**
    ```bash
    python manage.py migrate
    ```
6.  **Create a superuser:**
    ```bash
    python manage.py createsuperuser
    ```
7.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

## User Roles

*   **Player:** Can manage their profile, submit performance data, and join clubs.
*   **Club Owner:** Can manage their club, approve player requests, and approve player performance data.
*   **Organiser:** Can manage tournaments, verify match data, and finalize player performance data.
*   **Admin:** Has full administrative access to the application.
