from datetime import datetime

class Movimiento():
    def __init__(self, titulo, monto, categoria, tipo, fecha):

        if titulo.strip() == "":
            raise ValueError('El titulo no puede estar vacio')
        if not isinstance(monto, (int, float)):
            raise ValueError('El monto debe ser un numero')
        if monto <= 0:
            raise ValueError('El monto debe ser mayor a cero')

        tipos_soportados = ['ingreso', 'gasto']
        if tipo not in tipos_soportados:
            raise ValueError('Tipo no soportado, solo ingreso o gasto.')


        self.titulo = titulo.strip()
        self.monto = monto
        self.categoria = categoria
        self.tipo = tipo
        self.fecha = fecha


class GestorFinanzas():
    def __init__(self):
        self.movimientos = []

        self.categorias = []

    def agregar_movimiento(self, movimiento):
        if not self.existe_categoria(movimiento.categoria):
            raise ValueError('La categoria no existe')
        self.movimientos.append(movimiento)

    def calcular_ingresos(self):
        total = 0
        for mov in self.movimientos:
            if mov.tipo == 'ingreso':
                total += mov.monto
        return total
    def calcular_gastos(self):
        total = 0
        for mov in self.movimientos:
            if mov.tipo == 'gasto':
                total += mov.monto
        return total
    def calcular_saldo(self):
        saldo = self.calcular_ingresos() - self.calcular_gastos()
        return saldo

    def existe_categoria(self, nombre):
        for cat in self.categorias:
            if cat.nombre.lower() == nombre.lower():
                return True
        return False

    def agregar_categoria(self, categoria):
        if self.existe_categoria(categoria.nombre):
            raise ValueError('La categoria ya existe')
        self.categorias.append(categoria)


class Categoria():
    def __init__(self, nombre):
        if nombre.strip() == "":
            raise ValueError('El nombre no puede estar vacio')
        self.nombre = nombre.strip()


def convertir_monto(texto):
    try:
        monto = float(texto)
    except ValueError:
        raise ValueError('El monto debe ser un numero')
    return monto


def validar_fecha(texto):
    texto_limpio = texto.strip()
    
    try:
        fecha = datetime.strptime(texto_limpio, "%d/%m/%Y")
    except ValueError:
        raise ValueError('Formato de fecha inválido (use dd/mm/yyyy)')
    
    if datetime.now() < fecha:
        raise ValueError('La fecha no puede ser en el futuro')

    return texto_limpio


def filtrar_por_fechas(movimientos, fecha_inicio, fecha_fin):
    try:
        inicio = datetime.strptime(fecha_inicio.strip(), "%d/%m/%Y")
        fin = datetime.strptime(fecha_fin.strip(), "%d/%m/%Y")
    except ValueError:
        raise ValueError('Formato de fecha inválido (use dd/mm/yyyy)')
    if inicio > fin:
        raise ValueError('La fecha de inicio no puede ser mayor que la fecha fin')

    filtrados = []
    for movimiento in movimientos:
        fecha = datetime.strptime(movimiento.fecha, "%d/%m/%Y")
        if inicio <= fecha <= fin:
            filtrados.append(movimiento)
    return filtrados