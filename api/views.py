from rest_framework import generics
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import UserRegisterSerializer, PatientSerializer, DoctorSerializer, PatientDoctorMappingSerializer

# 1. Authentication APIs [cite: 3, 14]
class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegisterSerializer

# 2. Patient Management APIs [cite: 3, 17]
class PatientListCreateView(generics.ListCreateAPIView):
    serializer_class = PatientSerializer
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PatientSerializer
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

# 3. Doctor Management APIs [cite: 3, 23]
class DoctorListCreateView(generics.ListCreateAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

# 4. Patient-Doctor Mapping APIs [cite: 3, 29]
class MappingListCreateView(generics.ListCreateAPIView):
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer

class MappingDetailView(generics.RetrieveDestroyAPIView):
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = PatientDoctorMappingSerializer