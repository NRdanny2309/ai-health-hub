from django.contrib import admin
from .models import SymptomLog

@admin.register(SymptomLog)
class SymptomLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'symptoms_preview', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'symptoms']
    readonly_fields = ['created_at']
    
    def symptoms_preview(self, obj):
        return obj.symptoms[:50] + "..." if len(obj.symptoms) > 50 else obj.symptoms
    symptoms_preview.short_description = 'Symptoms'
