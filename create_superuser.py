"""
Script to create a Django superuser non-interactively
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cricket_platform.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Default credentials - CHANGE THESE!
username = 'admin'
email = 'admin@cricketplatform.com'
password = 'admin123'

# Check if user already exists
if User.objects.filter(username=username).exists():
    print(f"User '{username}' already exists!")
    user = User.objects.get(username=username)
    user.set_password(password)
    user.save()
    print(f"Password updated for user '{username}'")
else:
    # Create new superuser
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' created successfully!")

print(f"\nLogin credentials:")
print(f"Username: {username}")
print(f"Password: {password}")
print(f"\nAccess admin at: http://127.0.0.1:8000/admin/")
print(f"Access main app at: http://127.0.0.1:8000/")

