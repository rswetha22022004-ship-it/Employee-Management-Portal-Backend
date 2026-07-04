from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer
from .utils import generate_employee_qr

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx['request'] = self.request
        return ctx

    def perform_create(self, serializer):
        employee = serializer.save()
        generate_employee_qr(employee)

    @action(detail=True, methods=['post'], url_path='generate-qr')
    def generate_qr(self, request, pk=None):
        employee = self.get_object()
        generate_employee_qr(employee)
        serializer = self.get_serializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)
