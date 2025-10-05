import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from rest_framework import viewsets

from .models import Autor
from .serializers import AutorSerializer


class AutorViewSet(viewsets.ModelViewSet):
  queryset = Autor.objects.all()
  serializer_class = AutorSerializer


def home(request):
  return HttpResponse("Hello, Django")


def personalized_hello(request, name):
  return HttpResponse(f"Hello, {name}!")


def home(request):
  return HttpResponse("Hello, Django")


def post_hello(request):
  if request.method == 'POST':
    try:
      data = json.loads(request.body)
      name = data.get("name", "Guest")
      return JsonResponse({"message": f"Hello, {name}!"})
    except json.JSONDecodeError:
      return JsonResponse({"error": "Invalid JSON"}, status=400)
  else:
    return JsonResponse({"error": "POST method required"}, status=405)


def autor(request):
  return render(request, 'autor.html')
