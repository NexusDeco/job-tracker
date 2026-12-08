from django.http import JsonResponse

from .models import Company


def health(request):
    return JsonResponse({"status": "ok"})


def companies(request):
    items = list(Company.objects.values("name", "website", "notes"))
    return JsonResponse(items, safe=False)
