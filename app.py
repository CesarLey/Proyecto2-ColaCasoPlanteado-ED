from flask import Flask, render_template, request, jsonify, redirect, url_for
from collections import deque
from datetime import datetime

app = Flask(__name__)

class Cliente:
    def __init__(self, ticket, nombre, tipo_compra, hora):
        self.ticket = ticket
        self.nombre = nombre
        self.tipo_compra = tipo_compra
        self.hora = hora

    def to_dict(self):
        return {
            'ticket': self.ticket,
            'nombre': self.nombre,
            'tipo_compra': self.tipo_compra,
            'hora': self.hora
        }

class SistemaSupermercado:
    def __init__(self):
        self.cola = deque()
        self.ticket_contador = 1
        self.clientes_atendidos = 0
        self.historial_atendidos = []

    def generar_ticket(self, nombre, tipo_compra):
        hora_actual = datetime.now().strftime("%H:%M:%S")
        cliente = Cliente(self.ticket_contador, nombre, tipo_compra, hora_actual)
        self.cola.append(cliente)
        self.ticket_contador += 1
        return cliente

    def atender_cliente(self):
        if self.cola:
            cliente = self.cola.popleft()
            self.clientes_atendidos += 1
            self.historial_atendidos.append(cliente)
            return cliente
        return None

    def atender_prioritario(self, ticket):
        """Atiende a un cliente específico sin importar su posición en la cola"""
        for i, cliente in enumerate(self.cola):
            if cliente.ticket == ticket:
                cliente_atendido = self.cola[i]
                del self.cola[i]
                self.clientes_atendidos += 1
                self.historial_atendidos.append(cliente_atendido)
                return cliente_atendido
        return None

    def eliminar_cliente(self, ticket):
        for i, cliente in enumerate(self.cola):
            if cliente.ticket == ticket:
                cliente_eliminado = self.cola[i]
                del self.cola[i]
                return cliente_eliminado
        return None

    def buscar_cliente(self, ticket):
        for cliente in self.cola:
            if cliente.ticket == ticket:
                return cliente
        return None

    def modificar_cliente(self, ticket, nuevo_nombre=None, nuevo_tipo=None):
        cliente = self.buscar_cliente(ticket)
        if cliente:
            if nuevo_nombre is not None and nuevo_nombre.strip():
                cliente.nombre = nuevo_nombre
            if nuevo_tipo is not None and nuevo_tipo.strip():
                cliente.tipo_compra = nuevo_tipo
            return cliente
        return None

    def ver_proximo(self):
        if self.cola:
            return self.cola[0]
        return None

    def obtener_cola(self):
        return [cliente.to_dict() for cliente in self.cola]

    def obtener_historial(self):
        return [cliente.to_dict() for cliente in self.historial_atendidos]

    def estadisticas(self):
        return {
            'clientes_atendidos': self.clientes_atendidos,
            'clientes_en_espera': len(self.cola),
            'total_tickets': self.ticket_contador - 1
        }

    def limpiar_cola(self):
        self.cola.clear()
    
    def limpiar_historial(self):
        # Limpiar el historial de atendidos y resetear contadores relevantes.
        self.historial_atendidos.clear()
        # Reiniciar contador de clientes atendidos
        self.clientes_atendidos = 0
        # Reiniciar el contador de tickets al limpiar el historial (se desea reinicio programado)
        self.ticket_contador = 1

# Instancia global del sistema
supermercado = SistemaSupermercado()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/agregar', methods=['POST'])
def agregar_cliente():
    data = request.json
    nombre = data.get('nombre')
    tipo_compra = data.get('tipo_compra')
    
    if not nombre or not tipo_compra:
        return jsonify({'error': 'Nombre y tipo de compra son requeridos'}), 400
    
    cliente = supermercado.generar_ticket(nombre, tipo_compra)
    return jsonify({
        'success': True,
        'mensaje': f'Cliente agregado con Ticket #{cliente.ticket}',
        'cliente': cliente.to_dict()
    })

@app.route('/api/atender', methods=['POST'])
def atender_cliente():
    cliente = supermercado.atender_cliente()
    if cliente:
        return jsonify({
            'success': True,
            'mensaje': f'Cliente {cliente.nombre} atendido',
            'cliente': cliente.to_dict()
        })
    return jsonify({'error': 'No hay clientes en la cola'}), 404

@app.route('/api/atender-prioritario/<int:ticket>', methods=['POST'])
def atender_prioritario(ticket):
    cliente = supermercado.atender_prioritario(ticket)
    if cliente:
        return jsonify({
            'success': True,
            'mensaje': f'Cliente {cliente.nombre} atendido prioritariamente',
            'cliente': cliente.to_dict()
        })
    return jsonify({'error': 'Cliente no encontrado'}), 404

@app.route('/api/eliminar/<int:ticket>', methods=['DELETE'])
def eliminar_cliente(ticket):
    cliente = supermercado.eliminar_cliente(ticket)
    if cliente:
        return jsonify({
            'success': True,
            'mensaje': f'Cliente {cliente.nombre} eliminado de la cola',
            'cliente': cliente.to_dict()
        })
    return jsonify({'error': 'Cliente no encontrado'}), 404

@app.route('/api/modificar/<int:ticket>', methods=['PUT'])
def modificar_cliente(ticket):
    data = request.json
    nuevo_nombre = data.get('nombre')
    nuevo_tipo = data.get('tipo_compra')
    
    cliente = supermercado.modificar_cliente(ticket, nuevo_nombre, nuevo_tipo)
    if cliente:
        return jsonify({
            'success': True,
            'mensaje': f'Cliente actualizado',
            'cliente': cliente.to_dict()
        })
    return jsonify({'error': 'Cliente no encontrado'}), 404

@app.route('/api/buscar/<int:ticket>', methods=['GET'])
def buscar_cliente(ticket):
    cliente = supermercado.buscar_cliente(ticket)
    if cliente:
        return jsonify({
            'success': True,
            'cliente': cliente.to_dict()
        })
    return jsonify({'error': 'Cliente no encontrado'}), 404

@app.route('/api/cola', methods=['GET'])
def obtener_cola():
    return jsonify({
        'cola': supermercado.obtener_cola(),
        'proximo': supermercado.ver_proximo().to_dict() if supermercado.ver_proximo() else None
    })

@app.route('/api/historial', methods=['GET'])
def obtener_historial():
    return jsonify({
        'historial': supermercado.obtener_historial()
    })


@app.route('/api/limpiar-historial', methods=['POST'])
def limpiar_historial_api():
    supermercado.limpiar_historial()
    return jsonify({
        'success': True,
        'mensaje': 'Historial limpiado correctamente'
    })

@app.route('/api/estadisticas', methods=['GET'])
def obtener_estadisticas():
    return jsonify(supermercado.estadisticas())

@app.route('/api/limpiar', methods=['POST'])
def limpiar_cola():
    supermercado.limpiar_cola()
    return jsonify({
        'success': True,
        'mensaje': 'Cola limpiada correctamente'
    })

if __name__ == '__main__':
    # Por defecto ejecutar en modo estable (debug=False) para evitar reinicios automáticos
    # durante presentaciones. Se puede habilitar el modo debug estableciendo la
    # variable de entorno FLASK_DEBUG a '1' o 'true'. También se pueden modificar
    # HOST y PORT mediante variables de entorno.
    import os
    debug = os.getenv('FLASK_DEBUG', 'false').lower() in ('1', 'true', 'yes')
    port = int(os.getenv('PORT', '5000'))
    host = os.getenv('HOST', '127.0.0.1')
    app.run(debug=debug, host=host, port=port)
