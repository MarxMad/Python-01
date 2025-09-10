#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Contraseñas - Versión Avanzada
Autor: Aprendiz de Python
Descripción: Generador avanzado con análisis de seguridad, patrones y más opciones
"""

import random
import string
import secrets
import hashlib
import json
import os
from datetime import datetime
import re

class AnalizadorSeguridad:
    """Clase para analizar la seguridad de contraseñas"""
    
    def __init__(self):
        self.patrones_comunes = [
            r'password', r'123456', r'qwerty', r'abc123', r'admin',
            r'letmein', r'welcome', r'monkey', r'dragon', r'master'
        ]
        self.secuencias = [
            'abcdefghijklmnopqrstuvwxyz',
            'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
            '0123456789',
            'qwertyuiop',
            'asdfghjkl',
            'zxcvbnm'
        ]
    
    def calcular_entropia(self, password):
        """Calcula la entropía de una contraseña"""
        caracteres_unicos = len(set(password))
        longitud = len(password)
        
        # Calcular entropía en bits
        if caracteres_unicos > 0:
            entropia = longitud * (caracteres_unicos ** 0.5)
        else:
            entropia = 0
        
        return entropia
    
    def detectar_patrones(self, password):
        """Detecta patrones comunes en la contraseña"""
        patrones_encontrados = []
        password_lower = password.lower()
        
        # Verificar patrones comunes
        for patron in self.patrones_comunes:
            if re.search(patron, password_lower):
                patrones_encontrados.append(f"Patrón común: {patron}")
        
        # Verificar secuencias
        for secuencia in self.secuencias:
            if secuencia.lower() in password_lower or secuencia in password:
                patrones_encontrados.append(f"Secuencia detectada: {secuencia}")
        
        # Verificar repeticiones
        if len(set(password)) < len(password) * 0.5:
            patrones_encontrados.append("Muchas repeticiones de caracteres")
        
        return patrones_encontrados
    
    def calcular_tiempo_crack(self, password):
        """Calcula el tiempo estimado para crackear la contraseña"""
        entropia = self.calcular_entropia(password)
        
        # Asumiendo 1 billón de intentos por segundo
        intentos_por_segundo = 1e12
        intentos_totales = 2 ** entropia
        
        segundos = intentos_totales / intentos_por_segundo
        
        if segundos < 60:
            return f"{segundos:.2f} segundos"
        elif segundos < 3600:
            return f"{segundos/60:.2f} minutos"
        elif segundos < 86400:
            return f"{segundos/3600:.2f} horas"
        elif segundos < 31536000:
            return f"{segundos/86400:.2f} días"
        else:
            return f"{segundos/31536000:.2f} años"

class GeneradorPasswordAvanzado:
    """Clase principal para generar contraseñas avanzadas"""
    
    def __init__(self):
        self.minusculas = string.ascii_lowercase
        self.mayusculas = string.ascii_uppercase
        self.numeros = string.digits
        self.simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.simbolos_extendidos = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
        self.analizador = AnalizadorSeguridad()
        self.archivo_historial = "historial_passwords.json"
        self.historial = self.cargar_historial()
    
    def cargar_historial(self):
        """Carga el historial de contraseñas generadas"""
        if os.path.exists(self.archivo_historial):
            try:
                with open(self.archivo_historial, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def guardar_historial(self):
        """Guarda el historial de contraseñas"""
        try:
            with open(self.archivo_historial, 'w', encoding='utf-8') as f:
                json.dump(self.historial, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"❌ Error al guardar historial: {e}")
    
    def agregar_al_historial(self, password, tipo, configuracion):
        """Agrega una contraseña al historial"""
        entrada = {
            "password": password,
            "tipo": tipo,
            "configuracion": configuracion,
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "hash": hashlib.sha256(password.encode()).hexdigest()[:16]
        }
        self.historial.append(entrada)
        
        # Mantener solo las últimas 100 entradas
        if len(self.historial) > 100:
            self.historial = self.historial[-100:]
        
        self.guardar_historial()
    
    def mostrar_menu(self):
        """Muestra el menú principal"""
        print("\n" + "="*60)
        print("🔐 GENERADOR DE CONTRASEÑAS AVANZADO 🔐")
        print("="*60)
        print("1. Generar contraseña segura")
        print("2. Generar contraseña personalizada")
        print("3. Generar contraseña memorable")
        print("4. Generar contraseña con patrones")
        print("5. Verificar fortaleza de contraseña")
        print("6. Generar múltiples contraseñas")
        print("7. Ver historial de contraseñas")
        print("8. Análisis de seguridad avanzado")
        print("9. Generar contraseña para sitio web")
        print("10. Salir")
        print("="*60)
    
    def generar_password_segura(self, longitud=16):
        """Genera una contraseña segura usando secrets"""
        # Asegurar que tenga al menos un carácter de cada tipo
        password = [
            secrets.choice(self.minusculas),
            secrets.choice(self.mayusculas),
            secrets.choice(self.numeros),
            secrets.choice(self.simbolos)
        ]
        
        # Completar con caracteres aleatorios
        todos_caracteres = self.minusculas + self.mayusculas + self.numeros + self.simbolos
        for _ in range(longitud - 4):
            password.append(secrets.choice(todos_caracteres))
        
        # Mezclar la contraseña
        random.shuffle(password)
        password_final = ''.join(password)
        
        # Agregar al historial
        self.agregar_al_historial(password_final, "Segura", {"longitud": longitud})
        
        return password_final
    
    def generar_password_personalizada(self):
        """Genera una contraseña con opciones avanzadas"""
        print("\n🔧 CONFIGURACIÓN AVANZADA")
        print("-" * 35)
        
        # Solicitar longitud
        while True:
            try:
                longitud = int(input("Longitud de la contraseña (8-100): "))
                if 8 <= longitud <= 100:
                    break
                else:
                    print("❌ La longitud debe estar entre 8 y 100")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Solicitar tipos de caracteres
        print("\nTipos de caracteres a incluir:")
        incluir_minusculas = input("¿Incluir letras minúsculas? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_mayusculas = input("¿Incluir letras mayúsculas? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_numeros = input("¿Incluir números? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_simbolos = input("¿Incluir símbolos básicos? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        incluir_simbolos_ext = input("¿Incluir símbolos extendidos? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        
        # Verificar que al menos un tipo esté seleccionado
        if not any([incluir_minusculas, incluir_mayusculas, incluir_numeros, incluir_simbolos, incluir_simbolos_ext]):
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
        if incluir_simbolos_ext:
            caracteres += self.simbolos_extendidos
        
        # Generar contraseña
        password = ''.join(secrets.choice(caracteres) for _ in range(longitud))
        
        # Agregar al historial
        config = {
            "longitud": longitud,
            "minusculas": incluir_minusculas,
            "mayusculas": incluir_mayusculas,
            "numeros": incluir_numeros,
            "simbolos": incluir_simbolos,
            "simbolos_extendidos": incluir_simbolos_ext
        }
        self.agregar_al_historial(password, "Personalizada", config)
        
        return password
    
    def generar_password_memorable(self):
        """Genera una contraseña memorable pero segura"""
        print("\n🧠 CONTRASEÑA MEMORABLE")
        print("-" * 30)
        
        # Listas de palabras
        palabras = [
            "gato", "perro", "casa", "arbol", "sol", "luna", "estrella",
            "mar", "montaña", "río", "bosque", "flor", "pájaro", "pez",
            "libro", "música", "arte", "danza", "viaje", "sueño"
        ]
        
        # Seleccionar palabras
        num_palabras = int(input("¿Cuántas palabras usar? (2-4): ") or "3")
        if num_palabras < 2:
            num_palabras = 2
        elif num_palabras > 4:
            num_palabras = 4
        
        palabras_seleccionadas = random.sample(palabras, num_palabras)
        
        # Construir contraseña
        password = ""
        for i, palabra in enumerate(palabras_seleccionadas):
            if i > 0:
                # Agregar separador aleatorio
                separadores = ["", "-", "_", ".", "!"]
                password += random.choice(separadores)
            
            # Capitalizar aleatoriamente
            if random.choice([True, False]):
                palabra = palabra.capitalize()
            
            password += palabra
        
        # Agregar números
        num_numeros = int(input("¿Cuántos números agregar? (0-4): ") or "2")
        for _ in range(num_numeros):
            password += str(random.randint(0, 9))
        
        # Agregar al historial
        self.agregar_al_historial(password, "Memorable", {
            "palabras": palabras_seleccionadas,
            "num_palabras": num_palabras,
            "num_numeros": num_numeros
        })
        
        return password
    
    def generar_password_patrones(self):
        """Genera contraseñas con patrones específicos"""
        print("\n🎨 CONTRASEÑAS CON PATRONES")
        print("-" * 35)
        print("1. Alternando mayúsculas y minúsculas")
        print("2. Grupos de caracteres")
        print("3. Patrón de teclado")
        print("4. Patrón numérico")
        
        try:
            opcion = int(input("Selecciona un patrón (1-4): "))
            
            if opcion == 1:
                return self._generar_alternando()
            elif opcion == 2:
                return self._generar_grupos()
            elif opcion == 3:
                return self._generar_teclado()
            elif opcion == 4:
                return self._generar_numerico()
            else:
                print("❌ Opción inválida")
                return None
        except ValueError:
            print("❌ Ingresa un número válido")
            return None
    
    def _generar_alternando(self):
        """Genera contraseña alternando mayúsculas y minúsculas"""
        longitud = int(input("Longitud (8-50): ") or "12")
        caracteres = self.minusculas + self.mayusculas + self.numeros
        
        password = ""
        for i in range(longitud):
            if i % 2 == 0:
                password += random.choice(self.minusculas)
            else:
                password += random.choice(self.mayusculas)
        
        # Agregar algunos números
        for _ in range(2):
            pos = random.randint(0, len(password))
            password = password[:pos] + str(random.randint(0, 9)) + password[pos:]
        
        self.agregar_al_historial(password, "Alternando", {"longitud": longitud})
        return password
    
    def _generar_grupos(self):
        """Genera contraseña en grupos de caracteres"""
        longitud = int(input("Longitud (8-50): ") or "12")
        grupo_size = int(input("Tamaño de grupo (2-4): ") or "3")
        
        password = ""
        for i in range(0, longitud, grupo_size):
            grupo = ""
            for j in range(grupo_size):
                if j == 0:
                    grupo += random.choice(self.mayusculas)
                elif j == 1:
                    grupo += random.choice(self.minusculas)
                else:
                    grupo += random.choice(self.numeros)
            
            password += grupo
            if i + grupo_size < longitud:
                password += "-"
        
        self.agregar_al_historial(password, "Grupos", {"longitud": longitud, "grupo_size": grupo_size})
        return password
    
    def _generar_teclado(self):
        """Genera contraseña basada en patrones de teclado"""
        patrones = [
            "qwerty", "asdfgh", "zxcvbn", "qazwsx", "edcrfv",
            "rfvtgb", "tgbyhn", "yhnujm", "ikm", "olp"
        ]
        
        password = ""
        for _ in range(3):
            patron = random.choice(patrones)
            password += patron
        
        # Agregar números
        for _ in range(2):
            password += str(random.randint(0, 9))
        
        self.agregar_al_historial(password, "Teclado", {"patrones": patrones[:3]})
        return password
    
    def _generar_numerico(self):
        """Genera contraseña con patrón numérico"""
        longitud = int(input("Longitud (8-50): ") or "12")
        
        # Generar números con patrón
        password = ""
        for i in range(longitud):
            if i % 3 == 0:
                password += str(random.randint(1, 9))
            else:
                password += str(random.randint(0, 9))
        
        self.agregar_al_historial(password, "Numérico", {"longitud": longitud})
        return password
    
    def verificar_fortaleza_avanzada(self, password):
        """Verifica la fortaleza de una contraseña con análisis avanzado"""
        print(f"\n🔍 ANÁLISIS AVANZADO DE SEGURIDAD")
        print("-" * 40)
        print(f"Contraseña: {password}")
        print(f"Longitud: {len(password)} caracteres")
        
        # Análisis básico
        minusculas = sum(1 for c in password if c.islower())
        mayusculas = sum(1 for c in password if c.isupper())
        numeros = sum(1 for c in password if c.isdigit())
        simbolos = sum(1 for c in password if c in self.simbolos + self.simbolos_extendidos)
        
        print(f"\n📊 Composición:")
        print(f"  Letras minúsculas: {minusculas}")
        print(f"  Letras mayúsculas: {mayusculas}")
        print(f"  Números: {numeros}")
        print(f"  Símbolos: {simbolos}")
        
        # Entropía
        entropia = self.analizador.calcular_entropia(password)
        print(f"\n🧮 Entropía: {entropia:.2f} bits")
        
        # Tiempo de crack
        tiempo_crack = self.analizador.calcular_tiempo_crack(password)
        print(f"⏰ Tiempo estimado para crackear: {tiempo_crack}")
        
        # Patrones detectados
        patrones = self.analizador.detectar_patrones(password)
        if patrones:
            print(f"\n⚠️ Patrones detectados:")
            for patron in patrones:
                print(f"  - {patron}")
        else:
            print(f"\n✅ No se detectaron patrones comunes")
        
        # Puntuación de seguridad
        puntuacion = 0
        if len(password) >= 12:
            puntuacion += 2
        elif len(password) >= 8:
            puntuacion += 1
        
        if minusculas > 0:
            puntuacion += 1
        if mayusculas > 0:
            puntuacion += 1
        if numeros > 0:
            puntuacion += 1
        if simbolos > 0:
            puntuacion += 1
        
        if entropia > 50:
            puntuacion += 2
        elif entropia > 30:
            puntuacion += 1
        
        if not patrones:
            puntuacion += 1
        
        # Nivel de seguridad
        if puntuacion <= 3:
            nivel = "🔴 MUY DÉBIL"
        elif puntuacion <= 5:
            nivel = "🟠 DÉBIL"
        elif puntuacion <= 7:
            nivel = "🟡 MEDIA"
        elif puntuacion <= 9:
            nivel = "🟢 FUERTE"
        else:
            nivel = "🟢 MUY FUERTE"
        
        print(f"\n🛡️ Nivel de seguridad: {nivel} ({puntuacion}/10)")
        
        return {
            "puntuacion": puntuacion,
            "nivel": nivel,
            "entropia": entropia,
            "tiempo_crack": tiempo_crack,
            "patrones": patrones
        }
    
    def generar_multiples_passwords(self):
        """Genera múltiples contraseñas con diferentes configuraciones"""
        print("\n🔢 GENERAR MÚLTIPLES CONTRASEÑAS")
        print("-" * 40)
        
        # Solicitar cantidad
        while True:
            try:
                cantidad = int(input("¿Cuántas contraseñas generar? (1-50): "))
                if 1 <= cantidad <= 50:
                    break
                else:
                    print("❌ La cantidad debe estar entre 1 y 50")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Solicitar longitud
        while True:
            try:
                longitud = int(input("Longitud de cada contraseña (8-100): "))
                if 8 <= longitud <= 100:
                    break
                else:
                    print("❌ La longitud debe estar entre 8 y 100")
            except ValueError:
                print("❌ Ingresa un número válido")
        
        # Generar contraseñas
        print(f"\n🔐 {cantidad} CONTRASEÑAS GENERADAS:")
        print("-" * 60)
        
        passwords = []
        for i in range(cantidad):
            password = self.generar_password_segura(longitud)
            passwords.append(password)
            print(f"{i+1:2d}. {password}")
        
        print("-" * 60)
        
        # Mostrar estadísticas
        entropias = [self.analizador.calcular_entropia(p) for p in passwords]
        entropia_promedio = sum(entropias) / len(entropias)
        print(f"📊 Entropía promedio: {entropia_promedio:.2f} bits")
        
        return passwords
    
    def mostrar_historial(self):
        """Muestra el historial de contraseñas generadas"""
        if not self.historial:
            print("📭 No hay contraseñas en el historial")
            return
        
        print(f"\n📚 HISTORIAL DE CONTRASEÑAS ({len(self.historial)} entradas)")
        print("-" * 70)
        
        for i, entrada in enumerate(self.historial[-10:], 1):  # Mostrar últimas 10
            print(f"{i:2d}. {entrada['password']}")
            print(f"    Tipo: {entrada['tipo']} | Fecha: {entrada['fecha']}")
            print(f"    Hash: {entrada['hash']}")
            print()
    
    def generar_password_sitio_web(self):
        """Genera contraseña específica para un sitio web"""
        print("\n🌐 CONTRASEÑA PARA SITIO WEB")
        print("-" * 35)
        
        sitio = input("Nombre del sitio web: ").strip()
        if not sitio:
            print("❌ Nombre del sitio no puede estar vacío")
            return None
        
        # Generar contraseña base
        password_base = self.generar_password_segura(12)
        
        # Agregar identificador del sitio (opcional)
        agregar_identificador = input("¿Agregar identificador del sitio? (s/n): ").lower() in ['s', 'si', 'sí', 'y', 'yes']
        
        if agregar_identificador:
            # Crear identificador único del sitio
            sitio_hash = hashlib.md5(sitio.encode()).hexdigest()[:4]
            password_final = f"{password_base}_{sitio_hash}"
        else:
            password_final = password_base
        
        # Agregar al historial
        self.agregar_al_historial(password_final, "Sitio Web", {
            "sitio": sitio,
            "con_identificador": agregar_identificador
        })
        
        print(f"\n🔐 Contraseña para {sitio}: {password_final}")
        return password_final
    
    def ejecutar(self):
        """Ejecuta la aplicación principal"""
        print("🔐 ¡BIENVENIDO AL GENERADOR DE CONTRASEÑAS AVANZADO! 🔐")
        print("Desarrollado en Python 🐍")
        print("¡Genera contraseñas ultra-seguras y protege tus cuentas! 🛡️")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-10): ")
                
                if opcion == "1":
                    longitud = int(input("Longitud de la contraseña (8-100): ") or "16")
                    if 8 <= longitud <= 100:
                        password = self.generar_password_segura(longitud)
                        print(f"\n🔐 Contraseña segura generada: {password}")
                        self.verificar_fortaleza_avanzada(password)
                    else:
                        print("❌ Longitud inválida")
                
                elif opcion == "2":
                    password = self.generar_password_personalizada()
                    if password:
                        print(f"\n🔐 Contraseña personalizada: {password}")
                        self.verificar_fortaleza_avanzada(password)
                
                elif opcion == "3":
                    password = self.generar_password_memorable()
                    if password:
                        print(f"\n🔐 Contraseña memorable: {password}")
                        self.verificar_fortaleza_avanzada(password)
                
                elif opcion == "4":
                    password = self.generar_password_patrones()
                    if password:
                        print(f"\n🔐 Contraseña con patrón: {password}")
                        self.verificar_fortaleza_avanzada(password)
                
                elif opcion == "5":
                    password = input("Ingresa la contraseña a verificar: ")
                    if password:
                        self.verificar_fortaleza_avanzada(password)
                    else:
                        print("❌ Contraseña vacía")
                
                elif opcion == "6":
                    self.generar_multiples_passwords()
                
                elif opcion == "7":
                    self.mostrar_historial()
                
                elif opcion == "8":
                    password = input("Ingresa la contraseña para análisis avanzado: ")
                    if password:
                        self.verificar_fortaleza_avanzada(password)
                    else:
                        print("❌ Contraseña vacía")
                
                elif opcion == "9":
                    self.generar_password_sitio_web()
                
                elif opcion == "10":
                    print("\n👋 ¡Gracias por usar el Generador de Contraseñas Avanzado! 👋")
                    print("¡Recuerda usar contraseñas seguras y únicas! 🛡️")
                    break
                
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-10")
                    
            except ValueError:
                print("❌ Ingresa un número válido")
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego! 👋")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")

# Ejecutar la aplicación
if __name__ == "__main__":
    generador = GeneradorPasswordAvanzado()
    generador.ejecutar()
