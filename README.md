# 🏏 Cricket Event Organizer Platform

A lightweight, efficient web application to manage cricket tournaments with streamlined workflows for admins and viewers.

## Features

- 🏏 **Team Management:** Simple forms for team entries and player rosters
- 📅 **Fixture Planning:** Auto-generate fixtures with basic CRUD operations
- 📊 **Match Result Logging:** Quick entry forms for scores and outcomes
- 🔐 **Role-Specific Dashboards:**
  - **Admin:** Manage teams, fixtures, results, and oversee tournament progress
  - **Viewer:** Access live points table, match viewer, and historical data
- ⚡ **Live Points Table:** Dynamic updates after each match
- 📺 **Match Viewer:** Real-time and past match details in a clean interface

## Tech Stack

- **Backend:** Django 4.2+
- **Frontend:** HTML, CSS (minimal, responsive design)
- **Database:** PostgreSQL

## Installation

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd lumos
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure PostgreSQL database:**
   - Create a PostgreSQL database named `cricket_platform`
   - Update database credentials in `cricket_platform/settings.py` if needed:
     ```python
     DATABASES = {
         'default': {
             'ENGINE': 'django.db.backends.postgresql',
             'NAME': 'cricket_platform',
             'USER': 'postgres',
             'PASSWORD': 'postgres',
             'HOST': 'localhost',
             'PORT': '5432',
         }
     }
     ```

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (admin account):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files:**
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

9. **Access the application:**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
lumos/
├── cricket_platform/          # Main Django project
│   ├── settings.py            # Project settings
│   ├── urls.py                # Root URL configuration
│   └── wsgi.py                # WSGI configuration
├── teams/                     # Teams app
│   ├── models.py              # Team and Player models
│   ├── views.py               # Team management views
│   ├── forms.py               # Team and Player forms
│   └── urls.py                # Team URLs
├── fixtures/                  # Fixtures app
│   ├── models.py              # Fixture model
│   ├── views.py               # Fixture management views
│   └── urls.py                # Fixture URLs
├── matches/                   # Matches app
│   ├── models.py              # Match and PointsTable models
│   ├── views.py               # Match management views
│   └── urls.py                # Match URLs
├── dashboard/                 # Dashboard app
│   ├── views.py               # Dashboard views
│   └── urls.py                # Dashboard URLs
├── templates/                 # HTML templates
│   ├── base.html              # Base template
│   ├── dashboard/             # Dashboard templates
│   ├── teams/                 # Team templates
│   ├── fixtures/              # Fixture templates
│   └── matches/               # Match templates
├── static/                    # Static files
│   └── css/                   # CSS stylesheets
│       └── style.css          # Main stylesheet
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Usage Guide

### Admin Features

1. **Team Management:**
   - Create, edit, and delete teams
   - Add players to teams with roles (Batsman, Bowler, All-Rounder, Wicket-Keeper)
   - View team rosters

2. **Fixture Management:**
   - Create individual fixtures
   - Auto-generate fixtures for all teams (round-robin)
   - Edit fixture details (date, venue, status)
   - Delete fixtures

3. **Match Results:**
   - Log match results with scores, wickets, and overs
   - Update match results
   - Delete match results (automatically recalculates points table)

4. **Points Table:**
   - Automatically updated after each match
   - Points system: Win = 2, Tie/No Result = 1, Loss = 0
   - Net Run Rate calculation

### Viewer Features

1. **View Teams:** Browse all registered teams and players
2. **View Fixtures:** See upcoming and completed fixtures
3. **Match Viewer:** Browse all match results with filtering
4. **Points Table:** View live tournament standings
5. **Dashboard:** Overview of tournament statistics

## Database Models

### Team
- name, short_name, logo, created_at

### Player
- name, team (ForeignKey), role, jersey_number, created_at

### Fixture
- team1, team2, match_date, venue, status, created_at, updated_at

### Match
- fixture (OneToOne), team1_score, team1_wickets, team1_overs, team2_score, team2_wickets, team2_overs, result, man_of_the_match, notes

### PointsTable
- team (OneToOne), matches_played, matches_won, matches_lost, matches_tied, matches_no_result, points, net_run_rate

## Development Notes

- The application uses Django's built-in authentication system
- Admin users have full CRUD access to all models
- Regular users (viewers) have read-only access
- Points table is automatically updated when match results are saved
- Responsive design works on mobile and desktop devices
- PostgreSQL indexes are configured for optimal query performance

## Security Notes

- Change `SECRET_KEY` in `settings.py` for production
- Set `DEBUG = False` for production
- Configure `ALLOWED_HOSTS` for production
- Use environment variables for sensitive data (database credentials, secret key)

## License

This project is open source and available for use.

## Support

For issues or questions, please create an issue in the repository.

