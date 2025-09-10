#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API REST con FastAPI
Autor: Aprendiz de Python
Descripción: API que expone funcionalidades de nuestros proyectos Python
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import json
import os
import sys
import random
import string
import secrets
from datetime import datetime

# Agregar el directorio padre al path para importar nuestros módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importar nuestras clases
from lista_tareas.lista_tareas_avanzada import ListaTareasAvanzada, Tarea
from generador_password.generador_password_avanzado import GeneradorPasswordAvanzado

app = FastAPI(
    title="Python Learning API",
    description="API REST para proyectos de aprendizaje de Python",
    version="1.0.0"
)

# Configurar CORS para permitir requests desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios específicos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Inicializar nuestros servicios
lista_tareas = ListaTareasAvanzada("api_tareas.json")
generador_password = GeneradorPasswordAvanzado()

# ========================================
# MODELOS PYDANTIC
# ========================================

class TareaCreate(BaseModel):
    descripcion: str
    prioridad: str = "Normal"
    categoria: str = "General"
    fecha_limite: Optional[str] = None
    notas: str = ""
    etiquetas: List[str] = []

class TareaUpdate(BaseModel):
    descripcion: Optional[str] = None
    prioridad: Optional[str] = None
    categoria: Optional[str] = None
    fecha_limite: Optional[str] = None
    notas: Optional[str] = None
    etiquetas: Optional[List[str]] = None

class OperacionMatematica(BaseModel):
    numero1: float
    numero2: float
    operacion: str  # suma, resta, multiplicacion, division, potencia

class PasswordRequest(BaseModel):
    longitud: int = 12
    incluir_minusculas: bool = True
    incluir_mayusculas: bool = True
    incluir_numeros: bool = True
    incluir_simbolos: bool = True
    tipo: str = "segura"  # simple, segura, memorable

class JuegoAdivinarRequest(BaseModel):
    numero_usuario: int
    numero_secreto: int

# ========================================
# RUTAS DE LA API
# ========================================

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Página principal de la API"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Python Learning API</title>
        <meta charset="utf-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .section { margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
            .endpoint { background: #f8f9fa; padding: 10px; margin: 10px 0; border-radius: 3px; font-family: monospace; }
            .method { color: #28a745; font-weight: bold; }
            .url { color: #007bff; }
            a { color: #007bff; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐍 Python Learning API</h1>
            <p>API REST que expone funcionalidades de nuestros proyectos de aprendizaje de Python.</p>
            
            <div class="section">
                <h2>📝 Lista de Tareas</h2>
                <div class="endpoint"><span class="method">GET</span> <span class="url">/api/tareas</span> - Obtener todas las tareas</div>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/tareas</span> - Crear nueva tarea</div>
                <div class="endpoint"><span class="method">PUT</span> <span class="url">/api/tareas/{id}</span> - Actualizar tarea</div>
                <div class="endpoint"><span class="method">DELETE</span> <span class="url">/api/tareas/{id}</span> - Eliminar tarea</div>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/tareas/{id}/completar</span> - Marcar como completada</div>
            </div>
            
            <div class="section">
                <h2>🧮 Calculadora</h2>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/calculadora</span> - Realizar operación matemática</div>
            </div>
            
            <div class="section">
                <h2>🔐 Generador de Contraseñas</h2>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/passwords</span> - Generar contraseña</div>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/passwords/verificar</span> - Verificar fortaleza</div>
            </div>
            
            <div class="section">
                <h2>🎲 Juego de Adivinar</h2>
                <div class="endpoint"><span class="method">GET</span> <span class="url">/api/juego/nuevo</span> - Iniciar nuevo juego</div>
                <div class="endpoint"><span class="method">POST</span> <span class="url">/api/juego/adivinar</span> - Intentar adivinar</div>
            </div>
            
            <div class="section">
                <h2>📚 Documentación</h2>
                <p><a href="/docs">📖 Documentación interactiva (Swagger)</a></p>
                <p><a href="/redoc">📋 Documentación alternativa (ReDoc)</a></p>
            </div>
        </div>
    </body>
    </html>
    """

# ========================================
# RUTAS DE TAREAS
# ========================================

@app.get("/api/tareas")
async def obtener_tareas():
    """Obtener todas las tareas"""
    try:
        tareas = []
        for tarea in lista_tareas.tareas:
            tarea_dict = tarea.to_dict()
            tareas.append(tarea_dict)
        return {"tareas": tareas, "total": len(tareas)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/tareas")
async def crear_tarea(tarea_data: TareaCreate):
    """Crear una nueva tarea"""
    try:
        nueva_tarea = Tarea(
            descripcion=tarea_data.descripcion,
            prioridad=tarea_data.prioridad,
            categoria=tarea_data.categoria,
            fecha_limite=tarea_data.fecha_limite
        )
        nueva_tarea.id = len(lista_tareas.tareas) + 1
        nueva_tarea.notas = tarea_data.notas
        nueva_tarea.etiquetas = tarea_data.etiquetas
        
        lista_tareas.tareas.append(nueva_tarea)
        lista_tareas.guardar_tareas()
        
        return {"mensaje": "Tarea creada exitosamente", "tarea": nueva_tarea.to_dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/api/tareas/{tarea_id}")
async def actualizar_tarea(tarea_id: int, tarea_data: TareaUpdate):
    """Actualizar una tarea existente"""
    try:
        tarea = next((t for t in lista_tareas.tareas if t.id == tarea_id), None)
        if not tarea:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        
        if tarea_data.descripcion is not None:
            tarea.descripcion = tarea_data.descripcion
        if tarea_data.prioridad is not None:
            tarea.prioridad = tarea_data.prioridad
        if tarea_data.categoria is not None:
            tarea.categoria = tarea_data.categoria
        if tarea_data.fecha_limite is not None:
            tarea.fecha_limite = tarea_data.fecha_limite
        if tarea_data.notas is not None:
            tarea.notas = tarea_data.notas
        if tarea_data.etiquetas is not None:
            tarea.etiquetas = tarea_data.etiquetas
        
        lista_tareas.guardar_tareas()
        return {"mensaje": "Tarea actualizada exitosamente", "tarea": tarea.to_dict()}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/tareas/{tarea_id}")
async def eliminar_tarea(tarea_id: int):
    """Eliminar una tarea"""
    try:
        tarea = next((t for t in lista_tareas.tareas if t.id == tarea_id), None)
        if not tarea:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        
        lista_tareas.tareas.remove(tarea)
        lista_tareas.guardar_tareas()
        
        return {"mensaje": "Tarea eliminada exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/tareas/{tarea_id}/completar")
async def completar_tarea(tarea_id: int):
    """Marcar una tarea como completada"""
    try:
        tarea = next((t for t in lista_tareas.tareas if t.id == tarea_id), None)
        if not tarea:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        
        tarea.marcar_completada()
        lista_tareas.guardar_tareas()
        
        return {"mensaje": "Tarea marcada como completada", "tarea": tarea.to_dict()}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tareas/estadisticas")
async def obtener_estadisticas_tareas():
    """Obtener estadísticas de las tareas"""
    try:
        total = len(lista_tareas.tareas)
        completadas = len([t for t in lista_tareas.tareas if t.completada])
        pendientes = total - completadas
        
        # Estadísticas por prioridad
        prioridades = {}
        for tarea in lista_tareas.tareas:
            prioridad = tarea.prioridad
            prioridades[prioridad] = prioridades.get(prioridad, 0) + 1
        
        return {
            "total": total,
            "completadas": completadas,
            "pendientes": pendientes,
            "porcentaje_completadas": (completadas / total * 100) if total > 0 else 0,
            "por_prioridad": prioridades
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# RUTAS DE CALCULADORA
# ========================================

@app.post("/api/calculadora")
async def calcular(operacion: OperacionMatematica):
    """Realizar una operación matemática"""
    try:
        num1 = operacion.numero1
        num2 = operacion.numero2
        op = operacion.operacion.lower()
        
        if op == "suma":
            resultado = num1 + num2
        elif op == "resta":
            resultado = num1 - num2
        elif op == "multiplicacion":
            resultado = num1 * num2
        elif op == "division":
            if num2 == 0:
                raise HTTPException(status_code=400, detail="No se puede dividir por cero")
            resultado = num1 / num2
        elif op == "potencia":
            resultado = num1 ** num2
        else:
            raise HTTPException(status_code=400, detail="Operación no válida")
        
        return {
            "numero1": num1,
            "numero2": num2,
            "operacion": op,
            "resultado": resultado
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# RUTAS DE GENERADOR DE CONTRASEÑAS
# ========================================

@app.post("/api/passwords")
async def generar_password(request: PasswordRequest):
    """Generar una contraseña"""
    try:
        if request.tipo == "simple":
            password = generador_password.generar_password_simple(request.longitud)
        elif request.tipo == "segura":
            password = generador_password.generar_password_segura(request.longitud)
        elif request.tipo == "memorable":
            password = generador_password.generar_password_memorable()
        else:
            # Generar contraseña personalizada
            caracteres = ""
            if request.incluir_minusculas:
                caracteres += string.ascii_lowercase
            if request.incluir_mayusculas:
                caracteres += string.ascii_uppercase
            if request.incluir_numeros:
                caracteres += string.digits
            if request.incluir_simbolos:
                caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
            if not caracteres:
                raise HTTPException(status_code=400, detail="Debe seleccionar al menos un tipo de carácter")
            
            password = ''.join(secrets.choice(caracteres) for _ in range(request.longitud))
        
        # Analizar fortaleza
        analisis = generador_password.verificar_fortaleza_avanzada(password)
        
        return {
            "password": password,
            "longitud": len(password),
            "analisis": analisis
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/passwords/verificar")
async def verificar_password(password: str):
    """Verificar la fortaleza de una contraseña"""
    try:
        analisis = generador_password.verificar_fortaleza_avanzada(password)
        return {
            "password": password,
            "analisis": analisis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# RUTAS DEL JUEGO DE ADIVINAR
# ========================================

# Almacenar juegos activos en memoria (en producción usar Redis o base de datos)
juegos_activos = {}

@app.get("/api/juego/nuevo")
async def nuevo_juego():
    """Iniciar un nuevo juego de adivinar números"""
    try:
        juego_id = len(juegos_activos) + 1
        numero_secreto = random.randint(1, 100)
        
        juegos_activos[juego_id] = {
            "numero_secreto": numero_secreto,
            "intentos": 0,
            "max_intentos": 7,
            "completado": False,
            "fecha_inicio": datetime.now().isoformat()
        }
        
        return {
            "juego_id": juego_id,
            "mensaje": "Nuevo juego iniciado. Adivina un número entre 1 y 100",
            "max_intentos": 7
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/juego/adivinar")
async def adivinar_numero(juego_id: int, numero: int):
    """Intentar adivinar el número"""
    try:
        if juego_id not in juegos_activos:
            raise HTTPException(status_code=404, detail="Juego no encontrado")
        
        juego = juegos_activos[juego_id]
        
        if juego["completado"]:
            raise HTTPException(status_code=400, detail="Este juego ya fue completado")
        
        if juego["intentos"] >= juego["max_intentos"]:
            raise HTTPException(status_code=400, detail="Se agotaron los intentos")
        
        juego["intentos"] += 1
        numero_secreto = juego["numero_secreto"]
        
        if numero == numero_secreto:
            juego["completado"] = True
            return {
                "mensaje": "¡Felicidades! ¡Adivinaste el número!",
                "numero_secreto": numero_secreto,
                "intentos": juego["intentos"],
                "completado": True
            }
        elif numero < numero_secreto:
            mensaje = "El número es mayor"
        else:
            mensaje = "El número es menor"
        
        intentos_restantes = juego["max_intentos"] - juego["intentos"]
        
        if intentos_restantes == 0:
            juego["completado"] = True
            return {
                "mensaje": f"Se agotaron los intentos. El número era {numero_secreto}",
                "numero_secreto": numero_secreto,
                "intentos": juego["intentos"],
                "completado": True
            }
        
        return {
            "mensaje": mensaje,
            "intentos": juego["intentos"],
            "intentos_restantes": intentos_restantes,
            "completado": False
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/juego/{juego_id}")
async def obtener_estado_juego(juego_id: int):
    """Obtener el estado de un juego"""
    try:
        if juego_id not in juegos_activos:
            raise HTTPException(status_code=404, detail="Juego no encontrado")
        
        juego = juegos_activos[juego_id]
        return {
            "juego_id": juego_id,
            "intentos": juego["intentos"],
            "max_intentos": juego["max_intentos"],
            "completado": juego["completado"],
            "fecha_inicio": juego["fecha_inicio"]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ========================================
# RUTAS DE INFORMACIÓN GENERAL
# ========================================

@app.get("/api/estadisticas")
async def obtener_estadisticas_generales():
    """Obtener estadísticas generales de la API"""
    try:
        return {
            "total_tareas": len(lista_tareas.tareas),
            "juegos_activos": len(juegos_activos),
            "categorias_disponibles": lista_tareas.categorias,
            "etiquetas_disponibles": lista_tareas.etiquetas,
            "version": "1.0.0",
            "fecha": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
