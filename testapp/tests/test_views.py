from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
        self.calculator_url = reverse('calculator')  # Use the name from urls.py
    
    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
    
    def test_post_endpoint_add(self):
        data = {'num1': 5.0, 'num2': 2.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.0)

    def test_post_endpoint_subtract(self):
        data = {'num1': 5.0, 'num2': 2.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 3.0)

    def test_post_endpoint_multiply(self):
        data = {'num1': 5.0, 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_endpoint_divide(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Cannot divide by zero.')

    def test_post_endpoint_invalid_operation(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'invalid'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid operation')

    def test_post_endpoint_missing_field(self):
        data = {'num2': 2.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)  # Check if 'num1' is in the errors

    def test_delete_endpoint(self):
        self.calculator.result = 10.0
        self.calculator.save()
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_delete_endpoint_calculator_not_found(self):
        Calculator.objects.all().delete()
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(response.data['message'], 'Calculator not found.')