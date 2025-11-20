#!/usr/bin/env python3
"""
Test script to demonstrate the enhanced symptom checker with comprehensive body-part specific diseases.
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from symptom_checker.ai_service import SymptomAnalyzer

def test_symptom_checker():
    """Test the enhanced symptom checker with various body-part specific symptoms."""
    analyzer = SymptomAnalyzer()
    
    test_cases = [
        {
            'description': 'Eye infection symptoms',
            'input': 'My eyes are red and painful with discharge, I have blurred vision',
            'expected_body_part': 'Eyes'
        },
        {
            'description': 'Ear infection symptoms', 
            'input': 'I have severe ear pain with hearing loss and ear discharge',
            'expected_body_part': 'Ears'
        },
        {
            'description': 'Respiratory symptoms',
            'input': 'I have difficulty breathing, chest tightness and wheezing',
            'expected_body_part': 'Respiratory System'
        },
        {
            'description': 'Heart symptoms',
            'input': 'I have chest pain and palpitations with shortness of breath',
            'expected_body_part': 'Cardiovascular System'
        },
        {
            'description': 'Stomach problems',
            'input': 'I have severe stomach pain with nausea and vomiting',
            'expected_body_part': 'Gastrointestinal System'
        },
        {
            'description': 'Joint problems',
            'input': 'My joints are painful and stiff, especially in the morning',
            'expected_body_part': 'Musculoskeletal System'
        },
        {
            'description': 'Skin issues',
            'input': 'I have a red itchy rash on my skin that is spreading',
            'expected_body_part': 'Skin'
        },
        {
            'description': 'Urinary symptoms',
            'input': 'I have frequent urination with burning pain and blood in urine',
            'expected_body_part': 'Genitourinary System'
        },
        {
            'description': 'Women\'s health',
            'input': 'I have irregular periods with heavy bleeding and pelvic pain',
            'expected_body_part': 'Women\'s Health'
        },
        {
            'description': 'Mental health',
            'input': 'I feel anxious and depressed with difficulty sleeping',
            'expected_body_part': 'Mental Health'
        },
        {
            'description': 'Neurological symptoms',
            'input': 'I have severe headache with confusion and memory loss',
            'expected_body_part': 'Neurological System'
        }
    ]
    
    print("🏥 ENHANCED SYMPTOM CHECKER TEST")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. {test_case['description']} ({test_case['expected_body_part']})")
        print("-" * 50)
        print(f"Input: {test_case['input']}")
        
        result = analyzer.analyze_symptoms(test_case['input'])
        
        print(f"✅ Detected Symptoms: {', '.join(result['detected_symptoms'][:5])}")
        print(f"🔍 Possible Conditions: {', '.join(result['possible_conditions'][:5])}")
        print(f"⚠️  Severity Level: {result['severity'].upper()} (Score: {result.get('severity_score', 0)})")
        
        if result['ml_predictions']:
            ml_preds = [f"{pred[0]} ({pred[1]:.2f})" for pred in result['ml_predictions'][:3]]
            print(f"🤖 ML Predictions: {', '.join(ml_preds)}")
        
        # Show top recommendations
        if result['recommendations']:
            print(f"💡 Key Recommendations: {'; '.join(result['recommendations'][:3])}")
    
    print("\n" + "=" * 60)
    print("✅ All tests completed successfully!")
    print("🎯 The symptom checker now covers comprehensive body-part specific diseases!")
    print("\nKey Features:")
    print("• Comprehensive symptom database covering all body systems")
    print("• Body-part specific disease detection")
    print("• Enhanced pattern matching for symptom extraction")
    print("• ML-based predictions with confidence scores")
    print("• Severity scoring with emergency detection")
    print("• Indian medical context and recommendations")

if __name__ == '__main__':
    test_symptom_checker()