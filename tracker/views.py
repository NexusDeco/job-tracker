from django.http import JsonResponse

from .models import Company
from .models import Application


def health(request):
    return JsonResponse({"status": "ok"})


def companies(request):
    items = list(Company.objects.values("name", "website", "notes"))
    return JsonResponse(items, safe=False)

def applications(request):
    items = list(Application.objects.values("position", "status"))
    return JsonResponse(items, safe=False)
