#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora Simple en Python
Autor: Aprendiz de Python
Descripción: Una calculadora básica que realiza operaciones matemáticas simples
"""

def mostrar_menu():
    """Muestra el menú de opciones de la calculadora"""
    print("\n" + "="*40)
    print("🧮 CALCULADORA SIMPLE 🧮")
    print("="*40)
    print("1. Sumar")
    print("2. Restar") 
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Salir")
    print("="*40)

def obtener_numeros():
    """Solicita dos números al usuario"""
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        return num1, num2
    except ValueError:
        print("❌ Error: Por favor ingresa números válidos")
        return None, None

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b

def dividir(a, b):
    """Divide dos números"""
    if b == 0:
        return "❌ Error: No se puede dividir por cero"
    return a / b

def potencia(a, b):
    """Eleva a a la potencia b"""
    return a ** b

def main():
    """Función principal de la calculadora"""
    print("¡Bienvenido a la Calculadora Simple! 🎉")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\nSelecciona una opción (1-6): ")
            
            if opcion == "6":
                print("¡Gracias por usar la calculadora! 👋")
                break
            elif opcion in ["1", "2", "3", "4", "5"]:
                num1, num2 = obtener_numeros()
                
                if num1 is not None and num2 is not None:
                    if opcion == "1":
                        resultado = sumar(num1, num2)
                        print(f"✅ {num1} + {num2} = {resultado}")
                    elif opcion == "2":
                        resultado = restar(num1, num2)
                        print(f"✅ {num1} - {num2} = {resultado}")
                    elif opcion == "3":
                        resultado = multiplicar(num1, num2)
                        print(f"✅ {num1} × {num2} = {resultado}")
                    elif opcion == "4":
                        resultado = dividir(num1, num2)
                        print(f"✅ {num1} ÷ {num2} = {resultado}")
                    elif opcion == "5":
                        resultado = potencia(num1, num2)
                        print(f"✅ {num1}^{num2} = {resultado}")
            else:
                print("❌ Opción inválida. Por favor selecciona 1-6")
                
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego! 👋")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

# Ejecutar la calculadora
if __name__ == "__main__":
    main()
