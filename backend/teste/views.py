import platform
import time

import django
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .models import Visit

STARTED_AT = time.monotonic()


@require_GET
def status(request):
    return JsonResponse({
        "app": "vercel-django-teste",
        "python": platform.python_version(),
        "django": django.get_version(),
        "upSeconds": int(time.monotonic() - STARTED_AT),
    })


@require_GET
def hello(request):
    return JsonResponse({"mensagem": f"Olá, {request.GET.get('nome', 'mundo')}!"})


@csrf_exempt
@require_POST
def visit(request):
    visit = Visit.objects.create()
    return JsonResponse({"visita": visit.id, "total": Visit.objects.count()})
