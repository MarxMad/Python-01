# 🌐 API Web con FastAPI

## Descripción
Proyecto que combina Python con frontend web, creando una API REST con FastAPI que expone las funcionalidades de nuestros proyectos de aprendizaje de Python.

## 🏗️ Arquitectura

```
Frontend (HTML/CSS/JavaScript) ←→ API REST (FastAPI) ←→ Proyectos Python
```

### Componentes:
- **Backend**: API REST con FastAPI
- **Frontend**: Interfaz web con HTML, CSS y JavaScript
- **Integración**: Conecta con nuestros proyectos existentes

## 📁 Estructura del Proyecto

```
05_api_web/
├── api/
│   └── main.py              # API principal con FastAPI
├── frontend/
│   └── index.html           # Interfaz web
├── requirements.txt         # Dependencias de Python
├── run_api.py              # Script para ejecutar la API
└── README.md               # Documentación
```

## 🚀 Cómo Ejecutar

### 1. Instalar Dependencias
```bash
cd 05_api_web
pip install -r requirements.txt
```

### 2. Ejecutar la API
```bash
python run_api.py
```

### 3. Acceder a la Aplicación
- **Frontend**: http://localhost:8000
- **API**: http://localhost:8000/api
- **Documentación**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 Endpoints de la API

### 📝 Tareas
- `GET /api/tareas` - Obtener todas las tareas
- `POST /api/tareas` - Crear nueva tarea
- `PUT /api/tareas/{id}` - Actualizar tarea
- `DELETE /api/tareas/{id}` - Eliminar tarea
- `POST /api/tareas/{id}/completar` - Marcar como completada
- `GET /api/tareas/estadisticas` - Obtener estadísticas

### 🧮 Calculadora
- `POST /api/calculadora` - Realizar operación matemática

### 🔐 Contraseñas
- `POST /api/passwords` - Generar contraseña
- `POST /api/passwords/verificar` - Verificar fortaleza

### 🎲 Juego de Adivinar
- `GET /api/juego/nuevo` - Iniciar nuevo juego
- `POST /api/juego/adivinar` - Intentar adivinar
- `GET /api/juego/{id}` - Obtener estado del juego

## 💡 Características del Frontend

### 🎨 Interfaz Moderna
- Diseño responsivo
- Navegación por pestañas
- Animaciones suaves
- Colores atractivos

### 📱 Funcionalidades
- **Tareas**: Crear, editar, completar y eliminar tareas
- **Calculadora**: Operaciones matemáticas básicas
- **Contraseñas**: Generar y verificar contraseñas
- **Juego**: Juego de adivinar números interactivo

### 🔄 Tiempo Real
- Actualización automática de datos
- Mensajes de confirmación
- Manejo de errores
- Estados de carga

## 🛠️ Tecnologías Utilizadas

### Backend
- **FastAPI**: Framework web moderno y rápido
- **Pydantic**: Validación de datos
- **Uvicorn**: Servidor ASGI
- **CORS**: Soporte para requests cross-origin

### Frontend
- **HTML5**: Estructura semántica
- **CSS3**: Estilos modernos con Grid y Flexbox
- **JavaScript**: Lógica del cliente
- **Fetch API**: Comunicación con la API

## 📊 Ejemplos de Uso

### Crear una Tarea
```javascript
const tareaData = {
    descripcion: "Aprender FastAPI",
    prioridad: "Alta",
    categoria: "Estudio",
    fecha_limite: "2024-12-31",
    notas: "Documentación oficial de FastAPI"
};

fetch('/api/tareas', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(tareaData)
});
```

### Generar Contraseña
```javascript
const passwordData = {
    longitud: 16,
    incluir_minusculas: true,
    incluir_mayusculas: true,
    incluir_numeros: true,
    incluir_simbolos: true,
    tipo: "segura"
};

fetch('/api/passwords', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(passwordData)
});
```

### Operación Matemática
```javascript
const operacionData = {
    numero1: 10,
    numero2: 5,
    operacion: "multiplicacion"
};

fetch('/api/calculadora', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(operacionData)
});
```

## 🔧 Configuración Avanzada

### Variables de Entorno
```bash
export API_HOST=0.0.0.0
export API_PORT=8000
export DEBUG=True
```

### Desarrollo
```bash
# Modo desarrollo con recarga automática
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Producción
```bash
# Modo producción
uvicorn api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 🚀 Próximas Mejoras

- [ ] Autenticación de usuarios
- [ ] Base de datos persistente
- [ ] WebSockets para tiempo real
- [ ] Tests automatizados
- [ ] Docker containerization
- [ ] Deploy en la nube
- [ ] PWA (Progressive Web App)
- [ ] Notificaciones push

## 📚 Conceptos Aprendidos

### Backend
- **APIs REST**: Diseño de endpoints
- **FastAPI**: Framework web moderno
- **Pydantic**: Validación y serialización
- **CORS**: Cross-Origin Resource Sharing
- **ASGI**: Asynchronous Server Gateway Interface

### Frontend
- **Fetch API**: Comunicación HTTP
- **DOM Manipulation**: Interactividad
- **CSS Grid/Flexbox**: Layout moderno
- **Responsive Design**: Diseño adaptativo
- **Event Handling**: Manejo de eventos

### Integración
- **API-First Design**: Diseño centrado en API
- **Separation of Concerns**: Separación de responsabilidades
- **Error Handling**: Manejo de errores
- **Data Validation**: Validación de datos
- **User Experience**: Experiencia de usuario

## 🎯 Beneficios de esta Arquitectura

1. **Escalabilidad**: Backend y frontend independientes
2. **Mantenibilidad**: Código organizado y modular
3. **Reutilización**: API puede ser consumida por múltiples clientes
4. **Flexibilidad**: Fácil agregar nuevas funcionalidades
5. **Modernidad**: Tecnologías actuales y mejores prácticas
