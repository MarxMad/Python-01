#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejercicios de Práctica - Generador de Contraseñas
Autor: Aprendiz de Python
Descripción: Ejercicios para practicar conceptos de seguridad y generación aleatoria
"""

import random
import string
import secrets
import hashlib
import re

# ========================================
# EJERCICIO 1: Generación Básica de Contraseñas
# ========================================
print("🔐 EJERCICIO 1: Generación Básica de Contraseñas")
print("-" * 60)

def generar_password_basica(longitud=8):
    """Genera una contraseña básica con letras y números"""
    caracteres = string.ascii_letters + string.digits
    password = ''.join(random.choice(caracteres) for _ in range(longitud))
    return password

def generar_password_segura(longitud=12):
    """Genera una contraseña segura con todos los tipos de caracteres"""
    minusculas = string.ascii_lowercase
    mayusculas = string.ascii_uppercase
    numeros = string.digits
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Asegurar que tenga al menos un carácter de cada tipo
    password = [
        random.choice(minusculas),
        random.choice(mayusculas),
        random.choice(numeros),
        random.choice(simbolos)
    ]
    
    # Completar con caracteres aleatorios
    todos_caracteres = minusculas + mayusculas + numeros + simbolos
    for _ in range(longitud - 4):
        password.append(random.choice(todos_caracteres))
    
    # Mezclar la contraseña
    random.shuffle(password)
    return ''.join(password)

# Probar generación básica
print("Contraseñas básicas generadas:")
for i in range(3):
    password = generar_password_basica(10)
    print(f"  {i+1}. {password}")

print("\nContraseñas seguras generadas:")
for i in range(3):
    password = generar_password_segura(12)
    print(f"  {i+1}. {password}")

# ========================================
# EJERCICIO 2: Análisis de Fortaleza
# ========================================
print("\n🛡️ EJERCICIO 2: Análisis de Fortaleza")
print("-" * 50)

def analizar_fortaleza(password):
    """Analiza la fortaleza de una contraseña"""
    puntuacion = 0
    criterios = []
    
    # Longitud
    if len(password) >= 12:
        puntuacion += 2
        criterios.append("✅ Longitud excelente (12+ caracteres)")
    elif len(password) >= 8:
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
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if any(c in simbolos for c in password):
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
    
    # Determinar nivel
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

def mostrar_analisis(password):
    """Muestra el análisis de una contraseña"""
    print(f"\n🔍 Análisis de: {password}")
    print(f"Longitud: {len(password)} caracteres")
    
    analisis = analizar_fortaleza(password)
    print(f"Fortaleza: {analisis['nivel']} ({analisis['puntuacion']}/{analisis['maximo']})")
    
    print("Criterios:")
    for criterio in analisis['criterios']:
        print(f"  {criterio}")

# Probar análisis
passwords_prueba = [
    "123456",
    "password",
    "MyPassword123",
    "MySecureP@ssw0rd!",
    generar_password_segura(16)
]

for password in passwords_prueba:
    mostrar_analisis(password)

# ========================================
# EJERCICIO 3: Detección de Patrones
# ========================================
print("\n🔍 EJERCICIO 3: Detección de Patrones")
print("-" * 50)

def detectar_patrones_comunes(password):
    """Detecta patrones comunes en contraseñas"""
    patrones = []
    password_lower = password.lower()
    
    # Patrones comunes
    patrones_comunes = [
        r'password', r'123456', r'qwerty', r'abc123', r'admin',
        r'letmein', r'welcome', r'monkey', r'dragon', r'master'
    ]
    
    for patron in patrones_comunes:
        if re.search(patron, password_lower):
            patrones.append(f"Patrón común: {patron}")
    
    # Secuencias
    secuencias = [
        'abcdefghijklmnopqrstuvwxyz',
        'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
        '0123456789',
        'qwertyuiop',
        'asdfghjkl',
        'zxcvbnm'
    ]
    
    for secuencia in secuencias:
        if secuencia.lower() in password_lower or secuencia in password:
            patrones.append(f"Secuencia detectada: {secuencia}")
    
    # Repeticiones
    if len(set(password)) < len(password) * 0.5:
        patrones.append("Muchas repeticiones de caracteres")
    
    return patrones

def analizar_patrones(password):
    """Analiza patrones en una contraseña"""
    print(f"\n🔍 Análisis de patrones: {password}")
    
    patrones = detectar_patrones_comunes(password)
    if patrones:
        print("⚠️ Patrones detectados:")
        for patron in patrones:
            print(f"  - {patron}")
    else:
        print("✅ No se detectaron patrones comunes")
    
    # Análisis de caracteres
    minusculas = sum(1 for c in password if c.islower())
    mayusculas = sum(1 for c in password if c.isupper())
    numeros = sum(1 for c in password if c.isdigit())
    simbolos = sum(1 for c in password if c in "!@#$%^&*()_+-=[]{}|;:,.<>?")
    
    print(f"\n📊 Composición:")
    print(f"  Minúsculas: {minusculas}")
    print(f"  Mayúsculas: {mayusculas}")
    print(f"  Números: {numeros}")
    print(f"  Símbolos: {simbolos}")

# Probar detección de patrones
passwords_patrones = [
    "password123",
    "qwertyuiop",
    "123456789",
    "abcdefgh",
    "MySecureP@ssw0rd!"
]

for password in passwords_patrones:
    analizar_patrones(password)

# ========================================
# EJERCICIO 4: Generación con Secrets
# ========================================
print("\n🔒 EJERCICIO 4: Generación con Secrets")
print("-" * 50)

def generar_password_cryptographically_secure(longitud=16):
    """Genera una contraseña criptográficamente segura"""
    minusculas = string.ascii_lowercase
    mayusculas = string.ascii_uppercase
    numeros = string.digits
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Asegurar que tenga al menos un carácter de cada tipo
    password = [
        secrets.choice(minusculas),
        secrets.choice(mayusculas),
        secrets.choice(numeros),
        secrets.choice(simbolos)
    ]
    
    # Completar con caracteres aleatorios
    todos_caracteres = minusculas + mayusculas + numeros + simbolos
    for _ in range(longitud - 4):
        password.append(secrets.choice(todos_caracteres))
    
    # Mezclar la contraseña
    random.shuffle(password)
    return ''.join(password)

def generar_token_seguro(longitud=32):
    """Genera un token seguro"""
    caracteres = string.ascii_letters + string.digits
    return ''.join(secrets.choice(caracteres) for _ in range(longitud))

def generar_hash_password(password):
    """Genera un hash de la contraseña"""
    return hashlib.sha256(password.encode()).hexdigest()

# Probar generación segura
print("Contraseñas criptográficamente seguras:")
for i in range(3):
    password = generar_password_cryptographically_secure(16)
    print(f"  {i+1}. {password}")

print("\nTokens seguros:")
for i in range(3):
    token = generar_token_seguro(32)
    print(f"  {i+1}. {token}")

print("\nHashes de contraseñas:")
password_ejemplo = "MiContraseña123"
hash_password = generar_hash_password(password_ejemplo)
print(f"Contraseña: {password_ejemplo}")
print(f"Hash SHA256: {hash_password}")

# ========================================
# EJERCICIO 5: Contraseñas Memorable
# ========================================
print("\n🧠 EJERCICIO 5: Contraseñas Memorable")
print("-" * 50)

def generar_password_memorable():
    """Genera una contraseña memorable pero segura"""
    # Listas de palabras
    palabras = [
        "gato", "perro", "casa", "arbol", "sol", "luna", "estrella",
        "mar", "montaña", "río", "bosque", "flor", "pájaro", "pez",
        "libro", "música", "arte", "danza", "viaje", "sueño"
    ]
    
    # Seleccionar 3 palabras aleatorias
    palabras_seleccionadas = random.sample(palabras, 3)
    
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
    for _ in range(2):
        password += str(random.randint(0, 9))
    
    return password

def generar_password_frase():
    """Genera contraseña basada en una frase"""
    frases = [
        "El gato come pescado",
        "La luna brilla en el mar",
        "El sol sale por el este",
        "La música suena bien",
        "El viaje fue increíble"
    ]
    
    frase = random.choice(frases)
    
    # Crear contraseña tomando las primeras letras
    palabras = frase.split()
    password = ""
    
    for palabra in palabras:
        password += palabra[0].upper()
    
    # Agregar números
    for _ in range(2):
        password += str(random.randint(0, 9))
    
    return password, frase

# Probar contraseñas memorables
print("Contraseñas memorables:")
for i in range(3):
    password = generar_password_memorable()
    print(f"  {i+1}. {password}")

print("\nContraseñas basadas en frases:")
for i in range(3):
    password, frase = generar_password_frase()
    print(f"  {i+1}. {password} (de: '{frase}')")

# ========================================
# EJERCICIO 6: Validación de Contraseñas
# ========================================
print("\n✅ EJERCICIO 6: Validación de Contraseñas")
print("-" * 50)

def validar_password(password):
    """Valida una contraseña según criterios de seguridad"""
    errores = []
    advertencias = []
    
    # Longitud mínima
    if len(password) < 8:
        errores.append("La contraseña debe tener al menos 8 caracteres")
    elif len(password) < 12:
        advertencias.append("Se recomienda una longitud de al menos 12 caracteres")
    
    # Letras minúsculas
    if not any(c.islower() for c in password):
        errores.append("La contraseña debe contener al menos una letra minúscula")
    
    # Letras mayúsculas
    if not any(c.isupper() for c in password):
        errores.append("La contraseña debe contener al menos una letra mayúscula")
    
    # Números
    if not any(c.isdigit() for c in password):
        errores.append("La contraseña debe contener al menos un número")
    
    # Símbolos
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if not any(c in simbolos for c in password):
        advertencias.append("Se recomienda incluir símbolos especiales")
    
    # Patrones comunes
    patrones = detectar_patrones_comunes(password)
    if patrones:
        errores.append("La contraseña contiene patrones comunes")
    
    return {
        "valida": len(errores) == 0,
        "errores": errores,
        "advertencias": advertencias
    }

def mostrar_validacion(password):
    """Muestra el resultado de la validación"""
    print(f"\n✅ Validación de: {password}")
    
    resultado = validar_password(password)
    
    if resultado["valida"]:
        print("✅ Contraseña válida")
    else:
        print("❌ Contraseña inválida")
    
    if resultado["errores"]:
        print("Errores:")
        for error in resultado["errores"]:
            print(f"  - {error}")
    
    if resultado["advertencias"]:
        print("Advertencias:")
        for advertencia in resultado["advertencias"]:
            print(f"  - {advertencia}")

# Probar validación
passwords_validacion = [
    "123456",
    "password",
    "MyPassword123",
    "MySecureP@ssw0rd!",
    generar_password_segura(16)
]

for password in passwords_validacion:
    mostrar_validacion(password)

# ========================================
# EJERCICIO 7: Generador de Múltiples Contraseñas
# ========================================
print("\n🔢 EJERCICIO 7: Generador de Múltiples Contraseñas")
print("-" * 60)

def generar_multiples_passwords(cantidad, longitud, tipo="segura"):
    """Genera múltiples contraseñas"""
    passwords = []
    
    for _ in range(cantidad):
        if tipo == "basica":
            password = generar_password_basica(longitud)
        elif tipo == "segura":
            password = generar_password_segura(longitud)
        elif tipo == "memorable":
            password = generar_password_memorable()
        else:
            password = generar_password_cryptographically_secure(longitud)
        
        passwords.append(password)
    
    return passwords

def analizar_conjunto_passwords(passwords):
    """Analiza un conjunto de contraseñas"""
    print(f"\n📊 Análisis del conjunto de {len(passwords)} contraseñas:")
    
    # Longitudes
    longitudes = [len(p) for p in passwords]
    print(f"Longitud promedio: {sum(longitudes) / len(longitudes):.1f}")
    print(f"Longitud mínima: {min(longitudes)}")
    print(f"Longitud máxima: {max(longitudes)}")
    
    # Fortalezas
    fortalezas = [analizar_fortaleza(p)["puntuacion"] for p in passwords]
    print(f"Fortaleza promedio: {sum(fortalezas) / len(fortalezas):.1f}/6")
    
    # Patrones
    passwords_con_patrones = 0
    for password in passwords:
        if detectar_patrones_comunes(password):
            passwords_con_patrones += 1
    
    print(f"Contraseñas con patrones: {passwords_con_patrones}/{len(passwords)}")

# Probar generación múltiple
print("Generando 5 contraseñas seguras:")
passwords = generar_multiples_passwords(5, 12, "segura")
for i, password in enumerate(passwords, 1):
    print(f"  {i}. {password}")

analizar_conjunto_passwords(passwords)

print("\n🎉 ¡Ejercicios completados! ¡Buen trabajo! 🎉")
