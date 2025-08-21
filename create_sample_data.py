import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth.models import User
from forum.models import Category, Discussion, UserProfile

# Create categories
categories = [
    ('General Health', 'General health discussions and questions'),
    ('Mental Health', 'Mental health support and discussions'),
    ('Fitness & Exercise', 'Fitness tips, workout routines, and exercise advice'),
    ('Nutrition', 'Nutrition advice, meal planning, and dietary discussions'),
    ('Sleep Health', 'Sleep disorders, sleep hygiene, and rest-related topics')
]

print("Creating categories...")
for name, description in categories:
    category, created = Category.objects.get_or_create(
        name=name,
        defaults={'description': description}
    )
    print(f"{'Created' if created else 'Found'} category: {name}")

# Create test user
print("Creating test user...")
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

# Create sample discussions
print("Creating sample discussions...")
mental_health_cat = Category.objects.get(name='Mental Health')
general_health_cat = Category.objects.get(name='General Health')

sample_discussions = [
    {
        'title': 'Tips for managing anxiety',
        'content': 'What are some effective techniques for managing daily anxiety?',
        'category': mental_health_cat
    },
    {
        'title': 'Best exercises for beginners',
        'content': 'Looking for advice on starting a fitness routine as a complete beginner.',
        'category': general_health_cat
    }
]

for disc_data in sample_discussions:
    discussion, created = Discussion.objects.get_or_create(
        title=disc_data['title'],
        defaults={
            'content': disc_data['content'],
            'author': user,
            'category': disc_data['category']
        }
    )
    print(f"{'Created' if created else 'Found'} discussion: {disc_data['title']}")

print(f"\nSetup complete!")
print(f"Categories: {Category.objects.count()}")
print(f"Discussions: {Discussion.objects.count()}")
print(f"Users: {User.objects.count()}")
