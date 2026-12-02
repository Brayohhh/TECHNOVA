# TECHNOVA
### Tech & Digital Innovation Society

**Building the Future Through Technology.**

TECHNOVA is a web-based society management platform designed to connect technology enthusiasts, promote digital innovation, showcase student projects, and coordinate technology-related events.

The platform provides a centralized space for members to interact, discover opportunities, participate in activities, and contribute to technological innovation.

---

## Project Objectives

- Promote technology and digital innovation.
- Connect students interested in technology.
- Manage society membership.
- Publish and manage upcoming events.
- Showcase student projects and innovations.
- Provide a communication channel between members and administrators.

## Key Features

- **Home:** Professional landing page introducing TECHNOVA.
- **Membership:** Member registration and account management.
- **Member Portal:** Personalized member dashboard.
- **Events:** Publish and manage society events.
- **Projects:** Showcase technology projects and innovations.
- **Contact:** Allow visitors to communicate with the society.
- **Administration:** Django-powered administrative management.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive interface |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Git & GitHub | Version control |

## Project Structure

```text
TECHNOVA/
├── config/
├── core/
├── members/
├── events/
├── projects/
├── contact/
├── templates/
├── static/
├── media/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TECHNOVA
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser:

`http://127.0.0.1:8000/`

Access the Django administration panel:

`http://127.0.0.1:8000/admin/`

## Screenshots

Screenshots of the TECHNOVA platform will be added here.

## Project Purpose

TECHNOVA was developed as a university group project to demonstrate practical web development, database management, responsive web design, and software development collaboration.

## Contributors

Developed by the TECHNOVA project team.

## License

This project is developed for educational and academic purposes.
:::