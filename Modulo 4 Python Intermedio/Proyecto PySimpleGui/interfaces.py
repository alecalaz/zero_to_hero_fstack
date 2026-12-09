import FreeSimpleGUI as sg
import logica
import persistencia
from datetime import datetime
ENCABEZADOS = ['Fecha', 'Titulo', 'Monto', 'Categoria', 'Tipo'] 

def mostrar_ventana_principal(gestor):
    layout = [
        [sg.Text("Gestor de Finanzas Personales")],
        [sg.Text("Desde:"), sg.Input(key="-INICIO-", size=(12, 1)),
        sg.Text("Hasta:"), sg.Input(key="-FIN-", size=(12, 1)),
        sg.Button("Filtrar"), sg.Button("Mostrar todos")],
        [sg.Table(
            values=construir_filas_movimientos(gestor.movimientos),
            headings=ENCABEZADOS,
            key="-TABLA-"
        )],
        [
            sg.Button("Agregar categoría"),
            sg.Button("Agregar ingreso"),
            sg.Button("Agregar gasto"),
            sg.Button("Exportar a CSV")
        ],
        
    ]

    window = sg.Window("Mis Finanzas", layout)

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED:
            break
        if event == 'Agregar categoría':
            nombre = ventana_agregar_categoria()
            if nombre is not None:
                try:
                    gestor.agregar_categoria(logica.Categoria(nombre))
                    persistencia.guardar_datos(gestor)
                except ValueError as error:
                    sg.popup_error(str(error))
        if event in ("Agregar ingreso", "Agregar gasto"):
            if not gestor.categorias:
                sg.popup_error("Primero debe crear una categoría")
                continue
            if event == "Agregar ingreso":
                tipo = "ingreso"
            else:
                tipo = "gasto"
            nombres_cateogorias = [cat.nombre for cat in gestor.categorias]

            datos = ventana_agregar_movimiento(tipo, nombres_cateogorias)
            if datos is not None:
                try:
                    # Pasos 6 a 8: convertir, validar, construir
                    monto = logica.convertir_monto(datos["monto"])
                    fecha = logica.validar_fecha(datos["fecha"])
                    movimiento = logica.Movimiento(datos["titulo"], monto, datos["categoria"], tipo, fecha)

                    # Paso 9: agregar, guardar, refrescar
                    gestor.agregar_movimiento(movimiento)
                    persistencia.guardar_datos(gestor)
                    window["-TABLA-"].update(values=construir_filas_movimientos(gestor.movimientos))
                except ValueError as error:
                    sg.popup_error(str(error))
        if event == 'Exportar a CSV':
            persistencia.exportar_movimientos_csv(gestor)
            sg.popup(f'CSV exportado en {persistencia.RUTA_CSV}')

        if event == "Filtrar":
            try:
                resultado = logica.filtrar_por_fechas(
                    gestor.movimientos,
                    values["-INICIO-"],
                    values["-FIN-"]
                )
                window["-TABLA-"].update(values=construir_filas_movimientos(resultado))
            except ValueError as error:
                sg.popup_error(str(error))

        if event == "Mostrar todos":
            window["-TABLA-"].update(values=construir_filas_movimientos(gestor.movimientos))
    window.close()


def construir_filas_movimientos(movimientos):
    filas = []
    for movimiento in movimientos:
        filas.append([movimiento.fecha, movimiento.titulo,movimiento.monto,movimiento.categoria, movimiento.tipo])
    return filas


def ventana_agregar_categoria():
    layout = [
        [sg.Text('Nombre de la categoria'), sg.Input(key="-NOMBRE-")],
        [sg.Button('Guardar'),sg.Button('Cancelar')]
    ]
    window = sg.Window('Nueva categoria',layout, modal=True)
    nombre = None
    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            nombre = values["-NOMBRE-"]
            break

    window.close()
    return nombre


def ventana_agregar_movimiento(tipo, categorias):
    hoy = datetime.now().strftime("%d/%m/%Y")
    layout = [
            [sg.Text('Categoria'), sg.Combo(categorias,key="-CATEGORIA-", readonly=True)],
            [sg.Text('Titulo'), sg.Input(key="-TITULO-")],
            [sg.Text('Monto'), sg.Input(key="-MONTO-")],
            [sg.Text("Fecha:"), sg.Input(default_text=hoy, key="-FECHA-")],
            [sg.Button('Guardar'),sg.Button('Cancelar')]
        ]
    window = sg.Window(f"Agregar {tipo}",layout, modal=True)
    datos = None
    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            datos = {
                'categoria': values['-CATEGORIA-'],
                'titulo': values['-TITULO-'],
                'monto': values['-MONTO-'],
                'fecha': values['-FECHA-']
            }
            break
    
    window.close()
    return datos
    


