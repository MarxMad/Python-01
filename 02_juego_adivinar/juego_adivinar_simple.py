#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Juego de Adivinar Números - Versión Simple
Autor: Aprendiz de Python
Descripción: Juego donde el usuario debe adivinar un número aleatorio
"""

import random

def juego_adivinar():
    """Función principal del juego"""
    print("🎲 ¡BIENVENIDO AL JUEGO DE ADIVINAR NÚMEROS! 🎲")
    print("=" * 50)
    print("Tengo un número entre 1 y 100 en mi mente...")
    print("¿Puedes adivinarlo? 🤔")
    print("=" * 50)
    
    # Generar número aleatorio
    numero_secreto = random.randint(1, 100)
    intentos = 0
    max_intentos = 7
    
    while intentos < max_intentos:
        try:
            # Solicitar número al usuario
            print(f"\n📝 Intento {intentos + 1} de {max_intentos}")
            numero_usuario = int(input("Ingresa tu número (1-100): "))
            
            # Validar rango
            if numero_usuario < 1 or numero_usuario > 100:
                print("❌ Por favor ingresa un número entre 1 y 100")
                continue
            
            intentos += 1
            
            # Verificar si adivinó
            if numero_usuario == numero_secreto:
                print(f"\n🎉 ¡FELICIDADES! ¡ADIVINASTE! 🎉")
                print(f"El número era: {numero_secreto}")
                print(f"Lo lograste en {intentos} intentos")
                
                # Calificar rendimiento
                if intentos <= 3:
                    print("🏆 ¡EXCELENTE! Eres muy bueno adivinando")
                elif intentos <= 5:
                    print("👍 ¡MUY BIEN! Buen trabajo")
                else:
                    print("😊 ¡BIEN! Lo lograste al final")
                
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
    return False

def jugar_de_nuevo():
    """Pregunta si quiere jugar de nuevo"""
    while True:
        respuesta = input("\n¿Quieres jugar de nuevo? (s/n): ").lower()
        if respuesta in ['s', 'si', 'sí', 'y', 'yes']:
            return True
        elif respuesta in ['n', 'no']:
            return False
        else:
            print("Por favor responde 's' para sí o 'n' para no")

def main():
    """Función principal del programa"""
    print("🎮 ¡JUEGO DE ADIVINAR NÚMEROS! 🎮")
    print("Desarrollado en Python 🐍")
    print("-" * 40)
    
    partidas_ganadas = 0
    partidas_jugadas = 0
    
    while True:
        partidas_jugadas += 1
        print(f"\n🎯 PARTIDA #{partidas_jugadas}")
        
        if juego_adivinar():
            partidas_ganadas += 1
        
        # Mostrar estadísticas
        print(f"\n📊 ESTADÍSTICAS:")
        print(f"Partidas jugadas: {partidas_jugadas}")
        print(f"Partidas ganadas: {partidas_ganadas}")
        if partidas_jugadas > 0:
            porcentaje = (partidas_ganadas / partidas_jugadas) * 100
            print(f"Porcentaje de victorias: {porcentaje:.1f}%")
        
        if not jugar_de_nuevo():
            break
    
    print("\n👋 ¡Gracias por jugar! ¡Hasta la próxima! 👋")

# Ejecutar el juego
if __name__ == "__main__":
    main()
