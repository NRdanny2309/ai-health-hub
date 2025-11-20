#!/usr/bin/env python
"""
Script to train and save ML models for the Health Hub application.
Run this to create the symptom analysis model.
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from symptom_checker.ai_service import SymptomAnalyzer

def train_symptom_model():
    """Train and save the symptom analysis model."""
    print("Training symptom analysis model...")
    
    analyzer = SymptomAnalyzer()
    
    if analyzer.ml_model:
        print("✅ Symptom analysis model trained and saved successfully!")
        print(f"Model saved to: {analyzer.model_path}")
        
        # Test the model
        test_symptoms = "I have fever, headache, and body ache"
        result = analyzer.analyze_symptoms(test_symptoms)
        print(f"\nTest analysis for: '{test_symptoms}'")
        print(f"Detected symptoms: {result['detected_symptoms']}")
        print(f"Possible conditions: {result['possible_conditions'][:3]}")
        print(f"Severity: {result['severity']}")
    else:
        print("❌ Failed to train symptom analysis model. Check if scikit-learn is installed.")

def setup_ocr_models():
    """Setup OCR models and test them."""
    print("\nSetting up OCR models...")
    
    try:
        from report_analyzer.ai_service import ReportAnalyzer
        analyzer = ReportAnalyzer()
        
        if analyzer.easyocr_reader:
            print("✅ EasyOCR model loaded successfully!")
        else:
            print("⚠️ EasyOCR not available. Install with: pip install easyocr")
        
        # Test with sample text
        sample_text = "Patient: John Doe, Glucose: 95 mg/dL, Cholesterol: 180 mg/dL"
        analysis = analyzer.analyze_text_content(sample_text)
        print(f"\nTest OCR analysis:")
        print(f"Report type: {analysis['report_type']}")
        print(f"Findings: {len(analysis['findings'])} items")
        print(f"Urgency: {analysis['urgency_level']}")
        
    except Exception as e:
        print(f"❌ Error setting up OCR models: {e}")

if __name__ == '__main__':
    print("Health Hub ML Model Training")
    print("=" * 40)
    
    train_symptom_model()
    setup_ocr_models()
    
    print("\n" + "=" * 40)
    print("Model training completed!")
    print("\nNext steps:")
    print("1. Install additional packages: pip install -r requirements.txt")
    print("2. For better OCR: Install Tesseract OCR")
    print("3. Run the server: python manage.py runserver")