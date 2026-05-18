from django.urls import path
from .views import get_company_data

urlpatterns = [
    path('company/', get_company_data),
]