from django.contrib import admin
from .models import MedicalReport

@admin.register(MedicalReport)
class MedicalReportAdmin(admin.ModelAdmin):
    list_display = ['user', 'file_name', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'file']
    readonly_fields = ['created_at']
    
    def file_name(self, obj):
        return obj.file.name.split('/')[-1] if obj.file else 'No file'
    file_name.short_description = 'File Name'
