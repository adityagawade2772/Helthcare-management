# from django.urls import path, include
# from rest_framework import routers
# from .views import ClinicViewSet, BloodDonorViewSet, PharmacyViewSet, AmbulanceServiceViewSet, clinics_list_view
# # from .views import clinics_list_view
# # from .views import ClinicViewSet, BloodDonorViewSet, PharmacyViewSet, AmbulanceServiceViewSet, clinics_list_view


# router = routers.DefaultRouter()
# router.register(r'clinics', ClinicViewSet)
# router.register(r'blood-donors', BloodDonorViewSet)
# router.register(r'pharmacies', PharmacyViewSet)
# router.register(r'ambulances', AmbulanceServiceViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
#     path('clinics-page/', clinics_list_view, name='clinics-list-page'),
# ]


# from django.shortcuts import render

# def clinics_list_view(request):
#     return render(request, 'resources/clinics_list.html')
from django.urls import path, include
from rest_framework import routers
from .views import (
    ClinicViewSet, BloodDonorViewSet, PharmacyViewSet, AmbulanceServiceViewSet,
    clinics_list_view, blood_donors_view, pharmacies_view, ambulances_view
)

router = routers.DefaultRouter()
router.register(r'clinics', ClinicViewSet)
router.register(r'blood-donors', BloodDonorViewSet)
router.register(r'pharmacies', PharmacyViewSet)
router.register(r'ambulances', AmbulanceServiceViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('clinics-page/', clinics_list_view, name='clinics-list-page'),
    path('blood-donors-page/', blood_donors_view, name='blood-donors-page'),
    path('pharmacies-page/', pharmacies_view, name='pharmacies-page'),
    path('ambulances-page/', ambulances_view, name='ambulances-page'),
]
