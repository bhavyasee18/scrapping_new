from django.http import JsonResponse
from .utils import scrape_company_data

def get_company_data(request):
    data = scrape_company_data()
    return JsonResponse(data)