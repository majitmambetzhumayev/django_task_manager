import pytest
from django.urls import reverse
from django.contrib.auth.models import User

@pytest.mark.django_db
class TestRegisterView:
    def test_register_success(self, client):
        data = {
            'username': 'newuser',
            'email': 'test@test.com',
            'password1': 'ComplexPass123!',
            'password2': 'ComplexPass123!'
        }
        
        response = client.post(reverse('register'), data)
        assert response.status_code == 302  # Redirect to login
        assert User.objects.filter(username='newuser').exists()
    
    def test_register_password_mismatch(self, client):
        data = {
            'username': 'newuser',
            'email': 'test@test.com',
            'password1': 'Pass123!',
            'password2': 'DifferentPass123!'
        }
        
        response = client.post(reverse('register'), data)
        assert response.status_code == 200  # Stay on form
        assert not User.objects.filter(username='newuser').exists()