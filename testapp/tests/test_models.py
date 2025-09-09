from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

        self.calculator = Calculator.objects.create()
    
    def test_model_creation(self):
        self.assertIsInstance(self.calculator, Calculator)
        self.assertEqual(self.calculator.result, 0.0)
        
    def test_model_validation(self):
        pass
        
    def test_model_methods(self):
        self.assertEqual(self.calculator.add(2, 3), 5)
        self.assertEqual(self.calculator.subtract(5, 2), 3)
        self.assertEqual(self.calculator.multiply(2, 4), 8)
        self.assertEqual(self.calculator.divide(10, 2), 5)

        with self.assertRaises(ValueError) as context:
            self.calculator.divide(5, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

        self.calculator.result = 10.0
        self.assertEqual(self.calculator.get_result(), 10.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.get_result(), 0.0)