from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from forum.models import Category, Discussion, UserProfile

class Command(BaseCommand):
    help = 'Create sample data for the forum'

    def handle(self, *args, **options):
        self.stdout.write('Creating categories...')
        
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
            if created:
                self.stdout.write(f'Created category: {name}')
            else:
                self.stdout.write(f'Category exists: {name}')
        
        # Create test user
        self.stdout.write('Creating test user...')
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
            self.stdout.write('Created test user')
        else:
            self.stdout.write('Test user exists')
        
        self.stdout.write(f'Setup complete! Categories: {Category.objects.count()}, Users: {User.objects.count()}')
