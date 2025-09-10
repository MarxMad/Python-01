# 🎲 Juego de Adivinar Números

## Descripción
Proyecto de Python que implementa un juego donde el usuario debe adivinar un número aleatorio generado por la computadora.

## Archivos

### `juego_adivinar_simple.py`
Versión básica del juego con:
- Generación de números aleatorios
- Sistema de intentos limitados
- Validación de entrada
- Estadísticas básicas

### `juego_adivinar_avanzado.py`
Versión avanzada con:
- Múltiples niveles de dificultad
- Sistema de puntuación
- Estadísticas persistentes
- Interfaz mejorada

## Conceptos de Python Aprendidos

### 1. Generación de Números Aleatorios
```python
import random
numero_secreto = random.randint(1, 100)
```

### 2. Bucles y Condicionales
```python
while intentos < max_intentos:
    if numero_usuario == numero_secreto:
        print("¡Ganaste!")
        break
```

### 3. Manejo de Errores
```python
try:
    numero = int(input("Ingresa un número: "))
except ValueError:
    print("Error: Ingresa un número válido")
```

### 4. Clases y Objetos
```python
class JuegoAdivinar:
    def __init__(self):
        self.estadisticas = {}
```

### 5. Persistencia de Datos
```python
import json
with open('estadisticas.json', 'w') as f:
    json.dump(estadisticas, f)
```

## Cómo Ejecutar

```bash
# Versión simple
python3 juego_adivinar_simple.py

# Versión avanzada
python3 juego_adivinar_avanzado.py
```

## Niveles de Dificultad

- **Fácil**: 1-10, 5 intentos
- **Medio**: 1-50, 7 intentos
- **Difícil**: 1-100, 10 intentos
- **Extremo**: 1-1000, 15 intentos

## Características

- ✅ Sistema de puntuación
- ✅ Estadísticas persistentes
- ✅ Múltiples niveles
- ✅ Validación de entrada
- ✅ Interfaz amigable
- ✅ Manejo de errores
