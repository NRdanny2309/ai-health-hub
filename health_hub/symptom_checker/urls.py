# symptom_checker/urls.py
from django.urls import path
from .views import SymptomCheckerView

urlpatterns = [
    path('', SymptomCheckerView.as_view(), name='symptom_checker'),
]