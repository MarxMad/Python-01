#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejercicios de Práctica - Juego de Adivinar Números
Autor: Aprendiz de Python
Descripción: Ejercicios para practicar conceptos del juego
"""

import random

# ========================================
# EJERCICIO 1: Generación de Números Aleatorios
# ========================================
print("🎲 EJERCICIO 1: Generación de Números Aleatorios")
print("-" * 50)

def generar_numeros_aleatorios(cantidad, rango_min, rango_max):
    """Genera una lista de números aleatorios"""
    numeros = []
    for _ in range(cantidad):
        numero = random.randint(rango_min, rango_max)
        numeros.append(numero)
    return numeros

# Generar números aleatorios
numeros_aleatorios = generar_numeros_aleatorios(5, 1, 10)
print(f"Números aleatorios (1-10): {numeros_aleatorios}")

# ========================================
# EJERCICIO 2: Validación de Entrada
# ========================================
print("\n✅ EJERCICIO 2: Validación de Entrada")
print("-" * 50)

def validar_numero(texto, rango_min, rango_max):
    """Valida que la entrada sea un número en el rango correcto"""
    while True:
        try:
            numero = int(input(texto))
            if rango_min <= numero <= rango_max:
                return numero
            else:
                print(f"❌ El número debe estar entre {rango_min} y {rango_max}")
        except ValueError:
            print("❌ Por favor ingresa un número válido")

# Ejemplo de uso (comentado para no interrumpir)
# numero_valido = validar_numero("Ingresa un número (1-100): ", 1, 100)
# print(f"Número válido: {numero_valido}")

# ========================================
# EJERCICIO 3: Sistema de Puntuación
# ========================================
print("\n🏆 EJERCICIO 3: Sistema de Puntuación")
print("-" * 50)

def calcular_puntuacion(intentos, max_intentos, puntos_base):
    """Calcula la puntuación basada en intentos"""
    if intentos <= max_intentos:
        # Más puntos por menos intentos
        puntos = puntos_base - (intentos - 1) * 2
        return max(puntos, 1)  # Mínimo 1 punto
    return 0

# Probar sistema de puntuación
intentos_ejemplo = [1, 3, 5, 7, 10]
max_intentos = 10
puntos_base = 100

print("Sistema de puntuación:")
for intentos in intentos_ejemplo:
    puntos = calcular_puntuacion(intentos, max_intentos, puntos_base)
    print(f"Intentos: {intentos}, Puntos: {puntos}")

# ========================================
# EJERCICIO 4: Estadísticas del Juego
# ========================================
print("\n📊 EJERCICIO 4: Estadísticas del Juego")
print("-" * 50)

class EstadisticasJuego:
    """Clase para manejar estadísticas del juego"""
    
    def __init__(self):
        self.partidas_jugadas = 0
        self.partidas_ganadas = 0
        self.puntos_totales = 0
        self.mejor_racha = 0
        self.racha_actual = 0
    
    def agregar_partida(self, ganada, puntos=0):
        """Agrega una partida a las estadísticas"""
        self.partidas_jugadas += 1
        if ganada:
            self.partidas_ganadas += 1
            self.puntos_totales += puntos
            self.racha_actual += 1
            if self.racha_actual > self.mejor_racha:
                self.mejor_racha = self.racha_actual
        else:
            self.racha_actual = 0
    
    def obtener_porcentaje_victorias(self):
        """Calcula el porcentaje de victorias"""
        if self.partidas_jugadas == 0:
            return 0
        return (self.partidas_ganadas / self.partidas_jugadas) * 100
    
    def mostrar_estadisticas(self):
        """Muestra las estadísticas"""
        print(f"Partidas jugadas: {self.partidas_jugadas}")
        print(f"Partidas ganadas: {self.partidas_ganadas}")
        print(f"Puntos totales: {self.puntos_totales}")
        print(f"Mejor racha: {self.mejor_racha}")
        print(f"Racha actual: {self.racha_actual}")
        print(f"Porcentaje de victorias: {self.obtener_porcentaje_victorias():.1f}%")

# Probar estadísticas
stats = EstadisticasJuego()
stats.agregar_partida(True, 50)  # Ganó con 50 puntos
stats.agregar_partida(True, 30)  # Ganó con 30 puntos
stats.agregar_partida(False)     # Perdió
stats.agregar_partida(True, 40)  # Ganó con 40 puntos

print("Estadísticas de ejemplo:")
stats.mostrar_estadisticas()

# ========================================
# EJERCICIO 5: Diferentes Niveles de Dificultad
# ========================================
print("\n🎯 EJERCICIO 5: Niveles de Dificultad")
print("-" * 50)

def crear_nivel(nombre, rango_min, rango_max, intentos, puntos):
    """Crea un nivel de dificultad"""
    return {
        "nombre": nombre,
        "rango": (rango_min, rango_max),
        "intentos": intentos,
        "puntos": puntos
    }

# Crear diferentes niveles
niveles = {
    "fácil": crear_nivel("Fácil", 1, 10, 5, 10),
    "medio": crear_nivel("Medio", 1, 50, 7, 20),
    "difícil": crear_nivel("Difícil", 1, 100, 10, 30),
    "extremo": crear_nivel("Extremo", 1, 1000, 15, 50)
}

print("Niveles disponibles:")
for nombre, nivel in niveles.items():
    print(f"🎯 {nivel['nombre']}: {nivel['rango'][0]}-{nivel['rango'][1]}, "
          f"{nivel['intentos']} intentos, {nivel['puntos']} puntos")

# ========================================
# EJERCICIO 6: Juego Simplificado
# ========================================
print("\n🎮 EJERCICIO 6: Juego Simplificado")
print("-" * 50)

def juego_simplificado():
    """Versión simplificada del juego para practicar"""
    print("🎲 Juego de Adivinar - Versión Simplificada")
    
    # Configuración
    rango_min = 1
    rango_max = 10
    max_intentos = 3
    
    # Generar número secreto
    numero_secreto = random.randint(rango_min, rango_max)
    print(f"🤔 He pensado en un número entre {rango_min} y {rango_max}")
    
    # Juego
    for intento in range(1, max_intentos + 1):
        try:
            numero_usuario = int(input(f"Intento {intento}: "))
            
            if numero_usuario == numero_secreto:
                print(f"🎉 ¡Correcto! El número era {numero_secreto}")
                return True
            elif numero_usuario < numero_secreto:
                print("📈 Es mayor")
            else:
                print("📉 Es menor")
                
        except ValueError:
            print("❌ Ingresa un número válido")
    
    print(f"😢 Se agotaron los intentos. El número era {numero_secreto}")
    return False

# Descomenta para jugar
# juego_simplificado()

# ========================================
# EJERCICIO 7: Análisis de Rendimiento
# ========================================
print("\n📈 EJERCICIO 7: Análisis de Rendimiento")
print("-" * 50)

def analizar_rendimiento(estadisticas):
    """Analiza el rendimiento del jugador"""
    if estadisticas["partidas_jugadas"] == 0:
        return "No hay datos suficientes"
    
    porcentaje = estadisticas["partidas_ganadas"] / estadisticas["partidas_jugadas"] * 100
    
    if porcentaje >= 80:
        return "🏆 ¡EXCELENTE! Eres un maestro adivinando"
    elif porcentaje >= 60:
        return "👍 ¡MUY BIEN! Tienes buen instinto"
    elif porcentaje >= 40:
        return "😊 ¡BIEN! Sigue practicando"
    else:
        return "💪 ¡SIGUE INTENTANDO! La práctica hace al maestro"

# Ejemplo de análisis
stats_ejemplo = {
    "partidas_jugadas": 10,
    "partidas_ganadas": 7,
    "puntos_totales": 200
}

print("Análisis de rendimiento:")
print(analizar_rendimiento(stats_ejemplo))

print("\n🎉 ¡Ejercicios completados! ¡Buen trabajo! 🎉")
