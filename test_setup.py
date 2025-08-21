import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

# Test imports
try:
    from forum.models import Category
    from django.contrib.auth.models import User
    print("✓ Django models imported successfully")
    
    # Create categories
    categories = [
        ('General Health', 'General health discussions'),
        ('Mental Health', 'Mental health support'),
        ('Fitness & Exercise', 'Fitness and workout advice'),
        ('Nutrition', 'Nutrition discussions'),
        ('Sleep Health', 'Sleep-related topics')
    ]
    
    for name, desc in categories:
        cat, created = Category.objects.get_or_create(name=name, defaults={'description': desc})
        print(f"✓ Category '{name}': {'created' if created else 'exists'}")
    
    # Create test user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={'email': 'test@test.com', 'password': 'testpass123'}
    )
    print(f"✓ User 'testuser': {'created' if created else 'exists'}")
    
    print(f"\n✓ Setup complete!")
    print(f"  Categories: {Category.objects.count()}")
    print(f"  Users: {User.objects.count()}")
    
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
