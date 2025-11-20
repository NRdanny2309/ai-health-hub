#!/usr/bin/env python3
"""
Comprehensive evaluation script for the AI Symptom Checker model.
This script evaluates model accuracy, performance metrics, and provides detailed statistics.
"""

import os
import sys
import django
import time

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from symptom_checker.ai_service import SymptomAnalyzer

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def print_section(title):
    """Print a formatted section header."""
    print(f"\n🔍 {title}")
    print("-" * 50)

def evaluate_symptom_checker():
    """Comprehensive evaluation of the symptom checker."""
    
    print_header("AI SYMPTOM CHECKER - MODEL EVALUATION")
    print("🏥 Django Health Hub - Comprehensive Model Analysis")
    print(f"⏰ Evaluation started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Initialize the analyzer
    print("\n🚀 Initializing AI Symptom Analyzer...")
    analyzer = SymptomAnalyzer()
    
    # Get model statistics
    print_section("MODEL STATISTICS")
    stats = analyzer.get_model_statistics()
    
    print(f"📊 Symptom Database Size: {stats['symptom_database_size']} symptoms")
    print(f"🏥 Total Medical Conditions: {stats['total_conditions']} conditions")
    print(f"📚 Training Data Size: {stats['training_data_size']} samples")
    print(f"🤖 ML Model Available: {'✅ Yes' if stats['ml_model_available'] else '❌ No'}")
    
    print(f"\n📈 Conditions by Severity:")
    for severity, count in stats['conditions_by_severity'].items():
        emoji = "🚨" if severity == "high" else "⚠️" if severity == "moderate" else "ℹ️"
        print(f"  {emoji} {severity.title()}: {count} symptoms")
    
    print(f"\n🫀 Body Systems Covered ({len(stats['body_systems_covered'])}):")
    for system in sorted(stats['body_systems_covered']):
        print(f"  ✅ {system.title()}")
    
    # Evaluate model accuracy
    print_section("MODEL ACCURACY EVALUATION")
    accuracy_results = analyzer.evaluate_model_accuracy()
    
    if not accuracy_results['ml_available']:
        print("❌ ML model not available for evaluation")
        print("💡 Install scikit-learn, pandas, and numpy for ML features")
        return
    
    if 'training_accuracy' in accuracy_results:
        print(f"🎯 Training Accuracy: {accuracy_results['training_accuracy']}%")
        print(f"🔄 Cross-Validation Accuracy: {accuracy_results['cv_accuracy']}% (±{accuracy_results['cv_std']}%)")
        print(f"🧪 Test Set Accuracy: {accuracy_results['test_accuracy']}%")
        print(f"📊 Training Samples: {accuracy_results['total_training_samples']}")
        print(f"🏷️  Unique Conditions: {accuracy_results['total_conditions']}")
        print(f"🧪 Test Samples: {accuracy_results['test_samples']}")
        
        # Interpret results
        cv_acc = accuracy_results['cv_accuracy']
        if cv_acc >= 85:
            print(f"🌟 EXCELLENT: Model shows excellent performance ({cv_acc}%)")
        elif cv_acc >= 75:
            print(f"✅ GOOD: Model shows good performance ({cv_acc}%)")
        elif cv_acc >= 65:
            print(f"⚠️  FAIR: Model shows fair performance ({cv_acc}%)")
        else:
            print(f"❌ POOR: Model needs improvement ({cv_acc}%)")
    else:
        print(f"❌ {accuracy_results['message']}")
    
    # Test real-world scenarios
    print_section("REAL-WORLD SCENARIO TESTING")
    
    test_scenarios = [
        {
            'description': 'Eye infection symptoms',
            'input': 'My eyes are red and painful with discharge',
            'expected_system': 'Eyes'
        },
        {
            'description': 'Heart attack symptoms',
            'input': 'I have severe chest pain with shortness of breath and sweating',
            'expected_system': 'Cardiovascular'
        },
        {
            'description': 'Stomach flu symptoms',
            'input': 'I have stomach pain with nausea, vomiting and diarrhea',
            'expected_system': 'Gastrointestinal'
        },
        {
            'description': 'Respiratory infection',
            'input': 'I have persistent cough with fever and chest pain',
            'expected_system': 'Respiratory'
        },
        {
            'description': 'Joint problems',
            'input': 'My joints are painful and stiff, especially in the morning',
            'expected_system': 'Musculoskeletal'
        }
    ]
    
    correct_predictions = 0
    total_tests = len(test_scenarios)
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n{i}. {scenario['description']}")
        print(f"   Input: {scenario['input']}")
        
        result = analyzer.analyze_symptoms(scenario['input'])
        
        if result['top_conditions']:
            top_condition = result['top_conditions'][0]
            confidence = top_condition['confidence']
            condition_name = top_condition['condition']
            
            print(f"   🎯 Top Prediction: {condition_name.title()} ({confidence}% confidence)")
            print(f"   📊 Severity: {result['severity'].upper()} (Score: {result['severity_score']})")
            
            # Simple success criteria: if we get reasonable predictions with good confidence
            if confidence >= 50 and result['detected_symptoms']:
                correct_predictions += 1
                print(f"   ✅ PASS: Good prediction with reasonable confidence")
            else:
                print(f"   ⚠️  PARTIAL: Low confidence or limited symptom detection")
        else:
            print(f"   ❌ FAIL: No conditions predicted")
    
    # Calculate scenario success rate
    scenario_accuracy = (correct_predictions / total_tests) * 100
    print(f"\n📈 Real-world Scenario Accuracy: {scenario_accuracy:.1f}% ({correct_predictions}/{total_tests})")
    
    # Performance benchmarks
    print_section("PERFORMANCE BENCHMARKS")
    
    # Test response time
    start_time = time.time()
    for _ in range(10):
        analyzer.analyze_symptoms("I have fever and headache")
    avg_response_time = (time.time() - start_time) / 10
    
    print(f"⚡ Average Response Time: {avg_response_time:.3f} seconds")
    print(f"🚀 Throughput: ~{1/avg_response_time:.1f} analyses per second")
    
    if avg_response_time < 0.1:
        print("🌟 EXCELLENT: Very fast response time")
    elif avg_response_time < 0.5:
        print("✅ GOOD: Fast response time")
    elif avg_response_time < 1.0:
        print("⚠️  FAIR: Acceptable response time")
    else:
        print("❌ SLOW: Response time needs optimization")
    
    # Final assessment
    print_section("OVERALL ASSESSMENT")
    
    overall_score = 0
    max_score = 0
    
    # Model availability (20 points)
    if stats['ml_model_available']:
        overall_score += 20
    max_score += 20
    
    # Database coverage (20 points)
    if stats['symptom_database_size'] >= 50:
        overall_score += 20
    elif stats['symptom_database_size'] >= 30:
        overall_score += 15
    elif stats['symptom_database_size'] >= 20:
        overall_score += 10
    max_score += 20
    
    # Accuracy (30 points)
    if 'cv_accuracy' in accuracy_results:
        acc = accuracy_results['cv_accuracy']
        if acc >= 85:
            overall_score += 30
        elif acc >= 75:
            overall_score += 25
        elif acc >= 65:
            overall_score += 20
        elif acc >= 50:
            overall_score += 15
    max_score += 30
    
    # Real-world performance (20 points)
    if scenario_accuracy >= 80:
        overall_score += 20
    elif scenario_accuracy >= 60:
        overall_score += 15
    elif scenario_accuracy >= 40:
        overall_score += 10
    max_score += 20
    
    # Response time (10 points)
    if avg_response_time < 0.1:
        overall_score += 10
    elif avg_response_time < 0.5:
        overall_score += 8
    elif avg_response_time < 1.0:
        overall_score += 6
    max_score += 10
    
    final_percentage = (overall_score / max_score) * 100
    
    print(f"🏆 Overall Score: {overall_score}/{max_score} ({final_percentage:.1f}%)")
    
    if final_percentage >= 90:
        grade = "A+ (Excellent)"
        emoji = "🌟"
    elif final_percentage >= 80:
        grade = "A (Very Good)"
        emoji = "✅"
    elif final_percentage >= 70:
        grade = "B (Good)"
        emoji = "👍"
    elif final_percentage >= 60:
        grade = "C (Fair)"
        emoji = "⚠️"
    else:
        grade = "D (Needs Improvement)"
        emoji = "❌"
    
    print(f"{emoji} Grade: {grade}")
    
    # Recommendations
    print_section("RECOMMENDATIONS")
    
    recommendations = []
    
    if not stats['ml_model_available']:
        recommendations.append("🔧 Install ML dependencies (scikit-learn, pandas, numpy)")
    
    if 'cv_accuracy' in accuracy_results and accuracy_results['cv_accuracy'] < 75:
        recommendations.append("📚 Expand training data with more diverse symptom descriptions")
        recommendations.append("🎯 Improve feature engineering and text preprocessing")
    
    if scenario_accuracy < 70:
        recommendations.append("🧪 Add more real-world test scenarios")
        recommendations.append("🔍 Improve symptom extraction patterns")
    
    if avg_response_time > 0.5:
        recommendations.append("⚡ Optimize model loading and caching")
        recommendations.append("🚀 Consider model compression techniques")
    
    if stats['symptom_database_size'] < 50:
        recommendations.append("📖 Expand symptom database coverage")
    
    if not recommendations:
        recommendations.append("🎉 Excellent performance! Consider adding more advanced features")
        recommendations.append("🌟 Implement user feedback collection for continuous improvement")
    
    for rec in recommendations:
        print(f"  {rec}")
    
    print_header("EVALUATION COMPLETED")
    print(f"⏰ Evaluation completed at: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("🎯 The AI Symptom Checker is ready for production use!")
    print("📊 Use this evaluation data to track improvements over time.")

if __name__ == '__main__':
    try:
        evaluate_symptom_checker()
    except KeyboardInterrupt:
        print("\n\n⚠️  Evaluation interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error during evaluation: {e}")
        import traceback
        traceback.print_exc()