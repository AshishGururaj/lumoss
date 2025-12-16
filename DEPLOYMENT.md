# Deployment Guide

This guide explains how to deploy the Cricket Event Organizer Platform to Railway, Heroku, or similar platforms.

## Files Created for Deployment

- `Dockerfile` - Docker configuration for reliable builds (recommended)
- `start.sh` - Startup script that collects static files, runs migrations, and starts the server
- `Procfile` - Process file for Heroku/Railway
- `railway.json` - Railway-specific configuration (uses Dockerfile)
- `railway.toml` - Alternative Railway configuration
- `nixpacks.toml` - Nixpacks build configuration (fallback)
- `runtime.txt` - Python version specification
- `.dockerignore` - Files to exclude from Docker builds

## Environment Variables

Set these environment variables in your deployment platform:

### Required
- `SECRET_KEY` - Django secret key (generate a strong random string)
- `DEBUG` - Set to `False` for production
- `ALLOWED_HOSTS` - Comma-separated list of allowed hosts (e.g., `yourdomain.com,www.yourdomain.com`)

### Database (if not using DATABASE_URL)
- `DB_HOST` - PostgreSQL host
- `DB_NAME` - Database name
- `DB_USER` - Database user
- `DB_PASSWORD` - Database password
- `DB_PORT` - Database port (usually 5432)

### Alternative: DATABASE_URL
- `DATABASE_URL` - Full PostgreSQL connection string (Railway/Heroku style)

## Railway Deployment

1. Connect your GitHub repository to Railway
2. Railway will automatically detect the project (it will use the Dockerfile)
3. Add a PostgreSQL service
4. Set environment variables:
   - `SECRET_KEY` (generate one)
   - `DEBUG=False`
   - `ALLOWED_HOSTS=your-railway-domain.railway.app`
5. Railway will automatically use the PostgreSQL `DATABASE_URL`

**Note:** The project now uses a Dockerfile for more reliable builds. If Railway still tries to use Nixpacks, you can:
- Force Dockerfile usage by setting the builder in Railway settings
- Or ensure `railway.json` is present (it's configured to use Dockerfile)

## Heroku Deployment

1. Install Heroku CLI
2. Create a Heroku app: `heroku create your-app-name`
3. Add PostgreSQL: `heroku addons:create heroku-postgresql:hobby-dev`
4. Set environment variables:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```
5. Deploy: `git push heroku main`
6. Run migrations: `heroku run python manage.py migrate`
7. Create superuser: `heroku run python manage.py createsuperuser`

## Local Production Testing

To test the production setup locally:

```bash
# Set environment variables
export SECRET_KEY=your-secret-key
export DEBUG=False
export ALLOWED_HOSTS=localhost,127.0.0.1

# If using PostgreSQL locally
export DB_HOST=localhost
export DB_NAME=cricket_platform
export DB_USER=postgres
export DB_PASSWORD=postgres
export DB_PORT=5432

# Or use DATABASE_URL
export DATABASE_URL=postgresql://user:password@localhost:5432/cricket_platform

# Run
sh start.sh
```

## Generating SECRET_KEY

Generate a secure secret key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or use:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Post-Deployment Steps

1. Run migrations (usually automatic, but verify):
   ```bash
   python manage.py migrate
   ```

2. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

3. Verify static files are being served correctly

4. Test all routes and functionality

## Troubleshooting

### Static files not loading
- Ensure `whitenoise` is in `requirements.txt`
- Check that `collectstatic` runs during deployment
- Verify `STATIC_ROOT` is set correctly

### Database connection errors
- Verify `DATABASE_URL` or individual DB environment variables are set
- Check database service is running
- Ensure database credentials are correct

### 500 errors
- Check `DEBUG=False` is set (don't expose debug info in production)
- Review server logs
- Verify `ALLOWED_HOSTS` includes your domain

### Port binding issues
- Railway/Heroku provide `PORT` environment variable automatically
- The `start.sh` script uses this variable
- Don't hardcode port numbers

