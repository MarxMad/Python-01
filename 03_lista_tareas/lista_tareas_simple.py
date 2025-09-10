#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lista de Tareas - Versión Simple
Autor: Aprendiz de Python
Descripción: Aplicación básica para gestionar una lista de tareas
"""

import json
import os
from datetime import datetime

class ListaTareas:
    """Clase para manejar una lista de tareas"""
    
    def __init__(self, archivo_tareas="tareas.json"):
        self.archivo_tareas = archivo_tareas
        self.tareas = self.cargar_tareas()
    
    def cargar_tareas(self):
        """Carga las tareas desde el archivo JSON"""
        if os.path.exists(self.archivo_tareas):
            try:
                with open(self.archivo_tareas, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                print("❌ Error al cargar las tareas. Iniciando lista vacía.")
                return []
        return []
    
    def guardar_tareas(self):
        """Guarda las tareas en el archivo JSON"""
        try:
            with open(self.archivo_tareas, 'w', encoding='utf-8') as f:
                json.dump(self.tareas, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"❌ Error al guardar las tareas: {e}")
            return False
    
    def mostrar_menu(self):
        """Muestra el menú principal"""
        print("\n" + "="*50)
        print("📝 LISTA DE TAREAS 📝")
        print("="*50)
        print("1. Ver todas las tareas")
        print("2. Agregar nueva tarea")
        print("3. Marcar tarea como completada")
        print("4. Eliminar tarea")
        print("5. Buscar tareas")
        print("6. Estadísticas")
        print("7. Salir")
        print("="*50)
    
    def mostrar_tareas(self, tareas_filtradas=None):
        """Muestra las tareas en pantalla"""
        tareas_a_mostrar = tareas_filtradas if tareas_filtradas is not None else self.tareas
        
        if not tareas_a_mostrar:
            print("📭 No hay tareas para mostrar")
            return
        
        print(f"\n📋 TAREAS ({len(tareas_a_mostrar)} tareas):")
        print("-" * 60)
        
        for i, tarea in enumerate(tareas_a_mostrar, 1):
            estado = "✅" if tarea.get('completada', False) else "⏳"
            prioridad = tarea.get('prioridad', 'Normal')
            fecha = tarea.get('fecha_creacion', 'Desconocida')
            
            print(f"{i}. {estado} {tarea['descripcion']}")
            print(f"   📅 Fecha: {fecha}")
            print(f"   🎯 Prioridad: {prioridad}")
            if tarea.get('completada', False):
                fecha_completada = tarea.get('fecha_completada', 'Desconocida')
                print(f"   ✅ Completada: {fecha_completada}")
            print()
    
    def agregar_tarea(self):
        """Agrega una nueva tarea"""
        print("\n➕ AGREGAR NUEVA TAREA")
        print("-" * 30)
        
        descripcion = input("📝 Descripción de la tarea: ").strip()
        if not descripcion:
            print("❌ La descripción no puede estar vacía")
            return
        
        # Seleccionar prioridad
        print("\n🎯 Prioridad:")
        print("1. Baja")
        print("2. Normal")
        print("3. Alta")
        print("4. Urgente")
        
        while True:
            try:
                opcion_prioridad = int(input("Selecciona prioridad (1-4): "))
                prioridades = {1: "Baja", 2: "Normal", 3: "Alta", 4: "Urgente"}
                if opcion_prioridad in prioridades:
                    prioridad = prioridades[opcion_prioridad]
                    break
                else:
                    print("❌ Selecciona una opción válida (1-4)")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Crear nueva tarea
        nueva_tarea = {
            "id": len(self.tareas) + 1,
            "descripcion": descripcion,
            "prioridad": prioridad,
            "completada": False,
            "fecha_creacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.tareas.append(nueva_tarea)
        
        if self.guardar_tareas():
            print(f"✅ Tarea agregada exitosamente: '{descripcion}'")
        else:
            print("❌ Error al guardar la tarea")
    
    def marcar_completada(self):
        """Marca una tarea como completada"""
        if not self.tareas:
            print("📭 No hay tareas para marcar")
            return
        
        print("\n✅ MARCAR TAREA COMO COMPLETADA")
        print("-" * 40)
        
        # Mostrar tareas pendientes
        tareas_pendientes = [t for t in self.tareas if not t.get('completada', False)]
        if not tareas_pendientes:
            print("🎉 ¡Todas las tareas están completadas!")
            return
        
        print("Tareas pendientes:")
        for i, tarea in enumerate(tareas_pendientes, 1):
            print(f"{i}. {tarea['descripcion']} ({tarea.get('prioridad', 'Normal')})")
        
        try:
            indice = int(input("\nSelecciona el número de tarea: ")) - 1
            if 0 <= indice < len(tareas_pendientes):
                tarea_seleccionada = tareas_pendientes[indice]
                tarea_seleccionada['completada'] = True
                tarea_seleccionada['fecha_completada'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                if self.guardar_tareas():
                    print(f"✅ Tarea completada: '{tarea_seleccionada['descripcion']}'")
                else:
                    print("❌ Error al guardar los cambios")
            else:
                print("❌ Número de tarea inválido")
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def eliminar_tarea(self):
        """Elimina una tarea de la lista"""
        if not self.tareas:
            print("📭 No hay tareas para eliminar")
            return
        
        print("\n🗑️ ELIMINAR TAREA")
        print("-" * 25)
        
        # Mostrar todas las tareas
        for i, tarea in enumerate(self.tareas, 1):
            estado = "✅" if tarea.get('completada', False) else "⏳"
            print(f"{i}. {estado} {tarea['descripcion']}")
        
        try:
            indice = int(input("\nSelecciona el número de tarea a eliminar: ")) - 1
            if 0 <= indice < len(self.tareas):
                tarea_eliminada = self.tareas.pop(indice)
                if self.guardar_tareas():
                    print(f"🗑️ Tarea eliminada: '{tarea_eliminada['descripcion']}'")
                else:
                    print("❌ Error al guardar los cambios")
            else:
                print("❌ Número de tarea inválido")
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def buscar_tareas(self):
        """Busca tareas por descripción"""
        if not self.tareas:
            print("📭 No hay tareas para buscar")
            return
        
        print("\n🔍 BUSCAR TAREAS")
        print("-" * 20)
        
        termino = input("Ingresa el término de búsqueda: ").strip().lower()
        if not termino:
            print("❌ El término de búsqueda no puede estar vacío")
            return
        
        tareas_encontradas = []
        for tarea in self.tareas:
            if termino in tarea['descripcion'].lower():
                tareas_encontradas.append(tarea)
        
        if tareas_encontradas:
            print(f"\n🔍 Se encontraron {len(tareas_encontradas)} tarea(s):")
            self.mostrar_tareas(tareas_encontradas)
        else:
            print(f"❌ No se encontraron tareas con el término '{termino}'")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de las tareas"""
        if not self.tareas:
            print("📭 No hay tareas para mostrar estadísticas")
            return
        
        total_tareas = len(self.tareas)
        tareas_completadas = len([t for t in self.tareas if t.get('completada', False)])
        tareas_pendientes = total_tareas - tareas_completadas
        
        print("\n📊 ESTADÍSTICAS")
        print("-" * 20)
        print(f"📝 Total de tareas: {total_tareas}")
        print(f"✅ Completadas: {tareas_completadas}")
        print(f"⏳ Pendientes: {tareas_pendientes}")
        
        if total_tareas > 0:
            porcentaje = (tareas_completadas / total_tareas) * 100
            print(f"📈 Progreso: {porcentaje:.1f}%")
        
        # Estadísticas por prioridad
        prioridades = {}
        for tarea in self.tareas:
            prioridad = tarea.get('prioridad', 'Normal')
            prioridades[prioridad] = prioridades.get(prioridad, 0) + 1
        
        print("\n🎯 Por prioridad:")
        for prioridad, cantidad in prioridades.items():
            print(f"   {prioridad}: {cantidad} tareas")
    
    def ejecutar(self):
        """Ejecuta la aplicación principal"""
        print("📝 ¡BIENVENIDO A TU LISTA DE TAREAS! 📝")
        print("Desarrollado en Python 🐍")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-7): ")
                
                if opcion == "1":
                    self.mostrar_tareas()
                elif opcion == "2":
                    self.agregar_tarea()
                elif opcion == "3":
                    self.marcar_completada()
                elif opcion == "4":
                    self.eliminar_tarea()
                elif opcion == "5":
                    self.buscar_tareas()
                elif opcion == "6":
                    self.mostrar_estadisticas()
                elif opcion == "7":
                    print("\n👋 ¡Gracias por usar la Lista de Tareas! ¡Hasta luego! 👋")
                    break
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-7")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar la aplicación
if __name__ == "__main__":
    app = ListaTareas()
    app.ejecutar()
