# run_console.py

from todo.modelo import GestorTareas
from todo.consola import menu_principal
from todo.storage import cargar_tareas, guardar_tareas


RUTA_JSON = "data/tareas.json"


def main():
    gestor = GestorTareas()

    tareas = cargar_tareas(RUTA_JSON)
    gestor.reemplazar_todas(tareas)

    quiere_guardar = menu_principal(gestor)

    if quiere_guardar:
        ok = guardar_tareas(RUTA_JSON, gestor.listar())
        if ok:
            print("\n Tareas guardadas en JSON. ¡Hasta luego!")
        else:
            print("\n No se pudieron guardar las tareas.")


if __name__ == "__main__":
    main()
