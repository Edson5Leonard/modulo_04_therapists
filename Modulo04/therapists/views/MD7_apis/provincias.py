import requests
from django.http import JsonResponse

API_BASE_URL = "http://127.0.0.1:8001/api/v3/"

def fetch_from_api(endpoint):
    """Función auxiliar para consultar la API de módulo07"""
    try:
        response = requests.get(f"{API_BASE_URL}{endpoint}")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def api_provincias(request):
    data = fetch_from_api("provinces/")
    status = 200 if "error" not in data else 500
    return JsonResponse(data, safe=False, status=status)