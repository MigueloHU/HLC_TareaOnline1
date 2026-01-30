# todo/storage.py

from __future__ import annotations

import json
from pathlib import Path
from typing import List

from todo.modelo import Tarea


def cargar_tareas(ruta: str):
    path = Path(ruta)

    if not path.exists():
        return []

    try:
        texto = path.read_text(encoding="utf-8")
        data = json.loads(texto)

        if not isinstance(data, list):
            return []

        tareas = []
        item = None
        for item in data:
            if isinstance(item, dict):
                tareas.append(Tarea.from_dict(item))
        return tareas

    except (OSError, json.JSONDecodeError):
        return []


def guardar_tareas(ruta: str, tareas: List[Tarea]):
    path = Path(ruta)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        data = [t.to_dict() for t in tareas]
        texto = json.dumps(data, ensure_ascii=False, indent=2)
        path.write_text(texto, encoding="utf-8")
        return True
    except OSError:
        return False
