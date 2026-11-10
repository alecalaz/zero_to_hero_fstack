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


movimiento1 = Movimiento('Almuerzo', 4500, 'comida', 'gasto')
movimiento2 = Movimiento("  taxi  ", 4500, "Comida", "gasto")
print(movimiento1.tipo)
print(movimiento1.monto)
print(movimiento1.categoria)
print(movimiento2.titulo)

class GestorFinanzas():
    def __init__(self):
        self.movimientos = []
