"""Management command to load sample data for testing."""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from medicine_store.models import Medicine
from decimal import Decimal


class Command(BaseCommand):
    help = 'Load sample data for testing (user, medicines, etc.)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Loading sample data...'))
        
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
            self.stdout.write(self.style.SUCCESS(f'✓ Created user: {user.username}'))
        else:
            self.stdout.write(self.style.WARNING(f'User already exists: {user.username}'))
        
        # Create demo user
        demo_user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@healthhub.com',
                'first_name': 'Demo',
                'last_name': 'User'
            }
        )
        if created:
            demo_user.set_password('demo1234')
            demo_user.save()
            self.stdout.write(self.style.SUCCESS(f'✓ Created demo user: {demo_user.username}'))
        else:
            # Update password
            demo_user.set_password('demo1234')
            demo_user.save()
            self.stdout.write(self.style.WARNING(f'Demo user already exists: {demo_user.username}'))
        
        # Sample medicines
        medicines_data = [
            {
                'name': 'Paracetamol 500mg',
                'description': 'Pain reliever and fever reducer',
                'price': Decimal('25.00'),
                'stock': 100,
                'category': 'Pain Relief',
                'requires_prescription': False
            },
            {
                'name': 'Amoxicillin 250mg',
                'description': 'Antibiotic for bacterial infections',
                'price': Decimal('150.00'),
                'stock': 50,
                'category': 'Antibiotics',
                'requires_prescription': True
            },
            {
                'name': 'Cetirizine 10mg',
                'description': 'Antihistamine for allergies',
                'price': Decimal('45.00'),
                'stock': 75,
                'category': 'Allergy',
                'requires_prescription': False
            },
            {
                'name': 'Omeprazole 20mg',
                'description': 'Reduces stomach acid',
                'price': Decimal('80.00'),
                'stock': 60,
                'category': 'Digestive',
                'requires_prescription': False
            },
            {
                'name': 'Vitamin D3 1000IU',
                'description': 'Vitamin D supplement',
                'price': Decimal('120.00'),
                'stock': 90,
                'category': 'Vitamins',
                'requires_prescription': False
            },
            {
                'name': 'Ibuprofen 400mg',
                'description': 'Anti-inflammatory pain reliever',
                'price': Decimal('35.00'),
                'stock': 80,
                'category': 'Pain Relief',
                'requires_prescription': False
            },
            {
                'name': 'Metformin 500mg',
                'description': 'Diabetes medication',
                'price': Decimal('95.00'),
                'stock': 40,
                'category': 'Diabetes',
                'requires_prescription': True
            },
            {
                'name': 'Aspirin 75mg',
                'description': 'Blood thinner and pain reliever',
                'price': Decimal('20.00'),
                'stock': 120,
                'category': 'Cardiovascular',
                'requires_prescription': False
            },
        ]
        
        created_count = 0
        for med_data in medicines_data:
            medicine, created = Medicine.objects.get_or_create(
                name=med_data['name'],
                defaults=med_data
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'✓ Created medicine: {medicine.name}'))
        
        if created_count == 0:
            self.stdout.write(self.style.WARNING('All medicines already exist'))
        else:
            self.stdout.write(self.style.SUCCESS(f'✓ Created {created_count} medicines'))
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('\nTest Credentials:'))
        self.stdout.write(self.style.SUCCESS('  Username: testuser | Password: testpass123'))
        self.stdout.write(self.style.SUCCESS('  Username: demo | Password: demo1234'))
        self.stdout.write(self.style.SUCCESS('\nYou can now:'))
        self.stdout.write(self.style.SUCCESS('  1. Login at http://127.0.0.1:8000/auth/login/'))
        self.stdout.write(self.style.SUCCESS('  2. Browse medicines at http://127.0.0.1:8000/store/'))
        self.stdout.write(self.style.SUCCESS('  3. Test checkout flow'))
