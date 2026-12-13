# Notebook – Cyber Security Base Project 1

Notebook is a small Django application. Users can log in, create private notes, publish notes on a shared board and delete their own notes.

This is a security course project based on the Cyber Security Base course exercises. It is intended for local testing only. Do not deploy it publicly or enter real personal information or passwords.

## Requirements

- Python 3.14 (tested with Python 3.14.4)
- Git, or a downloaded copy of the repository
- Dependencies listed in `requirements.txt`

SQLite is included with Python; no separate database server is needed.

## Installation

Clone the repository and enter its directory:

```sh
git clone https://github.com/vilho4/csb-project-1.git
cd csb-project-1
```

### Linux and macOS

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For the remaining commands on Windows, use `.\.venv\Scripts\python.exe` instead of `python` if the virtual environment is not activated.

## Database and test users

```sh
python manage.py migrate
python manage.py shell
```

In the Django shell, create two ordinary local test users:

```python
from django.contrib.auth.models import User
from getpass import getpass
User.objects.create_user(username='alice', password=getpass('Alice test password: '))
User.objects.create_user(username='bob', password=getpass('Bob test password: '))
exit()
```

Use disposable test passwords. For the password hashing comparison, use the same test password for both users. These commands are intended for a fresh database.

## Running the application

```sh
python manage.py check
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser and log in with a test user. Stop the server with Ctrl+C.

## OWASP Top 10 (2021)

1. Broken Access Control
2. Cryptographic Failures
3. Injection
4. Identification and Authentication Failures
5. Security Logging and Monitoring Failures

The source code contains comments identifying the flaws and their fixes. The `screenshots/` directory contains before and after screenshots.

## References

- Cyber Security Base course exercises: Notebook, Hello Web with Database, Simple Banking and XSS.
- OWASP Top 10 (2021): https://owasp.org/Top10/2021/
