#!/usr/bin/env python
import os
import sys
import django

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.core.management import execute_from_command_line
from django.contrib.auth.models import User
from forum.models import Category, Discussion, UserProfile

def main():
    print("Running migrations...")
    execute_from_command_line(['manage.py', 'makemigrations'])
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Creating sample data...")
    
    # Create categories
    categories = [
        ('General Health', 'General health discussions and questions'),
        ('Mental Health', 'Mental health support and discussions'),
        ('Fitness & Exercise', 'Fitness tips, workout routines, and exercise advice'),
        ('Nutrition', 'Nutrition advice, meal planning, and dietary discussions'),
        ('Sleep Health', 'Sleep disorders, sleep hygiene, and rest-related topics')
    ]
    
    for name, description in categories:
        category, created = Category.objects.get_or_create(
            name=name,
            defaults={'description': description}
        )
        print(f"{'Created' if created else 'Found'} category: {name}")
    
    # Create test user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User'
        }
    )
    
    if created:
        user.set_password('testpass123')
        user.save()
        UserProfile.objects.create(user=user)
        print("Created test user: testuser")
    else:
        print("Test user already exists")
    
    print(f"\nSetup complete!")
    print(f"Categories: {Category.objects.count()}")
    print(f"Users: {User.objects.count()}")

if __name__ == '__main__':
    main()
