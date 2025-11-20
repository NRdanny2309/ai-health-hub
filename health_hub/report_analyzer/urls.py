from django.urls import path
from .views import ReportAnalyzerView

urlpatterns = [
    path('', ReportAnalyzerView.as_view(), name='report_analyzer'),
]