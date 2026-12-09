from persistencia import cargar_datos
from interfaces import mostrar_ventana_principal


def main():
    gestor = cargar_datos()
    mostrar_ventana_principal(gestor)


if __name__ == "__main__":
    main()