#!/usr/bin/env python
"""
Script to create sample data for the Health Hub application.
Run this after migrations: python create_sample_data.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from medicine_store.models import Medicine
from django.contrib.auth.models import User

def create_sample_medicines():
    """Create sample medicines for the store."""
    medicines_data = [
        # Pain Relief & Fever
        {
            'name': 'Crocin 650mg',
            'description': 'Popular paracetamol brand for fever and pain relief. Trusted by millions.',
            'price': 28.00,
            'stock': 200,
            'category': 'Pain Relief',
            'requires_prescription': False
        },
        {
            'name': 'Dolo 650mg',
            'description': 'Paracetamol tablet for fever, headache, and body pain.',
            'price': 32.00,
            'stock': 180,
            'category': 'Pain Relief',
            'requires_prescription': False
        },
        {
            'name': 'Combiflam',
            'description': 'Combination of Ibuprofen and Paracetamol for effective pain relief.',
            'price': 45.00,
            'stock': 150,
            'category': 'Pain Relief',
            'requires_prescription': False
        },
        {
            'name': 'Brufen 400mg',
            'description': 'Ibuprofen for inflammation, pain, and fever reduction.',
            'price': 55.00,
            'stock': 120,
            'category': 'Pain Relief',
            'requires_prescription': False
        },
        {
            'name': 'Aspirin 75mg (Ecosprin)',
            'description': 'Low-dose aspirin for heart protection and blood thinning.',
            'price': 18.00,
            'stock': 160,
            'category': 'Cardiovascular',
            'requires_prescription': False
        },
        
        # Cold & Cough
        {
            'name': 'Benadryl Cough Syrup',
            'description': 'Effective cough syrup for dry and wet cough relief.',
            'price': 85.00,
            'stock': 90,
            'category': 'Cold & Flu',
            'requires_prescription': False
        },
        {
            'name': 'Vicks VapoRub',
            'description': 'Topical ointment for cold, cough, and nasal congestion.',
            'price': 95.00,
            'stock': 75,
            'category': 'Cold & Flu',
            'requires_prescription': False
        },
        {
            'name': 'Sinarest Tablet',
            'description': 'Multi-symptom cold and flu relief tablet.',
            'price': 42.00,
            'stock': 100,
            'category': 'Cold & Flu',
            'requires_prescription': False
        },
        {
            'name': 'Cheston Cold Tablet',
            'description': 'Combination medicine for cold, cough, and allergic symptoms.',
            'price': 38.00,
            'stock': 85,
            'category': 'Cold & Flu',
            'requires_prescription': False
        },
        
        # Digestive Health
        {
            'name': 'ENO Fruit Salt',
            'description': 'Instant relief from acidity, gas, and indigestion.',
            'price': 45.00,
            'stock': 120,
            'category': 'Digestive',
            'requires_prescription': False
        },
        {
            'name': 'Digene Gel',
            'description': 'Antacid gel for quick relief from acidity and heartburn.',
            'price': 65.00,
            'stock': 95,
            'category': 'Digestive',
            'requires_prescription': False
        },
        {
            'name': 'Pantop 40mg',
            'description': 'Pantoprazole for acid reflux and stomach ulcers.',
            'price': 125.00,
            'stock': 80,
            'category': 'Digestive',
            'requires_prescription': True
        },
        {
            'name': 'Pudin Hara',
            'description': 'Ayurvedic digestive drops for stomach problems.',
            'price': 55.00,
            'stock': 70,
            'category': 'Digestive',
            'requires_prescription': False
        },
        
        # Diabetes Management
        {
            'name': 'Glycomet 500mg',
            'description': 'Metformin for type 2 diabetes blood sugar control.',
            'price': 95.00,
            'stock': 110,
            'category': 'Diabetes',
            'requires_prescription': True
        },
        {
            'name': 'Glucon-D Orange',
            'description': 'Glucose powder for instant energy and weakness.',
            'price': 85.00,
            'stock': 140,
            'category': 'Energy & Nutrition',
            'requires_prescription': False
        },
        {
            'name': 'Lantus Insulin',
            'description': 'Long-acting insulin for diabetes management.',
            'price': 1250.00,
            'stock': 25,
            'category': 'Diabetes',
            'requires_prescription': True
        },
        
        # Cardiovascular
        {
            'name': 'Telma 40mg',
            'description': 'Telmisartan for high blood pressure management.',
            'price': 145.00,
            'stock': 90,
            'category': 'Cardiovascular',
            'requires_prescription': True
        },
        {
            'name': 'Amlodac 5mg',
            'description': 'Amlodipine for hypertension and chest pain.',
            'price': 115.00,
            'stock': 85,
            'category': 'Cardiovascular',
            'requires_prescription': True
        },
        
        # Antibiotics
        {
            'name': 'Augmentin 625mg',
            'description': 'Amoxicillin + Clavulanate for bacterial infections.',
            'price': 185.00,
            'stock': 60,
            'category': 'Antibiotics',
            'requires_prescription': True
        },
        {
            'name': 'Azithral 500mg',
            'description': 'Azithromycin for respiratory and skin infections.',
            'price': 125.00,
            'stock': 70,
            'category': 'Antibiotics',
            'requires_prescription': True
        },
        {
            'name': 'Ciprofloxacin 500mg',
            'description': 'Broad-spectrum antibiotic for various infections.',
            'price': 95.00,
            'stock': 55,
            'category': 'Antibiotics',
            'requires_prescription': True
        },
        
        # Vitamins & Supplements
        {
            'name': 'Revital H Capsules',
            'description': 'Complete multivitamin with ginseng for energy.',
            'price': 320.00,
            'stock': 100,
            'category': 'Vitamins',
            'requires_prescription': False
        },
        {
            'name': 'Calcirol Sachet',
            'description': 'Vitamin D3 60000 IU for bone health.',
            'price': 180.00,
            'stock': 120,
            'category': 'Vitamins',
            'requires_prescription': False
        },
        {
            'name': 'Becosules Capsules',
            'description': 'Vitamin B-complex for energy and metabolism.',
            'price': 145.00,
            'stock': 90,
            'category': 'Vitamins',
            'requires_prescription': False
        },
        {
            'name': 'Zincovit Tablets',
            'description': 'Multivitamin with zinc for immunity boost.',
            'price': 125.00,
            'stock': 110,
            'category': 'Vitamins',
            'requires_prescription': False
        },
        
        # Allergy & Respiratory
        {
            'name': 'Allegra 120mg',
            'description': 'Fexofenadine for seasonal allergies and hay fever.',
            'price': 95.00,
            'stock': 80,
            'category': 'Allergy',
            'requires_prescription': False
        },
        {
            'name': 'Asthalin Inhaler',
            'description': 'Salbutamol inhaler for asthma and breathing problems.',
            'price': 185.00,
            'stock': 45,
            'category': 'Respiratory',
            'requires_prescription': True
        },
        {
            'name': 'Montair LC',
            'description': 'Montelukast + Levocetirizine for allergic rhinitis.',
            'price': 155.00,
            'stock': 65,
            'category': 'Allergy',
            'requires_prescription': True
        },
        
        # Skin Care
        {
            'name': 'Betnovate-N Cream',
            'description': 'Topical cream for skin inflammation and infections.',
            'price': 85.00,
            'stock': 75,
            'category': 'Skin Care',
            'requires_prescription': True
        },
        {
            'name': 'Candid B Cream',
            'description': 'Antifungal cream for skin infections.',
            'price': 95.00,
            'stock': 60,
            'category': 'Skin Care',
            'requires_prescription': True
        },
        {
            'name': 'Lacto Calamine Lotion',
            'description': 'Soothing lotion for prickly heat and skin irritation.',
            'price': 75.00,
            'stock': 85,
            'category': 'Skin Care',
            'requires_prescription': False
        },
        
        # Women's Health
        {
            'name': 'Folic Acid 5mg',
            'description': 'Essential vitamin for pregnancy and anemia prevention.',
            'price': 25.00,
            'stock': 150,
            'category': 'Women\'s Health',
            'requires_prescription': False
        },
        {
            'name': 'Iron + Folic Acid (IFA)',
            'description': 'Iron supplement for anemia treatment.',
            'price': 45.00,
            'stock': 120,
            'category': 'Women\'s Health',
            'requires_prescription': False
        },
        
        # Eye Care
        {
            'name': 'Refresh Tears Eye Drops',
            'description': 'Lubricating eye drops for dry eyes.',
            'price': 125.00,
            'stock': 40,
            'category': 'Eye Care',
            'requires_prescription': False
        },
        
        # Medical Devices
        {
            'name': 'Digital Thermometer',
            'description': 'Accurate digital thermometer for fever monitoring.',
            'price': 450.00,
            'stock': 50,
            'category': 'Medical Devices',
            'requires_prescription': False
        },
        {
            'name': 'Blood Pressure Monitor',
            'description': 'Digital BP monitor for home use.',
            'price': 2500.00,
            'stock': 20,
            'category': 'Medical Devices',
            'requires_prescription': False
        },
        {
            'name': 'Glucometer Kit',
            'description': 'Blood glucose monitoring system with strips.',
            'price': 1200.00,
            'stock': 30,
            'category': 'Medical Devices',
            'requires_prescription': False
        },
        
        # Ayurvedic & Herbal
        {
            'name': 'Chyawanprash (Dabur)',
            'description': 'Ayurvedic immunity booster with herbs and vitamins.',
            'price': 285.00,
            'stock': 60,
            'category': 'Ayurvedic',
            'requires_prescription': False
        },
        {
            'name': 'Triphala Churna',
            'description': 'Herbal powder for digestive health and detox.',
            'price': 95.00,
            'stock': 45,
            'category': 'Ayurvedic',
            'requires_prescription': False
        },
        {
            'name': 'Ashwagandha Capsules',
            'description': 'Stress relief and energy booster herbal supplement.',
            'price': 225.00,
            'stock': 55,
            'category': 'Ayurvedic',
            'requires_prescription': False
        }
    ]
    
    created_count = 0
    updated_count = 0
    
    for med_data in medicines_data:
        medicine, created = Medicine.objects.get_or_create(
            name=med_data['name'],
            defaults=med_data
        )
        if created:
            created_count += 1
            print(f"Created: {medicine.name}")
        else:
            # Update existing medicine with new data
            for key, value in med_data.items():
                if key != 'name':  # Don't update the name
                    setattr(medicine, key, value)
            medicine.save()
            updated_count += 1
            print(f"Updated: {medicine.name}")
    
    print(f"\nCreated {created_count} new medicines.")
    print(f"Updated {updated_count} existing medicines.")
    print(f"Total medicines in database: {Medicine.objects.count()}")
    
    # Show category breakdown
    from collections import Counter
    categories = Medicine.objects.values_list('category', flat=True)
    category_counts = Counter(categories)
    print(f"\nMedicines by category:")
    for category, count in category_counts.items():
        print(f"  {category}: {count} medicines")

def create_admin_user():
    """Create an admin user if it doesn't exist."""
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@healthhub.com',
            password='admin123',
            first_name='Admin',
            last_name='User'
        )
        print("Created admin user (username: admin, password: admin123)")
    else:
        print("Admin user already exists")

def create_test_user():
    """Create a test user for testing."""
    if not User.objects.filter(username='testuser').exists():
        User.objects.create_user(
            username='testuser',
            email='test@healthhub.com',
            password='test123',
            first_name='Test',
            last_name='User'
        )
        print("Created test user (username: testuser, password: test123)")
    else:
        print("Test user already exists")

if __name__ == '__main__':
    print("Creating sample data for Health Hub...")
    print("=" * 50)
    
    create_admin_user()
    create_test_user()
    create_sample_medicines()
    
    print("\n" + "=" * 50)
    print("Sample data creation completed!")
    print("\nYou can now:")
    print("1. Run the server: python manage.py runserver")
    print("2. Login as admin: username=admin, password=admin123")
    print("3. Login as test user: username=testuser, password=test123")
    print("4. Access admin panel: http://127.0.0.1:8000/admin/")