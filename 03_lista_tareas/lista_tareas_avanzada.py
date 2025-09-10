#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lista de Tareas - Versión Avanzada
Autor: Aprendiz de Python
Descripción: Aplicación avanzada para gestionar tareas con categorías, fechas límite y más funcionalidades
"""

import json
import os
from datetime import datetime, timedelta
import re

class Tarea:
    """Clase que representa una tarea individual"""
    
    def __init__(self, descripcion, prioridad="Normal", categoria="General", fecha_limite=None):
        self.id = None
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.categoria = categoria
        self.completada = False
        self.fecha_creacion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.fecha_limite = fecha_limite
        self.fecha_completada = None
        self.notas = ""
        self.etiquetas = []
    
    def to_dict(self):
        """Convierte la tarea a diccionario para guardar en JSON"""
        return {
            "id": self.id,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad,
            "categoria": self.categoria,
            "completada": self.completada,
            "fecha_creacion": self.fecha_creacion,
            "fecha_limite": self.fecha_limite,
            "fecha_completada": self.fecha_completada,
            "notas": self.notas,
            "etiquetas": self.etiquetas
        }
    
    @classmethod
    def from_dict(cls, data):
        """Crea una tarea desde un diccionario"""
        tarea = cls(
            data["descripcion"],
            data.get("prioridad", "Normal"),
            data.get("categoria", "General"),
            data.get("fecha_limite")
        )
        tarea.id = data.get("id")
        tarea.completada = data.get("completada", False)
        tarea.fecha_creacion = data.get("fecha_creacion")
        tarea.fecha_completada = data.get("fecha_completada")
        tarea.notas = data.get("notas", "")
        tarea.etiquetas = data.get("etiquetas", [])
        return tarea
    
    def marcar_completada(self):
        """Marca la tarea como completada"""
        self.completada = True
        self.fecha_completada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def es_vencida(self):
        """Verifica si la tarea está vencida"""
        if not self.fecha_limite or self.completada:
            return False
        try:
            fecha_limite = datetime.strptime(self.fecha_limite, "%Y-%m-%d")
            return datetime.now().date() > fecha_limite.date()
        except:
            return False
    
    def dias_restantes(self):
        """Calcula los días restantes para la fecha límite"""
        if not self.fecha_limite or self.completada:
            return None
        try:
            fecha_limite = datetime.strptime(self.fecha_limite, "%Y-%m-%d")
            dias = (fecha_limite.date() - datetime.now().date()).days
            return dias
        except:
            return None

class ListaTareasAvanzada:
    """Clase principal para manejar la lista de tareas avanzada"""
    
    def __init__(self, archivo_tareas="tareas_avanzadas.json"):
        self.archivo_tareas = archivo_tareas
        self.tareas = self.cargar_tareas()
        self.categorias = self.cargar_categorias()
        self.etiquetas = self.cargar_etiquetas()
    
    def cargar_tareas(self):
        """Carga las tareas desde el archivo JSON"""
        if os.path.exists(self.archivo_tareas):
            try:
                with open(self.archivo_tareas, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return [Tarea.from_dict(tarea_data) for tarea_data in data.get("tareas", [])]
            except Exception as e:
                print(f"❌ Error al cargar las tareas: {e}")
                return []
        return []
    
    def cargar_categorias(self):
        """Carga las categorías desde el archivo"""
        if os.path.exists(self.archivo_tareas):
            try:
                with open(self.archivo_tareas, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get("categorias", ["General", "Trabajo", "Personal", "Estudio"])
            except:
                pass
        return ["General", "Trabajo", "Personal", "Estudio"]
    
    def cargar_etiquetas(self):
        """Carga las etiquetas desde el archivo"""
        if os.path.exists(self.archivo_tareas):
            try:
                with open(self.archivo_tareas, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get("etiquetas", [])
            except:
                pass
        return []
    
    def guardar_tareas(self):
        """Guarda las tareas en el archivo JSON"""
        try:
            data = {
                "tareas": [tarea.to_dict() for tarea in self.tareas],
                "categorias": self.categorias,
                "etiquetas": self.etiquetas
            }
            with open(self.archivo_tareas, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"❌ Error al guardar las tareas: {e}")
            return False
    
    def mostrar_menu(self):
        """Muestra el menú principal"""
        print("\n" + "="*60)
        print("📝 LISTA DE TAREAS AVANZADA 📝")
        print("="*60)
        print("1. Ver todas las tareas")
        print("2. Agregar nueva tarea")
        print("3. Marcar tarea como completada")
        print("4. Eliminar tarea")
        print("5. Editar tarea")
        print("6. Buscar tareas")
        print("7. Filtrar tareas")
        print("8. Gestionar categorías")
        print("9. Gestionar etiquetas")
        print("10. Estadísticas avanzadas")
        print("11. Exportar tareas")
        print("12. Importar tareas")
        print("13. Salir")
        print("="*60)
    
    def mostrar_tareas(self, tareas_filtradas=None, mostrar_vencidas=True):
        """Muestra las tareas en pantalla"""
        tareas_a_mostrar = tareas_filtradas if tareas_filtradas is not None else self.tareas
        
        if not tareas_a_mostrar:
            print("📭 No hay tareas para mostrar")
            return
        
        # Separar tareas vencidas
        tareas_vencidas = [t for t in tareas_a_mostrar if t.es_vencida()]
        tareas_normales = [t for t in tareas_a_mostrar if not t.es_vencida()]
        
        print(f"\n📋 TAREAS ({len(tareas_a_mostrar)} tareas):")
        print("-" * 80)
        
        # Mostrar tareas vencidas primero
        if tareas_vencidas and mostrar_vencidas:
            print("🚨 TAREAS VENCIDAS:")
            for tarea in tareas_vencidas:
                self._mostrar_tarea_detallada(tarea, "🚨")
            print()
        
        # Mostrar tareas normales
        if tareas_normales:
            print("📝 TAREAS NORMALES:")
            for tarea in tareas_normales:
                self._mostrar_tarea_detallada(tarea)
    
    def _mostrar_tarea_detallada(self, tarea, icono_extra=""):
        """Muestra una tarea con detalles"""
        estado = "✅" if tarea.completada else "⏳"
        prioridad_icono = {"Baja": "🟢", "Normal": "🟡", "Alta": "🟠", "Urgente": "🔴"}
        
        print(f"{icono_extra} {estado} {tarea.descripcion}")
        print(f"   📅 Creada: {tarea.fecha_creacion}")
        print(f"   🎯 Prioridad: {prioridad_icono.get(tarea.prioridad, '🟡')} {tarea.prioridad}")
        print(f"   📂 Categoría: {tarea.categoria}")
        
        if tarea.fecha_limite:
            dias_restantes = tarea.dias_restantes()
            if dias_restantes is not None:
                if dias_restantes < 0:
                    print(f"   ⏰ Vencida hace {abs(dias_restantes)} días")
                elif dias_restantes == 0:
                    print(f"   ⏰ Vence HOY")
                else:
                    print(f"   ⏰ Vence en {dias_restantes} días")
        
        if tarea.etiquetas:
            print(f"   🏷️ Etiquetas: {', '.join(tarea.etiquetas)}")
        
        if tarea.notas:
            print(f"   📝 Notas: {tarea.notas}")
        
        if tarea.completada and tarea.fecha_completada:
            print(f"   ✅ Completada: {tarea.fecha_completada}")
        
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
        prioridad = self._seleccionar_prioridad()
        
        # Seleccionar categoría
        categoria = self._seleccionar_categoria()
        
        # Fecha límite
        fecha_limite = self._solicitar_fecha_limite()
        
        # Notas
        notas = input("📝 Notas adicionales (opcional): ").strip()
        
        # Etiquetas
        etiquetas = self._solicitar_etiquetas()
        
        # Crear nueva tarea
        nueva_tarea = Tarea(descripcion, prioridad, categoria, fecha_limite)
        nueva_tarea.id = len(self.tareas) + 1
        nueva_tarea.notas = notas
        nueva_tarea.etiquetas = etiquetas
        
        self.tareas.append(nueva_tarea)
        
        if self.guardar_tareas():
            print(f"✅ Tarea agregada exitosamente: '{descripcion}'")
        else:
            print("❌ Error al guardar la tarea")
    
    def _seleccionar_prioridad(self):
        """Permite seleccionar la prioridad de la tarea"""
        print("\n🎯 Prioridad:")
        prioridades = {1: "Baja", 2: "Normal", 3: "Alta", 4: "Urgente"}
        for num, prioridad in prioridades.items():
            print(f"{num}. {prioridad}")
        
        while True:
            try:
                opcion = int(input("Selecciona prioridad (1-4): "))
                if opcion in prioridades:
                    return prioridades[opcion]
                else:
                    print("❌ Selecciona una opción válida (1-4)")
            except ValueError:
                print("❌ Ingresa un número válido")
    
    def _seleccionar_categoria(self):
        """Permite seleccionar la categoría de la tarea"""
        print(f"\n📂 Categorías disponibles: {', '.join(self.categorias)}")
        categoria = input("Ingresa la categoría (o presiona Enter para 'General'): ").strip()
        
        if not categoria:
            return "General"
        
        if categoria not in self.categorias:
            agregar = input(f"¿Agregar '{categoria}' como nueva categoría? (s/n): ").lower()
            if agregar in ['s', 'si', 'sí', 'y', 'yes']:
                self.categorias.append(categoria)
                return categoria
            else:
                return "General"
        
        return categoria
    
    def _solicitar_fecha_limite(self):
        """Solicita la fecha límite de la tarea"""
        while True:
            fecha_str = input("📅 Fecha límite (YYYY-MM-DD) o Enter para omitir: ").strip()
            if not fecha_str:
                return None
            
            try:
                datetime.strptime(fecha_str, "%Y-%m-%d")
                return fecha_str
            except ValueError:
                print("❌ Formato de fecha inválido. Usa YYYY-MM-DD")
    
    def _solicitar_etiquetas(self):
        """Solicita las etiquetas de la tarea"""
        etiquetas_str = input("🏷️ Etiquetas (separadas por comas) o Enter para omitir: ").strip()
        if not etiquetas_str:
            return []
        
        etiquetas = [etiqueta.strip() for etiqueta in etiquetas_str.split(",") if etiqueta.strip()]
        
        # Agregar etiquetas nuevas a la lista global
        for etiqueta in etiquetas:
            if etiqueta not in self.etiquetas:
                self.etiquetas.append(etiqueta)
        
        return etiquetas
    
    def marcar_completada(self):
        """Marca una tarea como completada"""
        tareas_pendientes = [t for t in self.tareas if not t.completada]
        if not tareas_pendientes:
            print("🎉 ¡Todas las tareas están completadas!")
            return
        
        print("\n✅ MARCAR TAREA COMO COMPLETADA")
        print("-" * 40)
        
        for i, tarea in enumerate(tareas_pendientes, 1):
            print(f"{i}. {tarea.descripcion} ({tarea.prioridad})")
        
        try:
            indice = int(input("\nSelecciona el número de tarea: ")) - 1
            if 0 <= indice < len(tareas_pendientes):
                tarea_seleccionada = tareas_pendientes[indice]
                tarea_seleccionada.marcar_completada()
                
                if self.guardar_tareas():
                    print(f"✅ Tarea completada: '{tarea_seleccionada.descripcion}'")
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
        
        for i, tarea in enumerate(self.tareas, 1):
            estado = "✅" if tarea.completada else "⏳"
            print(f"{i}. {estado} {tarea.descripcion}")
        
        try:
            indice = int(input("\nSelecciona el número de tarea a eliminar: ")) - 1
            if 0 <= indice < len(self.tareas):
                tarea_eliminada = self.tareas.pop(indice)
                if self.guardar_tareas():
                    print(f"🗑️ Tarea eliminada: '{tarea_eliminada.descripcion}'")
                else:
                    print("❌ Error al guardar los cambios")
            else:
                print("❌ Número de tarea inválido")
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def editar_tarea(self):
        """Edita una tarea existente"""
        if not self.tareas:
            print("📭 No hay tareas para editar")
            return
        
        print("\n✏️ EDITAR TAREA")
        print("-" * 20)
        
        for i, tarea in enumerate(self.tareas, 1):
            estado = "✅" if tarea.completada else "⏳"
            print(f"{i}. {estado} {tarea.descripcion}")
        
        try:
            indice = int(input("\nSelecciona el número de tarea a editar: ")) - 1
            if 0 <= indice < len(self.tareas):
                tarea = self.tareas[indice]
                self._editar_tarea_detallada(tarea)
            else:
                print("❌ Número de tarea inválido")
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def _editar_tarea_detallada(self, tarea):
        """Edita los detalles de una tarea específica"""
        print(f"\n✏️ Editando: {tarea.descripcion}")
        print("Presiona Enter para mantener el valor actual")
        
        # Editar descripción
        nueva_descripcion = input(f"Descripción actual: {tarea.descripcion}\nNueva descripción: ").strip()
        if nueva_descripcion:
            tarea.descripcion = nueva_descripcion
        
        # Editar prioridad
        print(f"Prioridad actual: {tarea.prioridad}")
        nueva_prioridad = self._seleccionar_prioridad()
        tarea.prioridad = nueva_prioridad
        
        # Editar categoría
        print(f"Categoría actual: {tarea.categoria}")
        nueva_categoria = self._seleccionar_categoria()
        tarea.categoria = nueva_categoria
        
        # Editar fecha límite
        print(f"Fecha límite actual: {tarea.fecha_limite or 'Ninguna'}")
        nueva_fecha = self._solicitar_fecha_limite()
        if nueva_fecha is not None:
            tarea.fecha_limite = nueva_fecha
        
        # Editar notas
        nueva_notas = input(f"Notas actuales: {tarea.notas}\nNuevas notas: ").strip()
        if nueva_notas is not None:
            tarea.notas = nueva_notas
        
        # Editar etiquetas
        print(f"Etiquetas actuales: {', '.join(tarea.etiquetas) if tarea.etiquetas else 'Ninguna'}")
        nuevas_etiquetas = self._solicitar_etiquetas()
        if nuevas_etiquetas is not None:
            tarea.etiquetas = nuevas_etiquetas
        
        if self.guardar_tareas():
            print("✅ Tarea editada exitosamente")
        else:
            print("❌ Error al guardar los cambios")
    
    def buscar_tareas(self):
        """Busca tareas por diferentes criterios"""
        if not self.tareas:
            print("📭 No hay tareas para buscar")
            return
        
        print("\n🔍 BUSCAR TAREAS")
        print("-" * 20)
        print("1. Por descripción")
        print("2. Por categoría")
        print("3. Por prioridad")
        print("4. Por etiquetas")
        print("5. Tareas vencidas")
        print("6. Tareas pendientes")
        
        try:
            opcion = int(input("Selecciona tipo de búsqueda (1-6): "))
            
            if opcion == 1:
                termino = input("Ingresa el término de búsqueda: ").strip().lower()
                tareas_encontradas = [t for t in self.tareas if termino in t.descripcion.lower()]
            elif opcion == 2:
                print(f"Categorías disponibles: {', '.join(self.categorias)}")
                categoria = input("Ingresa la categoría: ").strip()
                tareas_encontradas = [t for t in self.tareas if t.categoria.lower() == categoria.lower()]
            elif opcion == 3:
                print("Prioridades: Baja, Normal, Alta, Urgente")
                prioridad = input("Ingresa la prioridad: ").strip()
                tareas_encontradas = [t for t in self.tareas if t.prioridad.lower() == prioridad.lower()]
            elif opcion == 4:
                etiqueta = input("Ingresa la etiqueta: ").strip().lower()
                tareas_encontradas = [t for t in self.tareas if any(etiqueta in e.lower() for e in t.etiquetas)]
            elif opcion == 5:
                tareas_encontradas = [t for t in self.tareas if t.es_vencida()]
            elif opcion == 6:
                tareas_encontradas = [t for t in self.tareas if not t.completada]
            else:
                print("❌ Opción inválida")
                return
            
            if tareas_encontradas:
                print(f"\n🔍 Se encontraron {len(tareas_encontradas)} tarea(s):")
                self.mostrar_tareas(tareas_encontradas)
            else:
                print("❌ No se encontraron tareas con los criterios especificados")
                
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def filtrar_tareas(self):
        """Filtra tareas por múltiples criterios"""
        print("\n🔍 FILTRAR TAREAS")
        print("-" * 20)
        
        tareas_filtradas = self.tareas.copy()
        
        # Filtrar por estado
        print("Estado:")
        print("1. Todas")
        print("2. Solo pendientes")
        print("3. Solo completadas")
        
        try:
            opcion_estado = int(input("Selecciona estado (1-3): "))
            if opcion_estado == 2:
                tareas_filtradas = [t for t in tareas_filtradas if not t.completada]
            elif opcion_estado == 3:
                tareas_filtradas = [t for t in tareas_filtradas if t.completada]
        except ValueError:
            print("❌ Opción inválida, mostrando todas las tareas")
        
        # Filtrar por prioridad
        print("\nPrioridad:")
        print("1. Todas")
        print("2. Baja")
        print("3. Normal")
        print("4. Alta")
        print("5. Urgente")
        
        try:
            opcion_prioridad = int(input("Selecciona prioridad (1-5): "))
            prioridades = {2: "Baja", 3: "Normal", 4: "Alta", 5: "Urgente"}
            if opcion_prioridad in prioridades:
                tareas_filtradas = [t for t in tareas_filtradas if t.prioridad == prioridades[opcion_prioridad]]
        except ValueError:
            print("❌ Opción inválida, mostrando todas las prioridades")
        
        # Mostrar resultados
        if tareas_filtradas:
            print(f"\n🔍 Tareas filtradas ({len(tareas_filtradas)} tareas):")
            self.mostrar_tareas(tareas_filtradas)
        else:
            print("❌ No hay tareas que coincidan con los filtros")
    
    def gestionar_categorias(self):
        """Gestiona las categorías disponibles"""
        print("\n📂 GESTIONAR CATEGORÍAS")
        print("-" * 30)
        print("1. Ver categorías")
        print("2. Agregar categoría")
        print("3. Eliminar categoría")
        
        try:
            opcion = int(input("Selecciona una opción (1-3): "))
            
            if opcion == 1:
                print(f"\n📂 Categorías disponibles: {', '.join(self.categorias)}")
            elif opcion == 2:
                nueva_categoria = input("Ingresa el nombre de la nueva categoría: ").strip()
                if nueva_categoria and nueva_categoria not in self.categorias:
                    self.categorias.append(nueva_categoria)
                    self.guardar_tareas()
                    print(f"✅ Categoría '{nueva_categoria}' agregada")
                else:
                    print("❌ Categoría inválida o ya existe")
            elif opcion == 3:
                if len(self.categorias) <= 1:
                    print("❌ No se puede eliminar la última categoría")
                    return
                
                print(f"Categorías disponibles: {', '.join(self.categorias)}")
                categoria_eliminar = input("Ingresa la categoría a eliminar: ").strip()
                if categoria_eliminar in self.categorias:
                    self.categorias.remove(categoria_eliminar)
                    self.guardar_tareas()
                    print(f"✅ Categoría '{categoria_eliminar}' eliminada")
                else:
                    print("❌ Categoría no encontrada")
            else:
                print("❌ Opción inválida")
                
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def gestionar_etiquetas(self):
        """Gestiona las etiquetas disponibles"""
        print("\n🏷️ GESTIONAR ETIQUETAS")
        print("-" * 25)
        print("1. Ver etiquetas")
        print("2. Agregar etiqueta")
        print("3. Eliminar etiqueta")
        
        try:
            opcion = int(input("Selecciona una opción (1-3): "))
            
            if opcion == 1:
                if self.etiquetas:
                    print(f"\n🏷️ Etiquetas disponibles: {', '.join(self.etiquetas)}")
                else:
                    print("📭 No hay etiquetas disponibles")
            elif opcion == 2:
                nueva_etiqueta = input("Ingresa el nombre de la nueva etiqueta: ").strip()
                if nueva_etiqueta and nueva_etiqueta not in self.etiquetas:
                    self.etiquetas.append(nueva_etiqueta)
                    self.guardar_tareas()
                    print(f"✅ Etiqueta '{nueva_etiqueta}' agregada")
                else:
                    print("❌ Etiqueta inválida o ya existe")
            elif opcion == 3:
                if not self.etiquetas:
                    print("📭 No hay etiquetas para eliminar")
                    return
                
                print(f"Etiquetas disponibles: {', '.join(self.etiquetas)}")
                etiqueta_eliminar = input("Ingresa la etiqueta a eliminar: ").strip()
                if etiqueta_eliminar in self.etiquetas:
                    self.etiquetas.remove(etiqueta_eliminar)
                    self.guardar_tareas()
                    print(f"✅ Etiqueta '{etiqueta_eliminar}' eliminada")
                else:
                    print("❌ Etiqueta no encontrada")
            else:
                print("❌ Opción inválida")
                
        except ValueError:
            print("❌ Ingresa un número válido")
    
    def mostrar_estadisticas_avanzadas(self):
        """Muestra estadísticas avanzadas de las tareas"""
        if not self.tareas:
            print("📭 No hay tareas para mostrar estadísticas")
            return
        
        print("\n📊 ESTADÍSTICAS AVANZADAS")
        print("-" * 30)
        
        total_tareas = len(self.tareas)
        tareas_completadas = len([t for t in self.tareas if t.completada])
        tareas_pendientes = total_tareas - tareas_completadas
        tareas_vencidas = len([t for t in self.tareas if t.es_vencida()])
        
        print(f"📝 Total de tareas: {total_tareas}")
        print(f"✅ Completadas: {tareas_completadas}")
        print(f"⏳ Pendientes: {tareas_pendientes}")
        print(f"🚨 Vencidas: {tareas_vencidas}")
        
        if total_tareas > 0:
            porcentaje = (tareas_completadas / total_tareas) * 100
            print(f"📈 Progreso: {porcentaje:.1f}%")
        
        # Estadísticas por prioridad
        prioridades = {}
        for tarea in self.tareas:
            prioridad = tarea.prioridad
            prioridades[prioridad] = prioridades.get(prioridad, 0) + 1
        
        print("\n🎯 Por prioridad:")
        for prioridad, cantidad in prioridades.items():
            print(f"   {prioridad}: {cantidad} tareas")
        
        # Estadísticas por categoría
        categorias = {}
        for tarea in self.tareas:
            categoria = tarea.categoria
            categorias[categoria] = categorias.get(categoria, 0) + 1
        
        print("\n📂 Por categoría:")
        for categoria, cantidad in categorias.items():
            print(f"   {categoria}: {cantidad} tareas")
        
        # Tareas próximas a vencer
        tareas_proximas = []
        for tarea in self.tareas:
            if not tarea.completada and tarea.fecha_limite:
                dias = tarea.dias_restantes()
                if dias is not None and 0 <= dias <= 3:
                    tareas_proximas.append((tarea, dias))
        
        if tareas_proximas:
            print("\n⏰ Tareas próximas a vencer:")
            for tarea, dias in sorted(tareas_proximas, key=lambda x: x[1]):
                print(f"   {tarea.descripcion} - {dias} días")
    
    def exportar_tareas(self):
        """Exporta las tareas a un archivo de texto"""
        if not self.tareas:
            print("📭 No hay tareas para exportar")
            return
        
        nombre_archivo = input("Nombre del archivo de exportación (sin extensión): ").strip()
        if not nombre_archivo:
            nombre_archivo = f"tareas_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        nombre_archivo += ".txt"
        
        try:
            with open(nombre_archivo, 'w', encoding='utf-8') as f:
                f.write("LISTA DE TAREAS - EXPORTACIÓN\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Fecha de exportación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total de tareas: {len(self.tareas)}\n\n")
                
                for i, tarea in enumerate(self.tareas, 1):
                    f.write(f"{i}. {tarea.descripcion}\n")
                    f.write(f"   Estado: {'Completada' if tarea.completada else 'Pendiente'}\n")
                    f.write(f"   Prioridad: {tarea.prioridad}\n")
                    f.write(f"   Categoría: {tarea.categoria}\n")
                    f.write(f"   Fecha de creación: {tarea.fecha_creacion}\n")
                    if tarea.fecha_limite:
                        f.write(f"   Fecha límite: {tarea.fecha_limite}\n")
                    if tarea.etiquetas:
                        f.write(f"   Etiquetas: {', '.join(tarea.etiquetas)}\n")
                    if tarea.notas:
                        f.write(f"   Notas: {tarea.notas}\n")
                    f.write("\n")
            
            print(f"✅ Tareas exportadas a '{nombre_archivo}'")
        except Exception as e:
            print(f"❌ Error al exportar: {e}")
    
    def importar_tareas(self):
        """Importa tareas desde un archivo JSON"""
        nombre_archivo = input("Nombre del archivo a importar: ").strip()
        if not nombre_archivo:
            print("❌ Nombre de archivo inválido")
            return
        
        if not os.path.exists(nombre_archivo):
            print("❌ El archivo no existe")
            return
        
        try:
            with open(nombre_archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
                tareas_importadas = [Tarea.from_dict(tarea_data) for tarea_data in data.get("tareas", [])]
            
            if tareas_importadas:
                self.tareas.extend(tareas_importadas)
                self.guardar_tareas()
                print(f"✅ {len(tareas_importadas)} tareas importadas exitosamente")
            else:
                print("❌ No se encontraron tareas en el archivo")
        except Exception as e:
            print(f"❌ Error al importar: {e}")
    
    def ejecutar(self):
        """Ejecuta la aplicación principal"""
        print("📝 ¡BIENVENIDO A TU LISTA DE TAREAS AVANZADA! 📝")
        print("Desarrollado en Python 🐍")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-13): ")
                
                if opcion == "1":
                    self.mostrar_tareas()
                elif opcion == "2":
                    self.agregar_tarea()
                elif opcion == "3":
                    self.marcar_completada()
                elif opcion == "4":
                    self.eliminar_tarea()
                elif opcion == "5":
                    self.editar_tarea()
                elif opcion == "6":
                    self.buscar_tareas()
                elif opcion == "7":
                    self.filtrar_tareas()
                elif opcion == "8":
                    self.gestionar_categorias()
                elif opcion == "9":
                    self.gestionar_etiquetas()
                elif opcion == "10":
                    self.mostrar_estadisticas_avanzadas()
                elif opcion == "11":
                    self.exportar_tareas()
                elif opcion == "12":
                    self.importar_tareas()
                elif opcion == "13":
                    print("\n👋 ¡Gracias por usar la Lista de Tareas Avanzada! ¡Hasta luego! 👋")
                    break
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-13")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar la aplicación
if __name__ == "__main__":
    app = ListaTareasAvanzada()
    app.ejecutar()
