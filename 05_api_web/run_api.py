#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para ejecutar la API
Autor: Aprendiz de Python
Descripción: Script para iniciar la API REST con FastAPI
"""

import uvicorn
import os
import sys

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🚀 Iniciando Python Learning API...")
    print("📖 Documentación disponible en: http://localhost:8000/docs")
    print("🌐 Frontend disponible en: http://localhost:8000")
    print("🔗 API disponible en: http://localhost:8000/api")
    print("\nPresiona Ctrl+C para detener el servidor")
    
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Recarga automática cuando cambies el código
        log_level="info"
    )
