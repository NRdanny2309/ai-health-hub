"""Tests for report analyzer app."""
import pytest
import os
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
import io
from .models import MedicalReport


def create_test_image():
    """Create a simple test image."""
    image = Image.new('RGB', (100, 100), color='white')
    img_io = io.BytesIO()
    image.save(img_io, format='PNG')
    img_io.seek(0)
    return SimpleUploadedFile(
        name='test_report.png',
        content=img_io.read(),
        content_type='image/png'
    )


@pytest.mark.django_db
class TestReportAnalyzerView:
    """Test report analyzer views."""
    
    def test_analyzer_get_authenticated(self, authenticated_client):
        """Test GET request to analyzer page when authenticated."""
        url = reverse('report_analyzer')
        response = authenticated_client.get(url)
        
        assert response.status_code == 200
        assert 'recent_reports' in response.context
    
    def test_analyzer_get_unauthenticated(self, client):
        """Test GET request to analyzer page when not authenticated."""
        url = reverse('report_analyzer')
        response = client.get(url)
        
        # Should still work but without recent reports
        assert response.status_code == 200
    
    @pytest.mark.integration
    def test_upload_report_success(self, authenticated_client):
        """Test successful report upload and analysis."""
        url = reverse('report_analyzer')
        test_image = create_test_image()
        
        response = authenticated_client.post(
            url,
            {'report': test_image},
            format='multipart'
        )
        
        # Should redirect or return 200
        assert response.status_code in [200, 302]
        
        # Report should be saved
        assert MedicalReport.objects.filter(user=authenticated_client.session['_auth_user_id']).exists()
    
    def test_upload_without_file(self, authenticated_client):
        """Test upload without file."""
        url = reverse('report_analyzer')
        response = authenticated_client.post(url, {})
        
        # Should return with error
        assert response.status_code == 200
        
        # No report should be created
        assert MedicalReport.objects.count() == 0
    
    def test_upload_invalid_file_type(self, authenticated_client):
        """Test upload with invalid file type."""
        url = reverse('report_analyzer')
        invalid_file = SimpleUploadedFile(
            name='test.txt',
            content=b'This is a text file',
            content_type='text/plain'
        )
        
        response = authenticated_client.post(
            url,
            {'report': invalid_file},
            format='multipart'
        )
        
        # Should return with error
        assert response.status_code == 200
        
        # No report should be created
        assert MedicalReport.objects.count() == 0
    
    def test_upload_file_too_large(self, authenticated_client):
        """Test upload with file exceeding size limit."""
        url = reverse('report_analyzer')
        
        # Create a large file (>10MB)
        large_content = b'x' * (11 * 1024 * 1024)
        large_file = SimpleUploadedFile(
            name='large_report.pdf',
            content=large_content,
            content_type='application/pdf'
        )
        
        response = authenticated_client.post(
            url,
            {'report': large_file},
            format='multipart'
        )
        
        # Should return with error
        assert response.status_code == 200
        
        # No report should be created
        assert MedicalReport.objects.count() == 0


@pytest.mark.django_db
class TestMedicalReportModel:
    """Test MedicalReport model."""
    
    def test_create_report(self, test_user):
        """Test creating a medical report."""
        report = MedicalReport.objects.create(
            user=test_user,
            file='reports/test.pdf',
            analysis='Test analysis result'
        )
        
        assert report.user == test_user
        assert report.analysis == 'Test analysis result'
        assert report.created_at is not None
    
    def test_report_without_user(self):
        """Test creating a report without user (anonymous)."""
        report = MedicalReport.objects.create(
            user=None,
            file='reports/test.pdf',
            analysis='Test analysis'
        )
        
        assert report.user is None
        assert report.analysis == 'Test analysis'
