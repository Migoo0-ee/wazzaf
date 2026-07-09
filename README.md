# Job Board Platform

This project is a comprehensive Job Board platform built with Django, designed to manage job listings, employer/candidate interactions, and user account management.

## 🛠 Tech Stack

* **Framework**: Django[cite: 7, 13]
* **Database**: PostgreSQL[cite: 4, 11]
* **Authentication**: Django Built-in Authentication & Signals[cite: 11, 13]
* **Forms**: ModelForms for data handling[cite: 3, 10]

---

##  Project Structure

### 1. Job Module
* **Models (`models.py`)**: Manages `Job` listings (with slug support), `Category` classification, and `Apply` submissions.
* **Views (`views.py`)**: Handles job listing pagination, job detail display, application processing, and new job creation[cite: 7].
* **Forms (`form.py`)**: Manages user input for job applications and job postings[cite: 3].
* **URLs (`urls.py`)**: Routes for job browsing, detail pages, and adding new jobs[cite: 6].

### 2. Accounts Module
* **Models (`models_2.py`)**: Handles `Profile` management, linked via `OneToOneField` to the User model, and `City` data[cite: 11].
* **Authentication**: Automatic `Profile` creation using `post_save` signals upon user registration[cite: 11].
* **Views (`views_2.py`)**: Manages signup logic, profile viewing, and editing[cite: 13].
* **Forms (`forms.py`)**: Custom `SignUpForm` extending Django's `UserCreationForm`[cite: 10].

---

##  Key Features

* **Job Management**: Employers can post jobs, and candidates can apply to them with CV and cover letter uploads[cite: 4, 7].
* **User Profiles**: Every user has an automated profile linked to their city and contact information[cite: 11].
* **Clean Architecture**: Utilizes Django's modular structure to separate account logic from job posting logic[cite: 6, 12].

---

##  Installation & Usage

1. **Environment Setup**: Install dependencies within a virtual environment.
2. **Database Migration**: Apply migrations to initialize the database schema:
   ```bash
   python manage.py makemigrations
   python manage.py migrate


Developer NotesFile Uploads:
 - The project uses ImageField and FileField for profile images, job images, and CVs; ensure your MEDIA_ROOT and MEDIA_URL are configured in settings.py[cite: 4, 11]
 - Slugging: Job titles are automatically converted to slugs using slugify during the save process[cite: 4].
 - Scalability: The structure is ready for REST API implementation via serializers.py in both modules when needed.  
