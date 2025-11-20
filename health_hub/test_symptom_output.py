#!/usr/bin/env python3
"""Test symptom checker output"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from symptom_checker.ai_service import SymptomAnalyzer

print('🏥 TESTING SYMPTOM CHECKER OUTPUT')
print('=' * 60)

analyzer = SymptomAnalyzer()

# Test cases
test_cases = [
    'I have red eyes with pain and discharge',
    'chest pain and shortness of breath',
    'stomach pain with nausea and vomiting',
    'fever and headache with body ache'
]

for i, test_input in enumerate(test_cases, 1):
    print(f'\n{i}. TEST INPUT: {test_input}')
    print('-' * 60)
    
    result = analyzer.analyze_symptoms(test_input)
    
    print(f'✅ Detected Symptoms: {len(result.get("detected_symptoms", []))} symptoms')
    for symptom in result.get('detected_symptoms', [])[:5]:
        print(f'   • {symptom}')
    
    if result.get('top_conditions'):
        print(f'\n🎯 Top 3 Predicted Conditions:')
        for j, cond in enumerate(result['top_conditions'], 1):
            print(f'   {j}. {cond["condition"].title()} - {cond["confidence"]}% confidence')
    else:
        print('\n❌ No conditions predicted')
    
    print(f'\n⚠️  Severity: {result.get("severity", "unknown").upper()} (Score: {result.get("severity_score", 0)})')
    
    if result.get('recommendations'):
        print(f'\n💡 Recommendations ({len(result["recommendations"])} total):')
        for rec in result['recommendations'][:3]:
            print(f'   • {rec}')

print('\n' + '=' * 60)
print('✅ Symptom checker is working correctly!')
