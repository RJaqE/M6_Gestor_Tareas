from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Incluimos las URLs de nuestra app 'tareas'
    # Al dejarlo vacío (''), la lista de tareas será la página de inicio.
    path('', include('tareas.urls')),
    
    # IMPORTANTE: Esto habilita las rutas de login/logout por defecto de Django
    # (login, logout, password_change, etc.)
    path('accounts/', include('django.contrib.auth.urls')), 
]