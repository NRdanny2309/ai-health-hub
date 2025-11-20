#!/usr/bin/env python3
"""
Test to verify symptom checker output for web display
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from symptom_checker.ai_service import SymptomAnalyzer

print("🧪 TESTING WEB OUTPUT FORMAT")
print("=" * 60)

analyzer = SymptomAnalyzer()

# Test input
test_input = "I have red eyes with pain and discharge"
print(f"Input: {test_input}\n")

# Analyze
analysis = analyzer.analyze_symptoms(test_input)

# Check what's being returned
print("✅ ANALYSIS OBJECT KEYS:")
for key in analysis.keys():
    print(f"   • {key}: {type(analysis[key]).__name__}")

print(f"\n📊 ANALYSIS DETAILS:")
print(f"   • Detected Symptoms: {len(analysis.get('detected_symptoms', []))}")
print(f"   • Has top_conditions: {'top_conditions' in analysis}")

if 'top_conditions' in analysis:
    print(f"   • Top Conditions Count: {len(analysis['top_conditions'])}")
    print(f"\n🎯 TOP CONDITIONS:")
    for i, cond in enumerate(analysis['top_conditions'], 1):
        print(f"      {i}. {cond['condition']} - {cond['confidence']}%")
else:
    print("   ❌ NO top_conditions key found!")

print(f"\n⚠️  SEVERITY:")
print(f"   • Level: {analysis.get('severity', 'unknown')}")
print(f"   • Score: {analysis.get('severity_score', 0)}")

print(f"\n💡 RECOMMENDATIONS: {len(analysis.get('recommendations', []))}")

print("\n" + "=" * 60)
print("✅ This is what the template should receive!")
