# Wazzaf — Job Board Platform

> ⚠️ This is a personal learning sandbox, not a production project. 
> Used for experimenting with backend development and web security 
> testing including file upload bypass, access control, and 
> vulnerability research.
> 
A Django-based job board platform for managing job listings, employer/candidate interactions, and user account management.

## 🛠 Tech Stack

- **Framework:** Django
- **Database:** PostgreSQL
- **Authentication:** Django Built-in Auth & Signals
- **Forms:** ModelForms

---

## 🔗 URL Structure

### Accounts
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/accounts/signup/` | Register a new user |
| GET | `/accounts/profile/` | View user profile |
| GET/POST | `/accounts/profile/edit/` | Edit user profile |

### Jobs
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/job/` | List all jobs |
| GET/POST | `/job/add` | Post a new job |
| GET | `/job/<slug>/` | Job detail page |

---

## ✨ Key Features

- Job listings with slug support and pagination
- CV and cover letter file uploads
- Auto profile creation via Django Signals
- Custom SignUp extending UserCreationForm
- Clean modular architecture

---

## 🚀 Installation

```bash
git clone https://github.com/Migoo0-ee/wazzaf
cd wazzaf
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 👤 Developer

**Abdallah Mohamed (Migo)** — Backend Developer & Security Researcher

[GitHub](https://github.com/Migoo0-ee)
