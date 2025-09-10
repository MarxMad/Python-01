#!/bin/bash

echo "🚀 Iniciando Python Learning API..."
echo "📖 Documentación disponible en: http://localhost:8000/docs"
echo "🌐 Frontend disponible en: http://localhost:8000"
echo "🔗 API disponible en: http://localhost:8000/api"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""

# Activar entorno virtual y ejecutar la API
source venv/bin/activate
python run_api.py
