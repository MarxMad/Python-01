# 📝 Lista de Tareas en Python

## Descripción
Proyecto de Python que implementa una aplicación completa para gestionar tareas con funcionalidades avanzadas como categorías, prioridades, fechas límite y persistencia de datos.

## Archivos

### `lista_tareas_simple.py`
Versión básica con:
- Gestión básica de tareas (agregar, completar, eliminar)
- Sistema de prioridades
- Búsqueda simple
- Estadísticas básicas
- Persistencia en JSON

### `lista_tareas_avanzada.py`
Versión avanzada con:
- Clases y objetos (Tarea, ListaTareasAvanzada)
- Categorías personalizables
- Etiquetas
- Fechas límite con validación
- Filtrado avanzado
- Estadísticas detalladas
- Exportación/Importación
- Notas en tareas

## Conceptos de Python Aprendidos

### 1. Clases y Objetos
```python
class Tarea:
    def __init__(self, descripcion, prioridad="Normal"):
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.completada = False
```

### 2. Manejo de Archivos JSON
```python
import json
with open('tareas.json', 'w') as f:
    json.dump(tareas, f, ensure_ascii=False, indent=2)
```

### 3. Manejo de Fechas
```python
from datetime import datetime, timedelta
fecha_actual = datetime.now()
fecha_limite = datetime.strptime("2024-12-31", "%Y-%m-%d")
```

### 4. Validación de Datos
```python
def validar_prioridad(prioridad):
    prioridades_validas = ["Baja", "Normal", "Alta", "Urgente"]
    return prioridad in prioridades_validas
```

### 5. Filtrado y Búsqueda
```python
tareas_pendientes = [t for t in tareas if not t.completada]
tareas_altas = [t for t in tareas if t.prioridad == "Alta"]
```

### 6. Persistencia de Datos
```python
def cargar_tareas(self):
    if os.path.exists(self.archivo_tareas):
        with open(self.archivo_tareas, 'r') as f:
            return json.load(f)
    return []
```

## Funcionalidades

### Básicas
- ✅ Agregar tareas
- ✅ Marcar como completadas
- ✅ Eliminar tareas
- ✅ Ver todas las tareas
- ✅ Búsqueda simple
- ✅ Estadísticas básicas

### Avanzadas
- 📂 Categorías personalizables
- 🏷️ Sistema de etiquetas
- ⏰ Fechas límite
- 🔍 Filtrado avanzado
- 📊 Estadísticas detalladas
- 📤 Exportación/Importación
- 📝 Notas en tareas
- 🚨 Detección de tareas vencidas

## Cómo Ejecutar

```bash
# Versión simple
python3 lista_tareas_simple.py

# Versión avanzada
python3 lista_tareas_avanzada.py
```

## Estructura de Datos

### Tarea Simple
```json
{
  "id": 1,
  "descripcion": "Estudiar Python",
  "prioridad": "Alta",
  "completada": false,
  "fecha_creacion": "2024-01-15 10:30:00"
}
```

### Tarea Avanzada
```json
{
  "id": 1,
  "descripcion": "Estudiar Python",
  "prioridad": "Alta",
  "categoria": "Estudio",
  "completada": false,
  "fecha_creacion": "2024-01-15 10:30:00",
  "fecha_limite": "2024-12-31",
  "fecha_completada": null,
  "notas": "Repasar conceptos básicos",
  "etiquetas": ["programacion", "python"]
}
```

## Características Técnicas

- ✅ **Persistencia**: Datos guardados en archivos JSON
- ✅ **Validación**: Validación robusta de entrada
- ✅ **Manejo de errores**: Try-catch para operaciones de archivo
- ✅ **Interfaz amigable**: Menús claros y emojis
- ✅ **Modularidad**: Código organizado en clases y métodos
- ✅ **Extensibilidad**: Fácil agregar nuevas funcionalidades

## Próximas Mejoras

- 🔔 Notificaciones de tareas próximas a vencer
- 📱 Interfaz gráfica con tkinter
- 🌐 Versión web con Flask
- 📊 Gráficos de productividad
- 🔄 Sincronización en la nube
- 👥 Colaboración en tareas

## Aprendizaje

Este proyecto enseña conceptos importantes de Python:
- Programación orientada a objetos
- Manejo de archivos y persistencia
- Validación y manejo de errores
- Estructuras de datos complejas
- Algoritmos de búsqueda y filtrado
