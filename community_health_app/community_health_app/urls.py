from django.contrib import admin
from django.urls import path, include
from resources.views import (
    home_view,
    clinics_list_view,
    blood_donors_view,
    pharmacies_view,
    ambulances_view,
    contact_view
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('resources.urls')),

    path('', home_view, name='home'),  # Home page "/"
    path('clinics-page/', clinics_list_view, name='clinics-list-page'),
    path('blood-donors-page/', blood_donors_view, name='blood-donors-page'),
    path('pharmacies-page/', pharmacies_view, name='pharmacies-page'),
    path('ambulances-page/', ambulances_view, name='ambulances-page'),
    path('contact/', contact_view, name='contact-page'),
]
