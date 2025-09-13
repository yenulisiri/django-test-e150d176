from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'multiply',
            'result': 50.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        

    def test_calculation_serializer_invalid_data(self):
        """Test serializer with invalid data (e.g., missing required field)."""
        data = {
            'num1': 10.0,
            'num2': 'abc',  # Invalid data for num2
            'operation': 'multiply',
            'result': 50.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors) #check if the error message exists for num2