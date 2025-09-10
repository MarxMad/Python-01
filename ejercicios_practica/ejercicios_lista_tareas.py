#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejercicios de Práctica - Lista de Tareas
Autor: Aprendiz de Python
Descripción: Ejercicios para practicar conceptos de manejo de datos y persistencia
"""

import json
import os
from datetime import datetime, timedelta

# ========================================
# EJERCICIO 1: Manejo de Archivos JSON
# ========================================
print("📁 EJERCICIO 1: Manejo de Archivos JSON")
print("-" * 50)

def crear_datos_ejemplo():
    """Crea datos de ejemplo para practicar"""
    return {
        "tareas": [
            {
                "id": 1,
                "descripcion": "Estudiar Python",
                "prioridad": "Alta",
                "completada": False,
                "fecha_creacion": "2024-01-15 10:30:00"
            },
            {
                "id": 2,
                "descripcion": "Hacer ejercicio",
                "prioridad": "Normal",
                "completada": True,
                "fecha_creacion": "2024-01-14 08:00:00",
                "fecha_completada": "2024-01-15 18:00:00"
            }
        ],
        "categorias": ["Trabajo", "Personal", "Estudio"],
        "estadisticas": {
            "total_tareas": 2,
            "completadas": 1,
            "pendientes": 1
        }
    }

def guardar_datos_json(datos, archivo="datos_ejemplo.json"):
    """Guarda datos en un archivo JSON"""
    try:
        with open(archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        print(f"✅ Datos guardados en '{archivo}'")
        return True
    except Exception as e:
        print(f"❌ Error al guardar: {e}")
        return False

def cargar_datos_json(archivo="datos_ejemplo.json"):
    """Carga datos desde un archivo JSON"""
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        print(f"✅ Datos cargados desde '{archivo}'")
        return datos
    except FileNotFoundError:
        print(f"❌ Archivo '{archivo}' no encontrado")
        return None
    except Exception as e:
        print(f"❌ Error al cargar: {e}")
        return None

# Probar manejo de JSON
datos_ejemplo = crear_datos_ejemplo()
guardar_datos_json(datos_ejemplo)
datos_cargados = cargar_datos_json()

# ========================================
# EJERCICIO 2: Clases y Objetos
# ========================================
print("\n🏗️ EJERCICIO 2: Clases y Objetos")
print("-" * 50)

class TareaSimple:
    """Clase simple para representar una tarea"""
    
    def __init__(self, descripcion, prioridad="Normal"):
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.completada = False
        self.fecha_creacion = datetime.now()
    
    def marcar_completada(self):
        """Marca la tarea como completada"""
        self.completada = True
        self.fecha_completada = datetime.now()
    
    def __str__(self):
        """Representación en string de la tarea"""
        estado = "✅" if self.completada else "⏳"
        return f"{estado} {self.descripcion} ({self.prioridad})"
    
    def to_dict(self):
        """Convierte la tarea a diccionario"""
        return {
            "descripcion": self.descripcion,
            "prioridad": self.prioridad,
            "completada": self.completada,
            "fecha_creacion": self.fecha_creacion.strftime("%Y-%m-%d %H:%M:%S"),
            "fecha_completada": self.fecha_completada.strftime("%Y-%m-%d %H:%M:%S") if self.completada else None
        }

# Crear tareas de ejemplo
tarea1 = TareaSimple("Aprender Python", "Alta")
tarea2 = TareaSimple("Hacer la compra", "Normal")
tarea3 = TareaSimple("Llamar al médico", "Baja")

print("Tareas creadas:")
print(tarea1)
print(tarea2)
print(tarea3)

# Marcar una tarea como completada
tarea1.marcar_completada()
print(f"\nDespués de completar la primera tarea:")
print(tarea1)

# ========================================
# EJERCICIO 3: Listas y Filtrado
# ========================================
print("\n📋 EJERCICIO 3: Listas y Filtrado")
print("-" * 50)

def filtrar_tareas_por_prioridad(tareas, prioridad):
    """Filtra tareas por prioridad"""
    return [tarea for tarea in tareas if tarea.prioridad == prioridad]

def filtrar_tareas_pendientes(tareas):
    """Filtra solo las tareas pendientes"""
    return [tarea for tarea in tareas if not tarea.completada]

def filtrar_tareas_completadas(tareas):
    """Filtra solo las tareas completadas"""
    return [tarea for tarea in tareas if tarea.completada]

def buscar_tareas_por_texto(tareas, texto):
    """Busca tareas que contengan un texto específico"""
    return [tarea for tarea in tareas if texto.lower() in tarea.descripcion.lower()]

# Crear lista de tareas
tareas = [tarea1, tarea2, tarea3]

print("Todas las tareas:")
for tarea in tareas:
    print(f"  {tarea}")

print("\nTareas de prioridad Alta:")
tareas_altas = filtrar_tareas_por_prioridad(tareas, "Alta")
for tarea in tareas_altas:
    print(f"  {tarea}")

print("\nTareas pendientes:")
tareas_pendientes = filtrar_tareas_pendientes(tareas)
for tarea in tareas_pendientes:
    print(f"  {tarea}")

print("\nTareas que contienen 'Python':")
tareas_python = buscar_tareas_por_texto(tareas, "Python")
for tarea in tareas_python:
    print(f"  {tarea}")

# ========================================
# EJERCICIO 4: Manejo de Fechas
# ========================================
print("\n📅 EJERCICIO 4: Manejo de Fechas")
print("-" * 50)

def calcular_dias_diferencia(fecha1, fecha2):
    """Calcula la diferencia en días entre dos fechas"""
    return (fecha2 - fecha1).days

def es_fecha_pasada(fecha):
    """Verifica si una fecha ya pasó"""
    return fecha < datetime.now()

def agregar_dias_a_fecha(fecha, dias):
    """Agrega días a una fecha"""
    return fecha + timedelta(days=dias)

# Ejemplos con fechas
fecha_creacion = datetime(2024, 1, 15, 10, 30, 0)
fecha_actual = datetime.now()

print(f"Fecha de creación: {fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Fecha actual: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")

dias_diferencia = calcular_dias_diferencia(fecha_creacion, fecha_actual)
print(f"Días de diferencia: {dias_diferencia}")

fecha_futura = agregar_dias_a_fecha(fecha_creacion, 7)
print(f"Fecha + 7 días: {fecha_futura.strftime('%Y-%m-%d %H:%M:%S')}")

# ========================================
# EJERCICIO 5: Estadísticas y Análisis
# ========================================
print("\n📊 EJERCICIO 5: Estadísticas y Análisis")
print("-" * 50)

def calcular_estadisticas_tareas(tareas):
    """Calcula estadísticas de una lista de tareas"""
    total = len(tareas)
    completadas = len([t for t in tareas if t.completada])
    pendientes = total - completadas
    
    # Estadísticas por prioridad
    prioridades = {}
    for tarea in tareas:
        prioridad = tarea.prioridad
        prioridades[prioridad] = prioridades.get(prioridad, 0) + 1
    
    # Calcular porcentaje de completadas
    porcentaje_completadas = (completadas / total * 100) if total > 0 else 0
    
    return {
        "total": total,
        "completadas": completadas,
        "pendientes": pendientes,
        "porcentaje_completadas": porcentaje_completadas,
        "por_prioridad": prioridades
    }

def mostrar_estadisticas(estadisticas):
    """Muestra las estadísticas de forma legible"""
    print(f"📝 Total de tareas: {estadisticas['total']}")
    print(f"✅ Completadas: {estadisticas['completadas']}")
    print(f"⏳ Pendientes: {estadisticas['pendientes']}")
    print(f"📈 Porcentaje completadas: {estadisticas['porcentaje_completadas']:.1f}%")
    
    print("\n🎯 Por prioridad:")
    for prioridad, cantidad in estadisticas['por_prioridad'].items():
        print(f"   {prioridad}: {cantidad} tareas")

# Calcular y mostrar estadísticas
estadisticas = calcular_estadisticas_tareas(tareas)
mostrar_estadisticas(estadisticas)

# ========================================
# EJERCICIO 6: Validación de Datos
# ========================================
print("\n✅ EJERCICIO 6: Validación de Datos")
print("-" * 50)

def validar_prioridad(prioridad):
    """Valida que la prioridad sea válida"""
    prioridades_validas = ["Baja", "Normal", "Alta", "Urgente"]
    return prioridad in prioridades_validas

def validar_descripcion(descripcion):
    """Valida que la descripción sea válida"""
    return len(descripcion.strip()) > 0 and len(descripcion.strip()) <= 200

def validar_fecha(fecha_str):
    """Valida que una fecha en formato string sea válida"""
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def crear_tarea_validada(descripcion, prioridad, fecha_limite=None):
    """Crea una tarea validando todos los datos"""
    errores = []
    
    if not validar_descripcion(descripcion):
        errores.append("Descripción inválida (debe tener entre 1 y 200 caracteres)")
    
    if not validar_prioridad(prioridad):
        errores.append(f"Prioridad inválida (debe ser: Baja, Normal, Alta, Urgente)")
    
    if fecha_limite and not validar_fecha(fecha_limite):
        errores.append("Fecha límite inválida (formato: YYYY-MM-DD)")
    
    if errores:
        print("❌ Errores de validación:")
        for error in errores:
            print(f"   - {error}")
        return None
    
    return TareaSimple(descripcion, prioridad)

# Probar validación
print("Probando validación de datos:")

# Tarea válida
tarea_valida = crear_tarea_validada("Estudiar Python", "Alta", "2024-12-31")
if tarea_valida:
    print(f"✅ Tarea válida creada: {tarea_valida}")

# Tarea con errores
tarea_invalida = crear_tarea_validada("", "PrioridadInvalida", "fecha-mal-formato")
if not tarea_invalida:
    print("❌ Tarea inválida no fue creada (correcto)")

# ========================================
# EJERCICIO 7: Búsqueda Avanzada
# ========================================
print("\n🔍 EJERCICIO 7: Búsqueda Avanzada")
print("-" * 50)

def buscar_tareas_avanzada(tareas, criterios):
    """Busca tareas usando múltiples criterios"""
    resultados = tareas.copy()
    
    # Filtrar por prioridad si se especifica
    if criterios.get('prioridad'):
        resultados = [t for t in resultados if t.prioridad == criterios['prioridad']]
    
    # Filtrar por estado si se especifica
    if criterios.get('completada') is not None:
        resultados = [t for t in resultados if t.completada == criterios['completada']]
    
    # Filtrar por texto si se especifica
    if criterios.get('texto'):
        texto = criterios['texto'].lower()
        resultados = [t for t in resultados if texto in t.descripcion.lower()]
    
    return resultados

def ordenar_tareas(tareas, criterio='fecha'):
    """Ordena tareas por diferentes criterios"""
    if criterio == 'fecha':
        return sorted(tareas, key=lambda t: t.fecha_creacion)
    elif criterio == 'prioridad':
        orden_prioridad = {"Baja": 1, "Normal": 2, "Alta": 3, "Urgente": 4}
        return sorted(tareas, key=lambda t: orden_prioridad.get(t.prioridad, 0))
    elif criterio == 'descripcion':
        return sorted(tareas, key=lambda t: t.descripcion.lower())
    else:
        return tareas

# Probar búsqueda avanzada
print("Búsqueda por prioridad 'Alta':")
criterios = {'prioridad': 'Alta'}
tareas_altas = buscar_tareas_avanzada(tareas, criterios)
for tarea in tareas_altas:
    print(f"  {tarea}")

print("\nBúsqueda por tareas completadas:")
criterios = {'completada': True}
tareas_completadas = buscar_tareas_avanzada(tareas, criterios)
for tarea in tareas_completadas:
    print(f"  {tarea}")

print("\nTareas ordenadas por prioridad:")
tareas_ordenadas = ordenar_tareas(tareas, 'prioridad')
for tarea in tareas_ordenadas:
    print(f"  {tarea}")

# ========================================
# EJERCICIO 8: Persistencia de Datos
# ========================================
print("\n💾 EJERCICIO 8: Persistencia de Datos")
print("-" * 50)

class GestorTareas:
    """Clase para gestionar la persistencia de tareas"""
    
    def __init__(self, archivo="tareas_practica.json"):
        self.archivo = archivo
        self.tareas = []
    
    def cargar_tareas(self):
        """Carga tareas desde archivo"""
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                    self.tareas = [TareaSimple(t['descripcion'], t['prioridad']) for t in datos.get('tareas', [])]
                print(f"✅ {len(self.tareas)} tareas cargadas")
            except Exception as e:
                print(f"❌ Error al cargar: {e}")
        else:
            print("📭 No hay archivo de tareas, iniciando vacío")
    
    def guardar_tareas(self):
        """Guarda tareas en archivo"""
        try:
            datos = {
                'tareas': [tarea.to_dict() for tarea in self.tareas],
                'fecha_guardado': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            with open(self.archivo, 'w', encoding='utf-8') as f:
                json.dump(datos, f, ensure_ascii=False, indent=2)
            print(f"✅ {len(self.tareas)} tareas guardadas")
            return True
        except Exception as e:
            print(f"❌ Error al guardar: {e}")
            return False
    
    def agregar_tarea(self, descripcion, prioridad="Normal"):
        """Agrega una nueva tarea"""
        tarea = TareaSimple(descripcion, prioridad)
        self.tareas.append(tarea)
        print(f"✅ Tarea agregada: {tarea}")
    
    def mostrar_tareas(self):
        """Muestra todas las tareas"""
        if not self.tareas:
            print("📭 No hay tareas")
            return
        
        print(f"\n📋 TAREAS ({len(self.tareas)} tareas):")
        for i, tarea in enumerate(self.tareas, 1):
            print(f"{i}. {tarea}")

# Probar persistencia
gestor = GestorTareas()
gestor.cargar_tareas()

# Agregar algunas tareas
gestor.agregar_tarea("Practicar Python", "Alta")
gestor.agregar_tarea("Leer documentación", "Normal")
gestor.agregar_tarea("Hacer ejercicios", "Baja")

gestor.mostrar_tareas()
gestor.guardar_tareas()

print("\n🎉 ¡Ejercicios completados! ¡Buen trabajo! 🎉")
