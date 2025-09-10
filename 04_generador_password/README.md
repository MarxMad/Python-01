# 🔐 Generador de Contraseñas en Python

## Descripción
Proyecto de Python que implementa un generador de contraseñas seguro con múltiples opciones, análisis de fortaleza y funcionalidades avanzadas de seguridad.

## Archivos

### `generador_password_simple.py`
Versión básica con:
- Generación de contraseñas simples y seguras
- Configuración personalizada
- Verificación de fortaleza básica
- Generación de múltiples contraseñas
- Análisis de contraseñas

### `generador_password_avanzado.py`
Versión avanzada con:
- Generación criptográficamente segura
- Contraseñas memorables
- Patrones personalizados
- Análisis de seguridad avanzado
- Historial de contraseñas
- Generación para sitios web específicos
- Detección de patrones comunes

## Conceptos de Python Aprendidos

### 1. Generación Aleatoria Segura
```python
import secrets
password = ''.join(secrets.choice(caracteres) for _ in range(longitud))
```

### 2. Análisis de Strings
```python
def analizar_fortaleza(password):
    minusculas = sum(1 for c in password if c.islower())
    mayusculas = sum(1 for c in password if c.isupper())
    numeros = sum(1 for c in password if c.isdigit())
```

### 3. Expresiones Regulares
```python
import re
patrones_comunes = [r'password', r'123456', r'qwerty']
for patron in patrones_comunes:
    if re.search(patron, password.lower()):
        # Patrón detectado
```

### 4. Hashing y Seguridad
```python
import hashlib
hash_password = hashlib.sha256(password.encode()).hexdigest()
```

### 5. Persistencia de Datos
```python
import json
with open('historial.json', 'w') as f:
    json.dump(historial, f, ensure_ascii=False, indent=2)
```

### 6. Validación de Entrada
```python
def validar_password(password):
    errores = []
    if len(password) < 8:
        errores.append("Muy corta")
    return errores
```

## Funcionalidades

### Básicas
- ✅ Generación de contraseñas simples
- ✅ Generación de contraseñas seguras
- ✅ Configuración personalizada
- ✅ Verificación de fortaleza
- ✅ Generación múltiple

### Avanzadas
- 🔒 Generación criptográficamente segura
- 🧠 Contraseñas memorables
- 🎨 Patrones personalizados
- 🔍 Análisis de seguridad avanzado
- 📚 Historial de contraseñas
- 🌐 Generación para sitios web
- ⚠️ Detección de patrones comunes
- 🛡️ Análisis de entropía

## Cómo Ejecutar

```bash
# Versión simple
python3 generador_password_simple.py

# Versión avanzada
python3 generador_password_avanzado.py
```

## Tipos de Contraseñas

### 1. Contraseña Simple
- Letras mayúsculas y minúsculas
- Números
- Longitud configurable

### 2. Contraseña Segura
- Letras mayúsculas y minúsculas
- Números
- Símbolos especiales
- Garantiza al menos un carácter de cada tipo

### 3. Contraseña Memorable
- Basada en palabras comunes
- Separadores aleatorios
- Números agregados
- Fácil de recordar pero segura

### 4. Contraseña con Patrones
- Alternando mayúsculas/minúsculas
- Grupos de caracteres
- Patrones de teclado
- Patrones numéricos

## Análisis de Seguridad

### Criterios de Fortaleza
- **Longitud**: 8+ caracteres (recomendado 12+)
- **Variedad**: Letras, números, símbolos
- **Unicidad**: Caracteres únicos
- **Patrones**: Ausencia de patrones comunes
- **Entropía**: Medida de aleatoriedad

### Niveles de Seguridad
- 🔴 **MUY DÉBIL**: Fácil de adivinar
- 🟠 **DÉBIL**: Vulnerable a ataques
- 🟡 **MEDIA**: Aceptable para uso básico
- 🟢 **FUERTE**: Segura para la mayoría de usos
- 🟢 **MUY FUERTE**: Máxima seguridad

## Características Técnicas

- ✅ **Seguridad**: Uso de `secrets` para generación aleatoria
- ✅ **Análisis**: Detección de patrones y análisis de fortaleza
- ✅ **Persistencia**: Historial de contraseñas generadas
- ✅ **Validación**: Verificación de criterios de seguridad
- ✅ **Flexibilidad**: Múltiples tipos de generación
- ✅ **Interfaz**: Menús intuitivos y análisis detallado

## Mejores Prácticas de Seguridad

### 1. Longitud Mínima
- Mínimo 8 caracteres
- Recomendado 12+ caracteres
- Para máxima seguridad: 16+ caracteres

### 2. Variedad de Caracteres
- Letras mayúsculas y minúsculas
- Números
- Símbolos especiales
- Evitar patrones comunes

### 3. Unicidad
- Contraseña única para cada cuenta
- No reutilizar contraseñas
- Cambiar contraseñas regularmente

### 4. Almacenamiento Seguro
- Usar un gestor de contraseñas
- No compartir contraseñas
- Evitar almacenar en texto plano

## Próximas Mejoras

- 🔔 Notificaciones de contraseñas vencidas
- 📱 Interfaz gráfica con tkinter
- 🌐 Integración con gestores de contraseñas
- 🔄 Sincronización en la nube
- 👥 Generación de contraseñas para equipos
- 📊 Estadísticas de uso

## Aprendizaje

Este proyecto enseña conceptos importantes de Python:
- Generación aleatoria segura
- Análisis de strings y patrones
- Expresiones regulares
- Hashing y criptografía
- Validación de datos
- Persistencia de información
- Mejores prácticas de seguridad
