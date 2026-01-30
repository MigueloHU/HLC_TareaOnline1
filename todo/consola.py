# todo/consola.py

from __future__ import annotations

from datetime import date
from typing import Optional

from todo.modelo import GestorTareas, Tarea, Prioridad


# MENÚ PRINCIPAL


def menu_principal(gestor: GestorTareas):
    while True:
        cabecera("GESTOR DE TAREAS - CONSOLA")
        print("1. Listar tareas")
        print("2. Añadir tarea")
        print("3. Editar tarea")
        print("4. Eliminar tarea")
        print("5. Marcar tarea como completada")
        print("6. Buscar tarea")
        print("7. Filtrar tareas")
        print("8. Guardar y salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            accion_listar(gestor)
        elif opcion == "2":
            accion_anadir(gestor)
        elif opcion == "3":
            accion_editar(gestor)
        elif opcion == "4":
            accion_eliminar(gestor)
        elif opcion == "5":
            accion_marcar_completada(gestor)
        elif opcion == "6":
            accion_buscar(gestor)
        elif opcion == "7":
            accion_filtrar(gestor)
        elif opcion == "8":
            return True
        else:
            print("\nOpción no válida.")
            pausa()




# UTILIDADES


def cabecera(titulo: str):
    print (" ")
    print(titulo)
    print("************************** ")


def pausa():
    input("\nPulse ENTER para continuar...")


def confirmar_sn(mensaje: str):
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ("s", "si", "sí"):
            return True
        if valor in ("n", "no"):
            return False
        print("Responda S o N.")



# ENTRADA DE DATOS


def pedir_texto_obligatorio(mensaje: str):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo es obligatorio.")


def pedir_texto_opcional(mensaje: str):
    return input(mensaje).strip()


def pedir_fecha_opcional(mensaje: str):
    valor = input(mensaje).strip()
    if valor == "":
        return None

    try:
        partes = valor.split("-")
        if len(partes) != 3:
            raise ValueError
        anio = int(partes[0])
        mes = int(partes[1])
        dia = int(partes[2])
        return date(anio, mes, dia)
    except ValueError:
        print(" Formato incorrecto. Usa YYYY-MM-DD o ENTER para omitir.")
        return pedir_fecha_opcional(mensaje)


def pedir_prioridad_opcional(mensaje: str):
    while True:
        valor = input(mensaje).strip().lower()
        if valor == "":
            return None
        if valor in ("baja", "media", "alta"):
            return Prioridad(valor)
        print("Prioridad inválida. Escribe baja/media/alta o ENTER para mantener.")


def pedir_prioridad_obligatoria(mensaje: str):
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ("baja", "media", "alta"):
            return Prioridad(valor)
        print("Prioridad inválida. Escribe baja/media/alta.")


def pedir_etiquetas(mensaje: str):
    valor = input(mensaje).strip()
    if valor == "":
        return []
    return [x.strip() for x in valor.split(",") if x.strip()]


def pedir_id(mensaje: str):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Debes escribir un ID.")



# LISTADO TABLA


def _cortar(texto: str, ancho: int):
    if len(texto) <= ancho:
        return texto
    return texto[: ancho - 3] + "..."


def id_corto(tarea_id: str, n: int = 8):
    if not tarea_id:
        return "--------"
    return tarea_id[:n] + "..."

# Revisar formato
#
def mostrar_tabla(tareas: list[Tarea]):
    cabecera("To-Do List - Usuario")

    print("+" + "-" * 71 + "+")
    print("| " + f"{'#':<3} | {'ID':<13} | {'TÍTULO':<26} | {'PRIOR':<5} | {'LÍMITE':<10} |")
    print("+" + "-" * 71 + "+")

    if not tareas:
        print("|" + f"{'(sin tareas)':^71}" + "|")
        print("+" + "-" * 71 + "+")
        return

    i = 1
    for t in tareas:
        id_short = f"[{id_corto(t.id)}]"
        titulo = _cortar(t.titulo, 26)
        prior = t.prioridad.value.upper()
        limite = t.fecha_limite.isoformat() if t.fecha_limite else ""
        print(f"| {i:<3} | {id_short:<12} | {titulo:<26} | {prior:<5} | {limite:<10} |")
        i += 1

    print("+" + "-" * 71 + "+")


# ACCIONES

def accion_listar(gestor: GestorTareas):
    tareas = gestor.listar()
    mostrar_tabla(tareas)

    # Para copiar el ID completo
    if tareas:
        print("\nIDs completos:")
        for t in tareas:
            print(f"- {t.titulo}: {t.id}")

    pausa()


def accion_anadir(gestor: GestorTareas):
    cabecera("AÑADIR TAREA")

    titulo = pedir_texto_obligatorio("Título: ")
    descripcion = pedir_texto_opcional("Descripción: ")
    fecha_limite = pedir_fecha_opcional("Fecha límite (YYYY-MM-DD): ")
    prioridad = pedir_prioridad_obligatoria("Prioridad (baja/media/alta): ")
    etiquetas = pedir_etiquetas("Etiquetas (coma-separadas): ")

    print("\n[1] Guardar   [2] Cancelar")
    op = input("Seleccione una opción: ").strip()

    if op != "1":
        print("\nOperación cancelada.")
        pausa()
        return

    tarea = Tarea(
        titulo=titulo,
        descripcion=descripcion,
        fecha_limite=fecha_limite,
        prioridad=prioridad,
        etiquetas=etiquetas
    )
    gestor.anadir(tarea)

    print("\n Tarea guardada correctamente.")
    pausa()


def accion_editar(gestor: GestorTareas):
    cabecera("EDITAR TAREA")

    tarea_id = pedir_id("ID: ")
    tarea = gestor.obtener_por_id(tarea_id)

    if tarea is None:
        print("\nNo existe una tarea con ese ID.")
        pausa()
        return

    print(f"\nTítulo (actual: {tarea.titulo})")
    nuevo_titulo = pedir_texto_opcional("Nuevo título (ENTER para mantener): ").strip()

    print(f"\nDescripción (actual: {tarea.descripcion if tarea.descripcion else '-'})")
    nueva_desc = pedir_texto_opcional("Nueva descripción (ENTER para mantener): ").strip()

    actual_limite = tarea.fecha_limite.isoformat() if tarea.fecha_limite else "-"
    print(f"\nFecha límite (actual: {actual_limite})")
    print("Nueva fecha (YYYY-MM-DD) (ENTER para mantener, '-' para borrar):")
    nueva_fecha_txt = input("> ").strip()
    nueva_fecha = tarea.fecha_limite

    if nueva_fecha_txt == "-":
        nueva_fecha = None
    elif nueva_fecha_txt != "":
        def _parse_fecha(txt: str):
            try:
                partes = txt.split("-")
                if len(partes) != 3:
                    return None
                return date(int(partes[0]), int(partes[1]), int(partes[2]))
            except ValueError:
                return None

        parseada = _parse_fecha(nueva_fecha_txt)
        if parseada is None:
            print("Fecha inválida. Se mantiene la actual.")
        else:
            nueva_fecha = parseada

    print(f"\nPrioridad (actual: {tarea.prioridad.value.upper()})")
    nueva_pr = pedir_prioridad_opcional("Nueva prioridad (baja/media/alta) (ENTER para mantener): ")
    prioridad_final = tarea.prioridad if nueva_pr is None else nueva_pr

    etiquetas_actual = ", ".join(tarea.etiquetas) if tarea.etiquetas else "-"
    print(f"\nEtiquetas (actual: {etiquetas_actual})")
    print("Nuevas etiquetas (coma) (ENTER para mantener, '-' para borrar):")
    nuevas_et = input("> ").strip()
    etiquetas_final = tarea.etiquetas

    if nuevas_et == "-":
        etiquetas_final = []
    elif nuevas_et != "":
        etiquetas_final = [x.strip() for x in nuevas_et.split(",") if x.strip()]

    print("\n[1] Guardar cambios   [2] Cancelar")
    op = input("Seleccione una opción: ").strip()

    if op != "1":
        print("\nEdición cancelada.")
        pausa()
        return

    if nuevo_titulo != "":
        tarea.titulo = nuevo_titulo
    if nueva_desc != "":
        tarea.descripcion = nueva_desc

    tarea.fecha_limite = nueva_fecha
    tarea.prioridad = prioridad_final
    tarea.etiquetas = etiquetas_final

    print("\nCambios guardados correctamente.")
    pausa()


def accion_eliminar(gestor: GestorTareas):
    cabecera("ELIMINAR TAREA")

    tarea_id = pedir_id("ID de la tarea a eliminar: ")
    tarea = gestor.obtener_por_id(tarea_id)

    if tarea is None:
        print("\nNo existe una tarea con ese ID.")
        pausa()
        return

    ok = confirmar_sn("\n¿Confirma que desea eliminar esta tarea? (S/N): ")
    if not ok:
        print("\n Eliminación cancelada.")
        pausa()
        return

    eliminado = gestor.eliminar_por_id(tarea_id)
    if eliminado:
        print("\n Tarea eliminada correctamente.")
    else:
        print("\n No se pudo eliminar (ID no encontrado).")

    pausa()


def accion_marcar_completada(gestor: GestorTareas):
    cabecera("MARCAR COMO COMPLETADA")

    tarea_id = pedir_id("ID de la tarea: ")
    ok = gestor.marcar_completada(tarea_id)

    if ok:
        print("\nTarea marcada como completada.")
    else:
        print("\nNo existe una tarea con ese ID.")

    pausa()


def accion_buscar(gestor: GestorTareas):
    cabecera("BUSCAR TAREA")

    texto = pedir_texto_obligatorio("Buscar (título/descripcion): ")
    resultados = gestor.buscar_texto(texto)

    if not resultados:
        print("\nNo se han encontrado tareas.")
        pausa()
        return

    mostrar_tabla(resultados)
    pausa()


def accion_filtrar(gestor: GestorTareas):
    cabecera("FILTRAR TAREAS")

    print("Filtrar por:")
    print("1. Estado")
    print("2. Prioridad")
    print("3. Etiquetas")
    op = input("\nSeleccione opción: ").strip()

    tareas = []
    if op == "1":
        print("\nEstado:")
        print("1. Pendientes")
        print("2. Completadas")
        op2 = input("\nSeleccione opción: ").strip()
        if op2 == "1":
            tareas = gestor.filtrar(estado="pendiente")
        elif op2 == "2":
            tareas = gestor.filtrar(estado="completada")
        else:
            print("\nOpción no válida.")
            pausa()
            return

    elif op == "2":
        pr = pedir_texto_obligatorio("\nPrioridad (baja/media/alta): ").lower()
        if pr not in ("baja", "media", "alta"):
            print("\nPrioridad no válida.")
            pausa()
            return
        tareas = gestor.filtrar(prioridad=pr)

    elif op == "3":
        et = pedir_texto_obligatorio("\nEtiqueta exacta: ").lower()
        tareas = gestor.filtrar(etiqueta=et)

    else:
        print("\nOpción no válida.")
        pausa()
        return

    if not tareas:
        print("\n(No hay tareas con ese filtro)")
        pausa()
        return

    mostrar_tabla(tareas)
    pausa()



