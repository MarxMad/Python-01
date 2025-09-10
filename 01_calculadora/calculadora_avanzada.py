#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora Avanzada en Python
Autor: Aprendiz de Python
Descripción: Calculadora con más funciones y mejor interfaz
"""

import math

class Calculadora:
    """Clase que representa una calculadora"""
    
    def __init__(self):
        self.historial = []
    
    def mostrar_menu(self):
        """Muestra el menú de opciones"""
        print("\n" + "="*50)
        print("🧮 CALCULADORA AVANZADA 🧮")
        print("="*50)
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Potencia")
        print("6. Raíz cuadrada")
        print("7. Seno")
        print("8. Coseno")
        print("9. Tangente")
        print("10. Ver historial")
        print("11. Limpiar historial")
        print("12. Salir")
        print("="*50)
    
    def obtener_numero(self, mensaje="Ingresa un número: "):
        """Solicita un número al usuario"""
        while True:
            try:
                return float(input(mensaje))
            except ValueError:
                print("❌ Error: Por favor ingresa un número válido")
    
    def obtener_dos_numeros(self):
        """Solicita dos números al usuario"""
        num1 = self.obtener_numero("Ingresa el primer número: ")
        num2 = self.obtener_numero("Ingresa el segundo número: ")
        return num1, num2
    
    def sumar(self, a, b):
        """Suma dos números"""
        resultado = a + b
        self.historial.append(f"{a} + {b} = {resultado}")
        return resultado
    
    def restar(self, a, b):
        """Resta dos números"""
        resultado = a - b
        self.historial.append(f"{a} - {b} = {resultado}")
        return resultado
    
    def multiplicar(self, a, b):
        """Multiplica dos números"""
        resultado = a * b
        self.historial.append(f"{a} × {b} = {resultado}")
        return resultado
    
    def dividir(self, a, b):
        """Divide dos números"""
        if b == 0:
            return "❌ Error: No se puede dividir por cero"
        resultado = a / b
        self.historial.append(f"{a} ÷ {b} = {resultado}")
        return resultado
    
    def potencia(self, a, b):
        """Eleva a a la potencia b"""
        resultado = a ** b
        self.historial.append(f"{a}^{b} = {resultado}")
        return resultado
    
    def raiz_cuadrada(self, a):
        """Calcula la raíz cuadrada"""
        if a < 0:
            return "❌ Error: No se puede calcular la raíz cuadrada de un número negativo"
        resultado = math.sqrt(a)
        self.historial.append(f"√{a} = {resultado}")
        return resultado
    
    def seno(self, a):
        """Calcula el seno (en radianes)"""
        resultado = math.sin(a)
        self.historial.append(f"sin({a}) = {resultado}")
        return resultado
    
    def coseno(self, a):
        """Calcula el coseno (en radianes)"""
        resultado = math.cos(a)
        self.historial.append(f"cos({a}) = {resultado}")
        return resultado
    
    def tangente(self, a):
        """Calcula la tangente (en radianes)"""
        resultado = math.tan(a)
        self.historial.append(f"tan({a}) = {resultado}")
        return resultado
    
    def mostrar_historial(self):
        """Muestra el historial de operaciones"""
        if not self.historial:
            print("📝 El historial está vacío")
        else:
            print("\n📝 HISTORIAL DE OPERACIONES:")
            print("-" * 30)
            for i, operacion in enumerate(self.historial, 1):
                print(f"{i}. {operacion}")
    
    def limpiar_historial(self):
        """Limpia el historial de operaciones"""
        self.historial.clear()
        print("🗑️ Historial limpiado")
    
    def ejecutar(self):
        """Ejecuta la calculadora"""
        print("¡Bienvenido a la Calculadora Avanzada! 🎉")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-12): ")
                
                if opcion == "12":
                    print("¡Gracias por usar la calculadora! 👋")
                    break
                elif opcion == "1":
                    num1, num2 = self.obtener_dos_numeros()
                    resultado = self.sumar(num1, num2)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "2":
                    num1, num2 = self.obtener_dos_numeros()
                    resultado = self.restar(num1, num2)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "3":
                    num1, num2 = self.obtener_dos_numeros()
                    resultado = self.multiplicar(num1, num2)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "4":
                    num1, num2 = self.obtener_dos_numeros()
                    resultado = self.dividir(num1, num2)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "5":
                    num1, num2 = self.obtener_dos_numeros()
                    resultado = self.potencia(num1, num2)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "6":
                    num = self.obtener_numero()
                    resultado = self.raiz_cuadrada(num)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "7":
                    num = self.obtener_numero("Ingresa el ángulo en radianes: ")
                    resultado = self.seno(num)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "8":
                    num = self.obtener_numero("Ingresa el ángulo en radianes: ")
                    resultado = self.coseno(num)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "9":
                    num = self.obtener_numero("Ingresa el ángulo en radianes: ")
                    resultado = self.tangente(num)
                    print(f"✅ Resultado: {resultado}")
                elif opcion == "10":
                    self.mostrar_historial()
                elif opcion == "11":
                    self.limpiar_historial()
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-12")
                    
            except KeyboardInterrupt:
                print("\n\n¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar la calculadora
if __name__ == "__main__":
    calc = Calculadora()
    calc.ejecutar()
