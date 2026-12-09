import json
#busqueda para guardar archivos en un espacio de trabajo ya que me gaurdaba las preubas en otro espacio de trabajo
from pathlib import Path
from logica import Movimiento, Categoria, GestorFinanzas
import csv

CARPETA_PROYECTO = Path(__file__).resolve().parent
RUTA_ARCHIVO = CARPETA_PROYECTO / "finanzas.json"
RUTA_CSV = CARPETA_PROYECTO / "movimientos.csv"

def guardar_datos(gestor):
    datos = {
        "categorias": [],
        "movimientos": []
    }
    for categoria in gestor.categorias:
        datos["categorias"].append(
        {
            "nombre": categoria.nombre
        }
    )
    for movimiento in gestor.movimientos:
        datos['movimientos'].append(
        {
            'titulo': movimiento.titulo,
            'monto': movimiento.monto,
            'categoria': movimiento.categoria,
            'tipo': movimiento.tipo,
            'fecha': movimiento.fecha
        })
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def cargar_datos():
    gestor = GestorFinanzas()

    if not RUTA_ARCHIVO.exists():
        return gestor

    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    for cat in datos["categorias"]:
        categoria = Categoria(cat["nombre"])
        gestor.agregar_categoria(categoria)

    for mov in datos['movimientos']:
        movimiento = Movimiento(mov['titulo'], mov['monto'], mov['categoria'], mov['tipo'], mov['fecha'])
        gestor.agregar_movimiento(movimiento)
    return gestor


def exportar_movimientos_csv(gestor):
    with open(RUTA_CSV, "w", newline= '', encoding="utf-8-sig") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(['Fecha', 'Título', 'Monto', 'Categoría', 'Tipo'])

        for movimiento in gestor.movimientos:
            if movimiento.tipo == 'gasto':
                monto = -movimiento.monto
            else:
                monto = movimiento.monto
            escritor.writerow([
                movimiento.fecha,
                movimiento.titulo,
                monto,
                movimiento.categoria,
                movimiento.tipo
            ])
        escritor.writerow([])
        escritor.writerow(['Totales:'])
        escritor.writerow([f'Ingresos: ₡{gestor.calcular_ingresos()}'])
        escritor.writerow([f'Gastos: ₡{gestor.calcular_gastos()}'])
        escritor.writerow([f'Balance neto: ₡{gestor.calcular_saldo()}'])

            

        

        