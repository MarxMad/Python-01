#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejercicios de Práctica - Calculadora
Autor: Aprendiz de Python
Descripción: Ejercicios para practicar conceptos básicos de Python
"""

# ========================================
# EJERCICIO 1: Variables y Operaciones
# ========================================
print("🔢 EJERCICIO 1: Variables y Operaciones")
print("-" * 40)

# Crea variables para dos números
numero1 = 10
numero2 = 3

# Realiza las operaciones básicas
suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2
division = numero1 / numero2

print(f"Suma: {numero1} + {numero2} = {suma}")
print(f"Resta: {numero1} - {numero2} = {resta}")
print(f"Multiplicación: {numero1} × {numero2} = {multiplicacion}")
print(f"División: {numero1} ÷ {numero2} = {division}")

# ========================================
# EJERCICIO 2: Funciones Básicas
# ========================================
print("\n🔧 EJERCICIO 2: Funciones Básicas")
print("-" * 40)

def calcular_area_rectangulo(largo, ancho):
    """Calcula el área de un rectángulo"""
    return largo * ancho

def calcular_perimetro_rectangulo(largo, ancho):
    """Calcula el perímetro de un rectángulo"""
    return 2 * (largo + ancho)

# Usa las funciones
largo = 5
ancho = 3
area = calcular_area_rectangulo(largo, ancho)
perimetro = calcular_perimetro_rectangulo(largo, ancho)

print(f"Rectángulo de {largo} x {ancho}")
print(f"Área: {area}")
print(f"Perímetro: {perimetro}")

# ========================================
# EJERCICIO 3: Condicionales
# ========================================
print("\n🤔 EJERCICIO 3: Condicionales")
print("-" * 40)

def es_par(numero):
    """Determina si un número es par"""
    if numero % 2 == 0:
        return True
    else:
        return False

def clasificar_numero(numero):
    """Clasifica un número como positivo, negativo o cero"""
    if numero > 0:
        return "positivo"
    elif numero < 0:
        return "negativo"
    else:
        return "cero"

# Prueba las funciones
numeros_prueba = [5, -3, 0, 8, -1]

for num in numeros_prueba:
    par_impar = "par" if es_par(num) else "impar"
    clasificacion = clasificar_numero(num)
    print(f"{num} es {par_impar} y {clasificacion}")

# ========================================
# EJERCICIO 4: Bucles
# ========================================
print("\n🔄 EJERCICIO 4: Bucles")
print("-" * 40)

def tabla_multiplicar(numero, hasta=10):
    """Muestra la tabla de multiplicar de un número"""
    print(f"\nTabla del {numero}:")
    for i in range(1, hasta + 1):
        resultado = numero * i
        print(f"{numero} × {i} = {resultado}")

def sumar_numeros_hasta(n):
    """Suma todos los números del 1 al n"""
    suma = 0
    for i in range(1, n + 1):
        suma += i
    return suma

# Prueba las funciones
tabla_multiplicar(5)
suma_hasta_10 = sumar_numeros_hasta(10)
print(f"\nSuma de números del 1 al 10: {suma_hasta_10}")

# ========================================
# EJERCICIO 5: Listas y Operaciones
# ========================================
print("\n📋 EJERCICIO 5: Listas y Operaciones")
print("-" * 40)

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números"""
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

def encontrar_maximo(numeros):
    """Encuentra el número máximo en una lista"""
    if not numeros:
        return None
    maximo = numeros[0]
    for num in numeros[1:]:
        if num > maximo:
            maximo = num
    return maximo

def encontrar_minimo(numeros):
    """Encuentra el número mínimo en una lista"""
    if not numeros:
        return None
    minimo = numeros[0]
    for num in numeros[1:]:
        if num < minimo:
            minimo = num
    return minimo

# Prueba con una lista de números
lista_numeros = [15, 3, 8, 22, 1, 9, 4]
print(f"Lista: {lista_numeros}")
print(f"Promedio: {calcular_promedio(lista_numeros):.2f}")
print(f"Máximo: {encontrar_maximo(lista_numeros)}")
print(f"Mínimo: {encontrar_minimo(lista_numeros)}")

# ========================================
# EJERCICIO 6: Calculadora Simple
# ========================================
print("\n🧮 EJERCICIO 6: Calculadora Simple")
print("-" * 40)

def calculadora_simple():
    """Una calculadora simple que usa las funciones anteriores"""
    print("Calculadora Simple")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Promedio de lista")
    
    opcion = input("Selecciona una opción (1-5): ")
    
    if opcion in ["1", "2", "3", "4"]:
        try:
            a = float(input("Primer número: "))
            b = float(input("Segundo número: "))
            
            if opcion == "1":
                resultado = a + b
                print(f"Resultado: {a} + {b} = {resultado}")
            elif opcion == "2":
                resultado = a - b
                print(f"Resultado: {a} - {b} = {resultado}")
            elif opcion == "3":
                resultado = a * b
                print(f"Resultado: {a} × {b} = {resultado}")
            elif opcion == "4":
                if b != 0:
                    resultado = a / b
                    print(f"Resultado: {a} ÷ {b} = {resultado}")
                else:
                    print("Error: No se puede dividir por cero")
        except ValueError:
            print("Error: Ingresa números válidos")
    
    elif opcion == "5":
        try:
            numeros_str = input("Ingresa números separados por comas: ")
            numeros = [float(x.strip()) for x in numeros_str.split(",")]
            promedio = calcular_promedio(numeros)
            print(f"Promedio: {promedio:.2f}")
        except ValueError:
            print("Error: Ingresa números válidos separados por comas")
    else:
        print("Opción inválida")

# Descomenta la siguiente línea para probar la calculadora
# calculadora_simple()

print("\n🎉 ¡Ejercicios completados! ¡Buen trabajo!")
