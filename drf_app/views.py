from django.shortcuts import render

from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from rest_framework import viewsets 
from .serializers import ProductSerializer

# ===== HOME =====
def home(request):
    return HttpResponse("""
    <h1>Welcome to DRF Project! 🚀</h1>
    <ul>
        <li><a href='/hello/'>/hello/</a> - HTML</li>
        <li><a href='/api/hello/'>/api/hello/</a> - JSON API</li>
        <li><a href='/api/hello-class/'>/api/hello-class/</a> - Class Based View</li>
        <li><a href='/admin/'>/admin/</a> - Admin Panel</li>
    </ul>
    """)

# ===== FUNCTION BASED VIEW (Django Biasa) =====
def hello_html(request):
    return HttpResponse("<h1>Hello World from Django!</h1>")

# ===== FUNCTION BASED VIEW (DRF) =====
@api_view(['GET'])
def hello_api(request):
    return Response({
        "message": "Hello World from DRF!",
        "method": "GET"
    })

# ===== CLASS BASED VIEW (DRF) =====
class HelloAPIView(APIView):
    def get(self, request):
        return Response({
            "message": "Hello from Class Based View!",
            "method": "GET",
            "status": "success"
        })
    
    def post(self, request):
        return Response({
            "message": "Hello from Class Based View!",
            "method": "POST",
            "data": request.data
        })
    
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer