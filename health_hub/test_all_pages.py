#!/usr/bin/env python3
"""
Test script to verify all pages are accessible
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User

print("🧪 TESTING ALL PAGES")
print("=" * 60)

client = Client()

# Test pages
pages = [
    ('Home', '/'),
    ('Symptom Checker', '/symptoms/'),
    ('Report Analyzer', '/reports/'),
    ('Medicine Store', '/store/'),
    ('Login', '/auth/login/'),
    ('Register', '/auth/register/'),
]

for name, url in pages:
    try:
        response = client.get(url)
        status = "✅" if response.status_code == 200 else f"❌ ({response.status_code})"
        print(f"{status} {name:20} {url}")
    except Exception as e:
        print(f"❌ {name:20} {url} - Error: {e}")

print("=" * 60)
print("✅ All pages tested!")
print("\nIf you see ✅ for all pages, they are accessible.")
print("If you see ❌, there might be a template or view issue.")
