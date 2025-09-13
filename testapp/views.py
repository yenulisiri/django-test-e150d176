from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoints for basic calculator operations.
    """

    def post(self, request):
        """
        Performs a calculation based on the provided data.

        Args:
            request (Request): The request object containing the numbers and operation.

        Returns:
            Response: The response object containing the result of the calculation.
        """
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')
        operation = request.data.get('operation')

        if not all([num1, num2, operation]):
            return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        result = None
        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
            result = num1 / num2
        else:
            return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

        calculation_data = {'num1': num1, 'num2': num2, 'operation': operation, 'result': result}
        serializer = CalculationSerializer(data=calculation_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves the last calculation performed.

        Returns:
            Response: The response object containing the last calculation performed.
        """
        last_calculation = Calculation.objects.last()
        if last_calculation:
            serializer = CalculationSerializer(last_calculation)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"message": "No calculations found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request):
        """
        Resets the calculator by deleting all calculations.

        Returns:
            Response: A success message if the calculator is cleared, or an error message if no calculations exist.
        """
        calculations = Calculation.objects.all()
        if calculations.exists():
            calculations.delete()
            return Response({"message": "Calculator state cleared"}, status=status.HTTP_204_NO_CONTENT)
        return Response({"message": "No calculations to clear"}, status=status.HTTP_404_NOT_FOUND)