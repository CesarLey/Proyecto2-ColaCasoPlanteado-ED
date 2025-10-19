# 🛒 Sistema de Cola - Supermercado

Sistema web de gestión de colas para supermercado desarrollado con Flask y Python. Permite administrar clientes en espera con un sistema de tickets, atención prioritaria y CRUD completo.

## 🚀 Características

- ✅ **Sistema de Tickets**: Generación automática de tickets para clientes
- ✅ **CRUD Completo**: Crear, Leer, Actualizar y Eliminar clientes
- ✅ **Atención Prioritaria**: Permite atender a cualquier cliente sin importar su posición
- ✅ **Atención Normal**: Sistema FIFO (First In, First Out)
- ✅ **Estadísticas en Tiempo Real**: Visualización de clientes atendidos y en espera
- ✅ **Historial**: Registro de todos los clientes atendidos
- ✅ **Auto-actualización**: La interfaz se actualiza automáticamente cada 5 segundos
- ✅ **Diseño Responsive**: Adaptable a diferentes tamaños de pantalla

## 📋 Tipos de Compra Disponibles

- 🏃 Compra Express
- 🛒 Compra Regular
- 🛍️ Compra Grande
- 🍎 Solo Frutas
- 🥩 Solo Carnes
- 🥤 Solo Bebidas

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Estructura de Datos**: Deque (collections)
- **Fecha/Hora**: datetime

## 📦 Instalación y ejecución (rápida)

1. Clona el repositorio y entra en la carpeta del proyecto:
```powershell
git clone https://github.com/Dark14411/Supermercado-python.git
cd Supermercado-python
```

2. Crea y activa un entorno virtual (recomendado) e instala dependencias:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Iniciar la aplicación (modo estable - recomendado para presentaciones):
```powershell
.\run.ps1
# Esto usa el python dentro de .venv y arranca el servidor en segundo plano
```

4. Detener la aplicación:
```powershell
.\stop.ps1
```

5. (Opcional) Ejecutar en primer plano para ver logs:
```powershell
& .\.venv\Scripts\python.exe app.py
```

6. Abrir en el navegador:
```
http://127.0.0.1:5000
```

## 📁 Estructura del Proyecto

```
Supermercado-python/
├── app.py              # Aplicación Flask (Backend)
├── requirements.txt    # Dependencias
├── templates/
│   └── index.html      # Interfaz web (Frontend)
├── .gitignore         # Archivos ignorados por Git
└── README.md          # Este archivo
```

## 🎯 Uso

### Agregar Cliente
1. Ingresa el nombre del cliente
2. Selecciona el tipo de compra
3. Haz clic en "Agregar a la Cola"

### Modificar Cliente
1. Ingresa el número de ticket
2. Opcionalmente, usa "Buscar Cliente" para cargar los datos
3. Modifica el nombre y/o tipo de compra
4. Haz clic en "Modificar Cliente"

### Atender Clientes
- **Atención Normal**: Atiende al siguiente cliente en la cola (FIFO)
- **Atención Prioritaria**: Haz clic en el botón "⚡ Prioritario" del cliente específico

### Eliminar Cliente
- Haz clic en el botón "🗑️ Eliminar" del cliente que deseas remover de la cola

## 📊 API Endpoints

- `GET /` - Página principal
- `POST /api/agregar` - Agregar cliente
- `POST /api/atender` - Atender siguiente cliente
- `POST /api/atender-prioritario/<ticket>` - Atender cliente específico
- `PUT /api/modificar/<ticket>` - Modificar cliente
- `DELETE /api/eliminar/<ticket>` - Eliminar cliente
- `GET /api/buscar/<ticket>` - Buscar cliente
- `GET /api/cola` - Obtener cola actual
- `GET /api/historial` - Obtener historial
- `GET /api/estadisticas` - Obtener estadísticas
- `POST /api/limpiar` - Limpiar cola
- `POST /api/limpiar-historial` - Limpiar historial de atendidos (reinicia contador de tickets)

## 🎨 Capturas de Pantalla

La interfaz presenta:
- Panel de agregar clientes
- Panel de modificar clientes
- Lista de clientes en espera con botones de acción
- Estadísticas en tiempo real
- Historial de clientes atendidos

## 👨‍💻 Autor

- GitHub: [@Dark14411](https://github.com/Dark14411)

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Si tienes alguna pregunta o problema, por favor abre un issue en el repositorio.

---

⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!
