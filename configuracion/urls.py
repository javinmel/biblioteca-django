from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')), 
    
    
    path('prestamos/', include('prestamos.urls')), 
    
    path('accounts/', include('django.contrib.auth.urls')), 
]