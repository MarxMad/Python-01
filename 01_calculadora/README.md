# 🧮 Calculadora en Python

## Descripción
Proyecto de Python que implementa una calculadora con operaciones matemáticas básicas y avanzadas.

## Archivos

### `calculadora_simple.py`
Versión básica con:
- Operaciones básicas (+, -, ×, ÷)
- Función de potencia
- Interfaz de menú
- Manejo de errores

### `calculadora_avanzada.py`
Versión avanzada con:
- Clases y objetos
- Funciones trigonométricas
- Historial de operaciones
- Interfaz mejorada

## Conceptos de Python Aprendidos

### 1. Funciones
```python
def sumar(a, b):
    return a + b
```

### 2. Clases y Objetos
```python
class Calculadora:
    def __init__(self):
        self.historial = []
```

### 3. Manejo de Errores
```python
try:
    resultado = a / b
except ZeroDivisionError:
    print("Error: División por cero")
```

### 4. Módulos
```python
import math
resultado = math.sqrt(numero)
```

### 5. Bucles y Condicionales
```python
while True:
    opcion = input("Selecciona una opción: ")
    if opcion == "1":
        # Sumar
    elif opcion == "2":
        # Restar
```

## Operaciones Disponibles

### Básicas
- ➕ Suma
- ➖ Resta
- ✖️ Multiplicación
- ➗ División
- 🔢 Potencia

### Avanzadas
- √ Raíz cuadrada
- sin Seno
- cos Coseno
- tan Tangente

## Cómo Ejecutar

```bash
# Versión simple
python3 calculadora_simple.py

# Versión avanzada
python3 calculadora_avanzada.py
```

## Características

- ✅ Operaciones básicas y avanzadas
- ✅ Historial de operaciones
- ✅ Manejo de errores
- ✅ Interfaz amigable
- ✅ Validación de entrada
- ✅ Funciones trigonométricas
