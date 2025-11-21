from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Clinic, BloodDonor, Pharmacy, AmbulanceService
from .serializers import ClinicSerializer, BloodDonorSerializer, PharmacySerializer, AmbulanceServiceSerializer

class ClinicViewSet(viewsets.ModelViewSet):
    queryset = Clinic.objects.all()
    serializer_class = ClinicSerializer

class BloodDonorViewSet(viewsets.ModelViewSet):
    queryset = BloodDonor.objects.all()
    serializer_class = BloodDonorSerializer

class PharmacyViewSet(viewsets.ModelViewSet):
    queryset = Pharmacy.objects.all()
    serializer_class = PharmacySerializer

class AmbulanceServiceViewSet(viewsets.ModelViewSet):
    queryset = AmbulanceService.objects.all()
    serializer_class = AmbulanceServiceSerializer



from django.shortcuts import render

def home_view(request):
    return render(request, 'resources/home.html')

def clinics_list_view(request):
    return render(request, 'resources/clinics_list.html')

def blood_donors_view(request):
    return render(request, 'resources/blood_donors.html')

def pharmacies_view(request):
    return render(request, 'resources/pharmacies.html')

def ambulances_view(request):
    return render(request, 'resources/ambulances.html')

def contact_view(request):
    return render(request, 'resources/contact.html')
