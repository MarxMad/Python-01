#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Contraseñas - Versión Simple
Autor: Aprendiz de Python
Descripción: Generador básico de contraseñas seguras con diferentes opciones
"""

import random
import string

class GeneradorPassword:
    """Clase para generar contraseñas seguras"""
    
    def __init__(self):
        self.minusculas = string.ascii_lowercase
        self.mayusculas = string.ascii_uppercase
        self.numeros = string.digits
        self.simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.simbolos_seguros = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def mostrar_menu(self):
        """Muestra el menú principal"""
        print("\n" + "="*50)
        print("🔐 GENERADOR DE CONTRASEÑAS 🔐")
        print("="*50)
        print("1. Generar contraseña simple")
        print("2. Generar contraseña segura")
        print("3. Generar contraseña personalizada")
        print("4. Verificar fortaleza de contraseña")
        print("5. Generar múltiples contraseñas")
        print("6. Salir")
        print("="*50)
    
    def generar_password_simple(self, longitud=8):
        """Genera una contraseña simple con letras y números"""
        caracteres = self.minusculas + self.mayusculas + self.numeros
        password = ''.join(random.choice(caracteres) for _ in range(longitud))
        return password
    
    def generar_password_segura(self, longitud=12):
        """Genera una contraseña segura con todos los tipos de caracteres"""
        # Asegurar que tenga al menos un carácter de cada tipo
        password = [
            random.choice(self.minusculas),
            random.choice(self.mayusculas),
            random.choice(self.numeros),
            random.choice(self.simbolos)
        ]
        
        # Completar con caracteres aleatorios
        todos_caracteres = self.minusculas + self.mayusculas + self.numeros + self.simbolos
        for _ in range(longitud - 4):
            password.append(random.choice(todos_caracteres))
        
        # Mezclar la contraseña
        random.shuffle(password)
        return ''.join(password)
    
    def generar_password_personalizada(self):
        """Genera una contraseña con opciones personalizadas"""
        print("\n🔧 CONFIGURACIÓN PERSONALIZADA")
        print("-" * 35)
        
        # Solicitar longitud
        while True:
            try:
                longitud = int(input("Longitud de la contraseña (8-50): "))
                if 8 <= longitud <= 50:
                    break
                else:
                    print("❌ La longitud debe estar entre 8 y 50")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Solicitar tipos de caracteres
        print("\nTipos de caracteres a incluir:")
        incluir_minusculas = input("¿Incluir letras minúsculas? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_mayusculas = input("¿Incluir letras mayúsculas? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_numeros = input("¿Incluir números? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_simbolos = input("¿Incluir símbolos? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        
        # Verificar que al menos un tipo esté seleccionado
        if not any([incluir_minusculas, incluir_mayusculas, incluir_numeros, incluir_simbolos]):
            print("❌ Debes seleccionar al menos un tipo de carácter")
            return None
        
        # Construir conjunto de caracteres
        caracteres = ""
        if incluir_minusculas:
            caracteres += self.minusculas
        if incluir_mayusculas:
            caracteres += self.mayusculas
        if incluir_numeros:
            caracteres += self.numeros
        if incluir_simbolos:
            caracteres += self.simbolos
        
        # Generar contraseña
        password = ''.join(random.choice(caracteres) for _ in range(longitud))
        return password
    
    def verificar_fortaleza(self, password):
        """Verifica la fortaleza de una contraseña"""
        puntuacion = 0
        criterios = []
        
        # Longitud
        if len(password) >= 8:
            puntuacion += 1
            criterios.append("✅ Longitud adecuada (8+ caracteres)")
        else:
            criterios.append("❌ Muy corta (menos de 8 caracteres)")
        
        # Letras minúsculas
        if any(c.islower() for c in password):
            puntuacion += 1
            criterios.append("✅ Contiene letras minúsculas")
        else:
            criterios.append("❌ No contiene letras minúsculas")
        
        # Letras mayúsculas
        if any(c.isupper() for c in password):
            puntuacion += 1
            criterios.append("✅ Contiene letras mayúsculas")
        else:
            criterios.append("❌ No contiene letras mayúsculas")
        
        # Números
        if any(c.isdigit() for c in password):
            puntuacion += 1
            criterios.append("✅ Contiene números")
        else:
            criterios.append("❌ No contiene números")
        
        # Símbolos
        if any(c in self.simbolos for c in password):
            puntuacion += 1
            criterios.append("✅ Contiene símbolos")
        else:
            criterios.append("❌ No contiene símbolos")
        
        # Caracteres únicos
        caracteres_unicos = len(set(password))
        if caracteres_unicos >= len(password) * 0.7:
            puntuacion += 1
            criterios.append("✅ Buena variedad de caracteres")
        else:
            criterios.append("❌ Poca variedad de caracteres")
        
        # Determinar nivel de fortaleza
        if puntuacion <= 2:
            nivel = "🔴 MUY DÉBIL"
        elif puntuacion <= 3:
            nivel = "🟠 DÉBIL"
        elif puntuacion <= 4:
            nivel = "🟡 MEDIA"
        elif puntuacion <= 5:
            nivel = "🟢 FUERTE"
        else:
            nivel = "🟢 MUY FUERTE"
        
        return {
            "puntuacion": puntuacion,
            "maximo": 6,
            "nivel": nivel,
            "criterios": criterios
        }
    
    def generar_multiples_passwords(self):
        """Genera múltiples contraseñas"""
        print("\n🔢 GENERAR MÚLTIPLES CONTRASEÑAS")
        print("-" * 40)
        
        # Solicitar cantidad
        while True:
            try:
                cantidad = int(input("¿Cuántas contraseñas generar? (1-20): "))
                if 1 <= cantidad <= 20:
                    break
                else:
                    print("❌ La cantidad debe estar entre 1 y 20")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Solicitar longitud
        while True:
            try:
                longitud = int(input("Longitud de cada contraseña (8-50): "))
                if 8 <= longitud <= 50:
                    break
                else:
                    print("❌ La longitud debe estar entre 8 y 50")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Solicitar tipo
        print("\nTipo de contraseña:")
        print("1. Simple (letras y números)")
        print("2. Segura (letras, números y símbolos)")
        
        while True:
            try:
                tipo = int(input("Selecciona tipo (1-2): "))
                if tipo in [1, 2]:
                    break
                else:
                    print("❌ Selecciona 1 o 2")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Generar contraseñas
        print(f"\n🔐 {cantidad} CONTRASEÑAS GENERADAS:")
        print("-" * 50)
        
        for i in range(cantidad):
            if tipo == 1:
                password = self.generar_password_simple(longitud)
            else:
                password = self.generar_password_segura(longitud)
            
            print(f"{i+1:2d}. {password}")
        
        print("-" * 50)
    
    def mostrar_analisis_password(self, password):
        """Muestra un análisis detallado de la contraseña"""
        print(f"\n🔍 ANÁLISIS DE CONTRASEÑA")
        print("-" * 30)
        print(f"Contraseña: {password}")
        print(f"Longitud: {len(password)} caracteres")
        
        # Contar tipos de caracteres
        minusculas = sum(1 for c in password if c.islower())
        mayusculas = sum(1 for c in password if c.isupper())
        numeros = sum(1 for c in password if c.isdigit())
        simbolos = sum(1 for c in password if c in self.simbolos)
        
        print(f"Letras minúsculas: {minusculas}")
        print(f"Letras mayúsculas: {mayusculas}")
        print(f"Números: {numeros}")
        print(f"Símbolos: {simbolos}")
        
        # Verificar fortaleza
        fortaleza = self.verificar_fortaleza(password)
        print(f"\nFortaleza: {fortaleza['nivel']} ({fortaleza['puntuacion']}/{fortaleza['maximo']})")
        
        print("\nCriterios:")
        for criterio in fortaleza['criterios']:
            print(f"  {criterio}")
    
    def ejecutar(self):
        """Ejecuta la aplicación principal"""
        print("🔐 ¡BIENVENIDO AL GENERADOR DE CONTRASEÑAS! 🔐")
        print("Desarrollado en Python 🐍")
        print("¡Genera contraseñas seguras y protege tus cuentas! 🛡️")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-6): ")
                
                if opcion == "1":
                    longitud = int(input("Longitud de la contraseña (8-50): ") or "8")
                    if 8 <= longitud <= 50:
                        password = self.generar_password_simple(longitud)
                        print(f"\n🔐 Contraseña generada: {password}")
                        self.mostrar_analisis_password(password)
                    else:
                        print("❌ Longitud inválida")
                
                elif opcion == "2":
                    longitud = int(input("Longitud de la contraseña (8-50): ") or "12")
                    if 8 <= longitud <= 50:
                        password = self.generar_password_segura(longitud)
                        print(f"\n🔐 Contraseña segura generada: {password}")
                        self.mostrar_analisis_password(password)
                    else:
                        print("❌ Longitud inválida")
                
                elif opcion == "3":
                    password = self.generar_password_personalizada()
                    if password:
                        print(f"\n🔐 Contraseña personalizada: {password}")
                        self.mostrar_analisis_password(password)
                
                elif opcion == "4":
                    password = input("Ingresa la contraseña a verificar: ")
                    if password:
                        self.mostrar_analisis_password(password)
                    else:
                        print("❌ Contraseña vacía")
                
                elif opcion == "5":
                    self.generar_multiples_passwords()
                
                elif opcion == "6":
                    print("\n👋 ¡Gracias por usar el Generador de Contraseñas! 👋")
                    print("¡Recuerda usar contraseñas seguras! 🛡️")
                    break
                
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-6")
                    
            except ValueError:
                print("❌ Ingresa un número válido")
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar la aplicación
if __name__ == "__main__":
    generador = GeneradorPassword()
    generador.ejecutar()
