from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculator

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'result']

class CalculationSerializer(serializers.Serializer):
    num1 = serializers.FloatField()
    num2 = serializers.FloatField()
    operation = serializers.ChoiceField(choices=['add', 'subtract', 'multiply', 'divide'])

    def validate(self, data):
        """
        Check that num2 is not zero when the operation is division.
        """
        if data['operation'] == 'divide' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data