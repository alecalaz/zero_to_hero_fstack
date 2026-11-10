class Movimiento():
    def __init__(self, titulo, monto, categoria, tipo):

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


class GestorFinanzas():
    def __init__(self):
        self.movimientos = []

    def agregar_movimiento(self, movimiento):
        self.movimientos.append(movimiento)

gestor = GestorFinanzas()
movimiento3 = Movimiento('Almuerzo', 4500, 'comida', 'gasto')
movimiento4 = Movimiento('salario', 850000, 'trabajo', 'ingreso')
gestor.agregar_movimiento(movimiento3)
gestor.agregar_movimiento(movimiento4)
print(len(gestor.movimientos))

print(gestor.movimientos[1].titulo)