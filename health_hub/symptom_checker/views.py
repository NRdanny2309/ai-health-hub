from django.views import View
from django.shortcuts import render
from django.contrib import messages
from .models import SymptomLog
from .ai_service import SymptomAnalyzer

class SymptomCheckerView(View):
    """
    Clean, working symptom checker view that displays results for ALL symptoms.
    """
    
    def get(self, request):
        """Handle GET requests - show the form"""
        context = {
            'recent_logs': []
        }
        
        if request.user.is_authenticated:
            context['recent_logs'] = SymptomLog.objects.filter(
                user=request.user
            ).order_by('-created_at')[:5]
        
        return render(request, 'symptom_checker_simple.html', context)

    def post(self, request):
        """Handle POST requests - analyze symptoms and show results"""
        symptoms = request.POST.get('symptoms', '').strip()
        
        # Validate input
        if not symptoms:
            messages.error(request, 'Please enter your symptoms.')
            return self.get(request)
        
        try:
            # Initialize analyzer
            analyzer = SymptomAnalyzer()
            
            # Analyze symptoms
            print(f"\n{'='*60}")
            print(f"ANALYZING: {symptoms}")
            analysis = analyzer.analyze_symptoms(symptoms)
            
            # Debug output
            print(f"Detected symptoms: {len(analysis.get('detected_symptoms', []))}")
            print(f"Top conditions: {len(analysis.get('top_conditions', []))}")
            print(f"Severity: {analysis.get('severity', 'unknown')}")
            
            # Format result
            result = analyzer.format_analysis_result(analysis)
            
            # Save to database if authenticated
            if request.user.is_authenticated:
                try:
                    SymptomLog.objects.create(
                        user=request.user,
                        symptoms=symptoms,
                        result=result
                    )
                    messages.success(request, '✅ Analysis saved to your history.')
                except Exception as e:
                    print(f"Warning: Could not save to database: {e}")
            
            # Show severity warnings
            severity = analysis.get('severity', 'unknown')
            if severity == 'high':
                messages.warning(request, '🚨 HIGH SEVERITY: Please seek immediate medical attention! Call 102/108')
            elif severity == 'moderate':
                messages.info(request, '⚠️ MODERATE SEVERITY: Consider consulting a healthcare provider.')
            
            # Prepare context with ALL data
            context = {
                'symptoms': symptoms,
                'analysis': analysis,
                'result': result,
                'recent_logs': []
            }
            
            if request.user.is_authenticated:
                context['recent_logs'] = SymptomLog.objects.filter(
                    user=request.user
                ).order_by('-created_at')[:5]
            
            print(f"Rendering with analysis: {bool(analysis)}")
            print(f"Top conditions in context: {len(analysis.get('top_conditions', []))}")
            print(f"{'='*60}\n")
            
            return render(request, 'symptom_checker_simple.html', context)
            
        except Exception as e:
            # Handle errors gracefully
            print(f"\n{'='*60}")
            print(f"ERROR in symptom analysis:")
            print(f"Error: {str(e)}")
            import traceback
            traceback.print_exc()
            print(f"{'='*60}\n")
            
            messages.error(request, f'❌ An error occurred during analysis. Please try again.')
            
            return render(request, 'symptom_checker_simple.html', {
                'symptoms': symptoms,
                'recent_logs': []
            })