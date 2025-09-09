from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
        
    def test_calculator_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(self.calculator.result, 10.0)

    def test_calculation_serializer_valid_data(self):
        data = {'num1': 5.0, 'num2': 2.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['num1'], 5.0)
        self.assertEqual(serializer.validated_data['num2'], 2.0)
        self.assertEqual(serializer.validated_data['operation'], 'add')
            
    def test_calculation_serializer_invalid_data(self):
        data = {'num1': 5.0, 'num2': 0.0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Cannot divide by zero.", serializer.errors['non_field_errors'])

    def test_calculation_serializer_missing_field(self):
        data = {'num2': 2.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("This field is required.", serializer.errors['num1'])

    def test_calculator_serializer_invalid_data(self):
        data = {'result': 'abc'}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('A valid number is required.', serializer.errors['result'])