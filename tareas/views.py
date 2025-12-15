from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .forms import TareaForm

# --- BASE DE DATOS EN MEMORIA ---
# Lista global que almacenará los diccionarios de tareas
TAREAS = []

@login_required
def lista_tareas(request):
    # Filtramos: Solo mostramos las tareas que pertenecen al usuario logueado
    # Usamos "list comprehension" para crear una nueva lista filtrada
    mis_tareas = [t for t in TAREAS if t['user_id'] == request.user.id]
    
    return render(request, 'tareas/lista_tareas.html', {'tareas': mis_tareas})

@login_required
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            
            # LÓGICA DE ID: 
            # Si la lista está vacía, el ID es 1.
            # Si ya tiene tareas, tomamos el ID de la última y le sumamos 1.
            nuevo_id = 1
            if len(TAREAS) > 0:
                nuevo_id = TAREAS[-1]['id'] + 1
            
            # Crear el diccionario de la tarea
            nueva_tarea = {
                'id': nuevo_id,
                'titulo': data['titulo'],
                'descripcion': data['descripcion'],
                'user_id': request.user.id  # Asignamos el dueño
            }
            
            # Guardamos en la lista global
            TAREAS.append(nueva_tarea)
            
            return redirect('lista_tareas')
    else:
        form = TareaForm()

    return render(request, 'tareas/crear_tarea.html', {'form': form})

@login_required
def detalle_tarea(request, tarea_id):
    # Buscamos la tarea específica
    tarea_encontrada = None
    
    for t in TAREAS:
        # Debe coincidir el ID de la tarea Y el usuario debe ser el dueño
        if t['id'] == tarea_id and t['user_id'] == request.user.id:
            tarea_encontrada = t
            break
            
    if tarea_encontrada is None:
        # Si no existe o no es suya, error 404
        raise Http404("La tarea no existe o no tienes permiso para verla.")

    return render(request, 'tareas/detalle_tarea.html', {'tarea': tarea_encontrada})

@login_required
def eliminar_tarea(request, tarea_id):
    # Lógica para borrar: Buscar y remover de la lista
    tarea_a_borrar = None
    
    for t in TAREAS:
        if t['id'] == tarea_id and t['user_id'] == request.user.id:
            tarea_a_borrar = t
            break
    
    if tarea_a_borrar:
        TAREAS.remove(tarea_a_borrar)
    
    return redirect('lista_tareas')