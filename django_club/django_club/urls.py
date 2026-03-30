from django.contrib import admin
from django.urls import path, include # Certifique-se de importar o 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('members/', include('members.urls')), # Esta linha é obrigatória
]