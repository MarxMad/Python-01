#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Juego de Adivinar Números - Versión Avanzada
Autor: Aprendiz de Python
Descripción: Juego con múltiples niveles de dificultad y características avanzadas
"""

import random
import time
import json
import os

class JuegoAdivinar:
    """Clase que maneja el juego de adivinar números"""
    
    def __init__(self):
        self.archivo_estadisticas = "estadisticas.json"
        self.estadisticas = self.cargar_estadisticas()
        self.niveles = {
            "fácil": {"rango": (1, 10), "intentos": 5, "puntos": 10},
            "medio": {"rango": (1, 50), "intentos": 7, "puntos": 20},
            "difícil": {"rango": (1, 100), "intentos": 10, "puntos": 30},
            "extremo": {"rango": (1, 1000), "intentos": 15, "puntos": 50}
        }
    
    def cargar_estadisticas(self):
        """Carga las estadísticas desde archivo"""
        if os.path.exists(self.archivo_estadisticas):
            try:
                with open(self.archivo_estadisticas, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {
            "partidas_jugadas": 0,
            "partidas_ganadas": 0,
            "puntos_totales": 0,
            "mejor_racha": 0,
            "racha_actual": 0,
            "tiempo_promedio": 0
        }
    
    def guardar_estadisticas(self):
        """Guarda las estadísticas en archivo"""
        with open(self.archivo_estadisticas, 'w') as f:
            json.dump(self.estadisticas, f, indent=2)
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal del juego"""
        print("\n" + "="*60)
        print("🎲 JUEGO DE ADIVINAR NÚMEROS - VERSIÓN AVANZADA 🎲")
        print("="*60)
        print("1. Jugar")
        print("2. Ver estadísticas")
        print("3. Ver niveles disponibles")
        print("4. Reiniciar estadísticas")
        print("5. Salir")
        print("="*60)
    
    def mostrar_niveles(self):
        """Muestra los niveles disponibles"""
        print("\n📊 NIVELES DISPONIBLES:")
        print("-" * 50)
        for nivel, info in self.niveles.items():
            print(f"🎯 {nivel.capitalize()}:")
            print(f"   Rango: {info['rango'][0]} - {info['rango'][1]}")
            print(f"   Intentos: {info['intentos']}")
            print(f"   Puntos: {info['puntos']}")
            print()
    
    def seleccionar_nivel(self):
        """Permite al usuario seleccionar un nivel"""
        print("\n🎯 SELECCIONA UN NIVEL:")
        niveles_lista = list(self.niveles.keys())
        
        for i, nivel in enumerate(niveles_lista, 1):
            info = self.niveles[nivel]
            print(f"{i}. {nivel.capitalize()} (1-{info['rango'][1]}, {info['intentos']} intentos)")
        
        while True:
            try:
                opcion = int(input(f"\nSelecciona un nivel (1-{len(niveles_lista)}): "))
                if 1 <= opcion <= len(niveles_lista):
                    return niveles_lista[opcion - 1]
                else:
                    print(f"❌ Por favor selecciona un número entre 1 y {len(niveles_lista)}")
            except ValueError:
                print("❌ Por favor ingresa un número válido")
    
    def jugar_nivel(self, nivel):
        """Juega un nivel específico"""
        info = self.niveles[nivel]
        rango_min, rango_max = info["rango"]
        max_intentos = info["intentos"]
        puntos_nivel = info["puntos"]
        
        print(f"\n🎮 NIVEL: {nivel.upper()}")
        print(f"📊 Rango: {rango_min} - {rango_max}")
        print(f"🎯 Intentos disponibles: {max_intentos}")
        print(f"🏆 Puntos por ganar: {puntos_nivel}")
        print("-" * 40)
        
        # Generar número secreto
        numero_secreto = random.randint(rango_min, rango_max)
        intentos = 0
        inicio_tiempo = time.time()
        
        print(f"🤔 He pensado en un número entre {rango_min} y {rango_max}...")
        print("¡Adivínalo si puedes! 🎯")
        
        while intentos < max_intentos:
            try:
                print(f"\n📝 Intento {intentos + 1} de {max_intentos}")
                numero_usuario = int(input(f"Ingresa tu número ({rango_min}-{rango_max}): "))
                
                # Validar rango
                if numero_usuario < rango_min or numero_usuario > rango_max:
                    print(f"❌ Por favor ingresa un número entre {rango_min} y {rango_max}")
                    continue
                
                intentos += 1
                
                # Verificar si adivinó
                if numero_usuario == numero_secreto:
                    fin_tiempo = time.time()
                    tiempo_total = fin_tiempo - inicio_tiempo
                    
                    print(f"\n🎉 ¡FELICIDADES! ¡ADIVINASTE! 🎉")
                    print(f"El número era: {numero_secreto}")
                    print(f"Lo lograste en {intentos} intentos")
                    print(f"Tiempo: {tiempo_total:.1f} segundos")
                    
                    # Calcular puntos
                    puntos_ganados = puntos_nivel - (intentos - 1) * 2
                    puntos_ganados = max(puntos_ganados, 1)  # Mínimo 1 punto
                    
                    print(f"🏆 Puntos ganados: {puntos_ganados}")
                    
                    # Actualizar estadísticas
                    self.estadisticas["partidas_jugadas"] += 1
                    self.estadisticas["partidas_ganadas"] += 1
                    self.estadisticas["puntos_totales"] += puntos_ganados
                    self.estadisticas["racha_actual"] += 1
                    
                    if self.estadisticas["racha_actual"] > self.estadisticas["mejor_racha"]:
                        self.estadisticas["mejor_racha"] = self.estadisticas["racha_actual"]
                    
                    # Actualizar tiempo promedio
                    if self.estadisticas["partidas_ganadas"] > 1:
                        tiempo_anterior = self.estadisticas["tiempo_promedio"]
                        partidas_anteriores = self.estadisticas["partidas_ganadas"] - 1
                        self.estadisticas["tiempo_promedio"] = (
                            (tiempo_anterior * partidas_anteriores + tiempo_total) / 
                            self.estadisticas["partidas_ganadas"]
                        )
                    else:
                        self.estadisticas["tiempo_promedio"] = tiempo_total
                    
                    self.guardar_estadisticas()
                    return True
                
                elif numero_usuario < numero_secreto:
                    print("📈 El número es MAYOR que tu intento")
                else:
                    print("📉 El número es MENOR que tu intento")
                
                # Mostrar intentos restantes
                intentos_restantes = max_intentos - intentos
                if intentos_restantes > 0:
                    print(f"Intentos restantes: {intentos_restantes}")
                
            except ValueError:
                print("❌ Por favor ingresa un número válido")
        
        # Si se agotaron los intentos
        print(f"\n😢 ¡Se agotaron tus intentos!")
        print(f"El número secreto era: {numero_secreto}")
        print("¡Mejor suerte la próxima vez! 🍀")
        
        # Actualizar estadísticas
        self.estadisticas["partidas_jugadas"] += 1
        self.estadisticas["racha_actual"] = 0
        self.guardar_estadisticas()
        return False
    
    def mostrar_estadisticas(self):
        """Muestra las estadísticas del jugador"""
        print("\n📊 ESTADÍSTICAS DEL JUGADOR")
        print("=" * 40)
        print(f"Partidas jugadas: {self.estadisticas['partidas_jugadas']}")
        print(f"Partidas ganadas: {self.estadisticas['partidas_ganadas']}")
        print(f"Puntos totales: {self.estadisticas['puntos_totales']}")
        print(f"Mejor racha: {self.estadisticas['mejor_racha']}")
        print(f"Racha actual: {self.estadisticas['racha_actual']}")
        
        if self.estadisticas['partidas_jugadas'] > 0:
            porcentaje = (self.estadisticas['partidas_ganadas'] / self.estadisticas['partidas_jugadas']) * 100
            print(f"Porcentaje de victorias: {porcentaje:.1f}%")
        
        if self.estadisticas['tiempo_promedio'] > 0:
            print(f"Tiempo promedio: {self.estadisticas['tiempo_promedio']:.1f} segundos")
    
    def reiniciar_estadisticas(self):
        """Reinicia las estadísticas del jugador"""
        confirmacion = input("¿Estás seguro de que quieres reiniciar todas las estadísticas? (s/n): ")
        if confirmacion.lower() in ['s', 'si', 'sí', 'y', 'yes']:
            self.estadisticas = {
                "partidas_jugadas": 0,
                "partidas_ganadas": 0,
                "puntos_totales": 0,
                "mejor_racha": 0,
                "racha_actual": 0,
                "tiempo_promedio": 0
            }
            self.guardar_estadisticas()
            print("✅ Estadísticas reiniciadas")
        else:
            print("❌ Operación cancelada")
    
    def ejecutar(self):
        """Ejecuta el juego principal"""
        print("🎮 ¡BIENVENIDO AL JUEGO DE ADIVINAR NÚMEROS! 🎮")
        print("Desarrollado en Python 🐍")
        
        while True:
            self.mostrar_menu_principal()
            
            try:
                opcion = input("\nSelecciona una opción (1-5): ")
                
                if opcion == "1":
                    nivel = self.seleccionar_nivel()
                    self.jugar_nivel(nivel)
                elif opcion == "2":
                    self.mostrar_estadisticas()
                elif opcion == "3":
                    self.mostrar_niveles()
                elif opcion == "4":
                    self.reiniciar_estadisticas()
                elif opcion == "5":
                    print("\n👋 ¡Gracias por jugar! ¡Hasta la próxima! 👋")
                    break
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-5")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar el juego
if __name__ == "__main__":
    juego = JuegoAdivinar()
    juego.ejecutar()
