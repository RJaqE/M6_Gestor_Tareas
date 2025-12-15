from django.urls import path
from . import views

# El 'name' es vital para usar {% url 'nombre' %} en las plantillas más adelante
urlpatterns = [
    # Ruta principal: Muestra la lista de tareas
    path('', views.lista_tareas, name='lista_tareas'),
    
    # Ruta para crear: /crear/
    path('crear/', views.crear_tarea, name='crear_tarea'),
    
    # Ruta para detalle: /detalle/1/ 
    # <int:tarea_id> captura el número de la URL y lo pasa a la vista como 'tarea_id'
    path('detalle/<int:tarea_id>/', views.detalle_tarea, name='detalle_tarea'),
    
    # Ruta para eliminar: /eliminar/1/
    path('eliminar/<int:tarea_id>/', views.eliminar_tarea, name='eliminar_tarea'),
]