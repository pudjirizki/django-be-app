from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_app.views import home, hello_html, hello_api, HelloAPIView, ProductViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet)  # URL: /api/products/

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('hello/', hello_html, name='hello_html'),
    path('api/hello/', hello_api, name='hello_api'),
    path('api/hello-class/', HelloAPIView.as_view(), name='hello_class'),
    path('api/', include(router.urls)),
]