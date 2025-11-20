from django.views import View
from django.shortcuts import render
from django.contrib import messages
from django.core.files.storage import default_storage
from django.conf import settings
import os
from .models import MedicalReport
from .ai_service import ReportAnalyzer

class ReportAnalyzerView(View):
    def get(self, request):
        # Get user's recent reports if authenticated
        recent_reports = []
        if request.user.is_authenticated:
            recent_reports = MedicalReport.objects.filter(user=request.user).order_by('-created_at')[:5]
        return render(request, 'report_analyzer_simple.html', {'recent_reports': recent_reports})

    def post(self, request):
        if 'report' not in request.FILES:
            messages.error(request, 'Please select a file to upload.')
            return self.get(request)
        
        report_file = request.FILES['report']
        
        # Validate file type
        allowed_extensions = ['pdf', 'jpg', 'jpeg', 'png', 'tiff', 'bmp', 'doc', 'docx']
        file_extension = report_file.name.split('.')[-1].lower()
        
        if file_extension not in allowed_extensions:
            messages.error(request, f'File type not supported. Allowed types: {", ".join(allowed_extensions)}')
            return self.get(request)
        
        # Validate file size (10MB limit)
        if report_file.size > 10 * 1024 * 1024:
            messages.error(request, 'File size too large. Maximum size is 10MB.')
            return self.get(request)
        
        try:
            # Create media directory if it doesn't exist
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
            
            # Save the file for analysis
            file_path = default_storage.save(f'reports/{report_file.name}', report_file)
            full_file_path = os.path.join(settings.MEDIA_ROOT, file_path)
            
            print(f"File saved to: {full_file_path}")
            print(f"File exists: {os.path.exists(full_file_path)}")
            
            # Analyze the report
            analyzer = ReportAnalyzer()
            analysis = analyzer.analyze_report(full_file_path, file_extension)
            
            print(f"Analysis completed. Status: {analysis.get('processing_status', 'Unknown')}")
            
            # Format analysis result
            analysis_text = self._format_analysis_result(analysis)
            
            # Save to database
            medical_report = MedicalReport.objects.create(
                user=request.user if request.user.is_authenticated else None,
                file=report_file,  # Save the original file
                analysis=analysis_text
            )
            
            # Clean up temporary file
            if os.path.exists(full_file_path):
                os.remove(full_file_path)
            
            # Show appropriate message based on urgency
            if analysis.get('urgency_level') == 'HIGH':
                messages.warning(request, 'HIGH URGENCY: Please consult your healthcare provider immediately!')
            elif analysis.get('urgency_level') == 'MODERATE':
                messages.info(request, 'Some findings require follow-up with your healthcare provider.')
            else:
                messages.success(request, 'Report analyzed successfully.')
            
            if request.user.is_authenticated:
                messages.success(request, 'Analysis saved to your history.')
            
            recent_reports = []
            if request.user.is_authenticated:
                recent_reports = MedicalReport.objects.filter(user=request.user).order_by('-created_at')[:5]
            
            print(f"DEBUG: Rendering template with analysis data")
            print(f"  - analysis keys: {list(analysis.keys())}")
            print(f"  - report_name: {report_file.name}")
            
            return render(request, 'report_analyzer_simple.html', {
                'analysis': analysis,
                'analysis_text': analysis_text,
                'report_name': report_file.name,
                'recent_reports': recent_reports
            })
            
        except Exception as e:
            messages.error(request, f'Error analyzing report: {str(e)}')
            return self.get(request)
    
    def _format_analysis_result(self, analysis: dict) -> str:
        """Format the analysis result into a readable string."""
        if 'error' in analysis:
            return analysis['error']
        
        result_parts = []
        result_parts.append(f"Report Type: {analysis.get('report_type', 'Unknown')}")
        result_parts.append(f"Urgency Level: {analysis.get('urgency_level', 'Unknown')}")
        
        if analysis.get('findings'):
            result_parts.append(f"Key Findings: {'; '.join(analysis['findings'])}")
        
        if analysis.get('abnormal_values'):
            result_parts.append(f"Abnormal Values: {'; '.join(analysis['abnormal_values'])}")
        
        if analysis.get('recommendations'):
            result_parts.append(f"Recommendations: {'; '.join(analysis['recommendations'])}")
        
        result_parts.append("⚠️ This analysis is for informational purposes only. Please consult your healthcare provider for professional medical advice.")
        
        return '\n\n'.join(result_parts)