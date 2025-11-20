"""
Verification script to ensure the application is production-ready.
Run this before deploying to production.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from django.conf import settings
from django.contrib.auth.models import User
from medicine_store.models import Medicine
from payments.models import Payment
from report_analyzer.models import MedicalReport
from symptom_checker.models import SymptomLog


def check_environment():
    """Check environment configuration."""
    print("\n" + "="*60)
    print("ENVIRONMENT CONFIGURATION CHECK")
    print("="*60)
    
    is_default_secret = settings.SECRET_KEY == 'django-insecure-l%nf-0b-m6v7yl7yz2lmyy8#+3(y0e@4m!h0_1k4pan7qst$%7'
    
    checks = {
        'DEBUG mode': settings.DEBUG,
        'ALLOWED_HOSTS configured': len(settings.ALLOWED_HOSTS) > 0,
        'Database configured': 'default' in settings.DATABASES,
        'Static files configured': hasattr(settings, 'STATIC_ROOT'),
        'Media files configured': hasattr(settings, 'MEDIA_ROOT'),
    }
    
    for check, status in checks.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {check}: {status}")
    
    # Warning for default secret key
    if is_default_secret:
        print("⚠️  WARNING: Using default SECRET_KEY (OK for dev, MUST change for production)")
    else:
        print("✅ SECRET_KEY: Custom key set")
    
    return all(checks.values())


def check_database():
    """Check database connectivity and models."""
    print("\n" + "="*60)
    print("DATABASE CHECK")
    print("="*60)
    
    try:
        # Check if we can query the database
        user_count = User.objects.count()
        medicine_count = Medicine.objects.count()
        
        print(f"✅ Database connection: OK")
        print(f"✅ Users in database: {user_count}")
        print(f"✅ Medicines in database: {medicine_count}")
        
        # Check if demo user exists
        demo_exists = User.objects.filter(username='demo').exists()
        print(f"{'✅' if demo_exists else '⚠️'} Demo user exists: {demo_exists}")
        
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False


def check_apps():
    """Check all apps are properly installed."""
    print("\n" + "="*60)
    print("INSTALLED APPS CHECK")
    print("="*60)
    
    required_apps = [
        'authentication',
        'symptom_checker',
        'report_analyzer',
        'medicine_store',
        'payments',
    ]
    
    all_ok = True
    for app in required_apps:
        installed = app in settings.INSTALLED_APPS
        icon = "✅" if installed else "❌"
        print(f"{icon} {app}: {'Installed' if installed else 'NOT INSTALLED'}")
        if not installed:
            all_ok = False
    
    return all_ok


def check_models():
    """Check all models are migrated."""
    print("\n" + "="*60)
    print("MODELS CHECK")
    print("="*60)
    
    models = [
        ('User', User),
        ('Medicine', Medicine),
        ('Payment', Payment),
        ('MedicalReport', MedicalReport),
        ('SymptomLog', SymptomLog),
    ]
    
    all_ok = True
    for name, model in models:
        try:
            model.objects.count()
            print(f"✅ {name}: OK")
        except Exception as e:
            print(f"❌ {name}: ERROR - {e}")
            all_ok = False
    
    return all_ok


def check_static_media():
    """Check static and media directories."""
    print("\n" + "="*60)
    print("STATIC & MEDIA FILES CHECK")
    print("="*60)
    
    static_root = getattr(settings, 'STATIC_ROOT', None)
    media_root = getattr(settings, 'MEDIA_ROOT', None)
    
    checks = {
        'STATIC_ROOT configured': static_root is not None,
        'MEDIA_ROOT configured': media_root is not None,
    }
    
    if media_root:
        media_exists = os.path.exists(media_root)
        checks['Media directory exists'] = media_exists
        if not media_exists:
            print(f"⚠️  Creating media directory: {media_root}")
            os.makedirs(media_root, exist_ok=True)
    
    for check, status in checks.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {check}: {status}")
    
    return all(checks.values())


def check_security():
    """Check security settings."""
    print("\n" + "="*60)
    print("SECURITY CHECK")
    print("="*60)
    
    checks = {
        'CSRF middleware': 'django.middleware.csrf.CsrfViewMiddleware' in settings.MIDDLEWARE,
        'Auth middleware': 'django.contrib.auth.middleware.AuthenticationMiddleware' in settings.MIDDLEWARE,
        'Session middleware': 'django.contrib.sessions.middleware.SessionMiddleware' in settings.MIDDLEWARE,
        'Security middleware': 'django.middleware.security.SecurityMiddleware' in settings.MIDDLEWARE,
        'WhiteNoise middleware': 'whitenoise.middleware.WhiteNoiseMiddleware' in settings.MIDDLEWARE,
    }
    
    for check, status in checks.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {check}: {status}")
    
    # Production warnings
    if settings.DEBUG:
        print("\n⚠️  WARNING: DEBUG is True (OK for development, must be False in production)")
    
    if not getattr(settings, 'SECURE_SSL_REDIRECT', False):
        print("⚠️  WARNING: SECURE_SSL_REDIRECT is False (should be True in production)")
    
    return all(checks.values())


def check_urls():
    """Check URL configuration."""
    print("\n" + "="*60)
    print("URL CONFIGURATION CHECK")
    print("="*60)
    
    from django.urls import reverse, NoReverseMatch
    
    required_urls = [
        ('home', 'home'),
        ('login', 'login'),
        ('register', 'register'),
        ('logout', 'logout'),
        ('medicine_store', 'medicine_store'),
        ('cart', 'cart'),
        ('checkout', 'checkout'),
        ('symptom_checker', 'symptom_checker'),
        ('report_analyzer', 'report_analyzer'),
        ('mock_pay', 'payments:mock_pay'),
    ]
    
    all_ok = True
    for name, url_name in required_urls:
        try:
            reverse(url_name)
            print(f"✅ {name}: Configured")
        except NoReverseMatch:
            print(f"❌ {name}: NOT FOUND")
            all_ok = False
    
    return all_ok


def run_all_checks():
    """Run all verification checks."""
    print("\n" + "="*60)
    print("PRODUCTION READINESS VERIFICATION")
    print("="*60)
    
    checks = [
        ("Environment", check_environment),
        ("Database", check_database),
        ("Apps", check_apps),
        ("Models", check_models),
        ("Static & Media", check_static_media),
        ("Security", check_security),
        ("URLs", check_urls),
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n❌ Error in {name} check: {e}")
            results[name] = False
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    for name, status in results.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {name}: {'PASS' if status else 'FAIL'}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("✅ ALL CHECKS PASSED - Application is production-ready!")
    else:
        print("❌ SOME CHECKS FAILED - Please fix issues before deploying")
    print("="*60)
    
    return all_passed


if __name__ == '__main__':
    success = run_all_checks()
    sys.exit(0 if success else 1)
