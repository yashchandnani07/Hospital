#!/usr/bin/env python
"""Script to create an admin user for the Hospital Management System application."""
import os
import sys
import django
from django.contrib.auth.hashers import make_password

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SE_project.settings')
django.setup()

# Import the custom models after Django setup
from HospitalManagementSystem.models import Admin

# Create admin user
admin_username = 'admin'
admin_name = 'Admin User'
admin_email = 'admin@example.com'
admin_password = 'admin123'

# Check if admin already exists
if not Admin.objects.filter(username=admin_username).exists():
    # Create new admin with hashed password
    new_admin = Admin(
        username=admin_username,
        name=admin_name,
        email=admin_email
    )
    new_admin.password = make_password(admin_password)  # Hash the password
    new_admin.save()
    print(f'Admin user {admin_username} created successfully!')
    print(f'Username: {admin_username}')
    print(f'Email: {admin_email}')
    print(f'Password: {admin_password}')
else:
    print(f'Admin user {admin_username} already exists!')
    # Update the existing admin's password just in case
    existing_admin = Admin.objects.get(username=admin_username)
    existing_admin.password = make_password(admin_password)
    existing_admin.save()
    print(f'Admin user {admin_username} password updated successfully!')