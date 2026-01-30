# todo/modelo.py

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, date
from enum import Enum
from typing import List, Optional, Any, Dict
import uuid


class Prioridad(str, Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


class Estado(str, Enum):
    PENDIENTE = "pendiente"
    COMPLETADA = "completada"


@dataclass
class Tarea:
    titulo: str
    descripcion: str = ""
    fecha_limite: Optional[date] = None
    prioridad: Prioridad = Prioridad.MEDIA
    etiquetas: List[str] = field(default_factory=list)
    estado: Estado = Estado.PENDIENTE

    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    fecha_creacion: datetime = field(default_factory=datetime.now)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "fecha_limite": self.fecha_limite.isoformat() if self.fecha_limite else None,
            "prioridad": self.prioridad.value,
            "etiquetas": list(self.etiquetas),
            "estado": self.estado.value,
            "fecha_creacion": self.fecha_creacion.isoformat(),
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]):
        # Variables
        titulo = ""
        descripcion = ""
        fecha_limite = None
        prioridad = Prioridad.MEDIA
        etiquetas = []
        estado = Estado.PENDIENTE
        tarea_id = ""
        fecha_creacion = datetime.now()

        titulo = str(data.get("titulo", "")).strip()
        descripcion = str(data.get("descripcion", "")).strip()

        fecha_txt = data.get("fecha_limite")
        if isinstance(fecha_txt, str) and fecha_txt.strip() != "":
            try:
                partes = fecha_txt.split("-")
                if len(partes) == 3:
                    anio = int(partes[0])
                    mes = int(partes[1])
                    dia = int(partes[2])
                    fecha_limite = date(anio, mes, dia)
            except ValueError:
                fecha_limite = None

        pr_txt = str(data.get("prioridad", "media")).lower()
        if pr_txt in ("baja", "media", "alta"):
            prioridad = Prioridad(pr_txt)

        et = data.get("etiquetas", [])
        if isinstance(et, list):
            etiquetas = [str(x).strip() for x in et if str(x).strip() != ""]

        est_txt = str(data.get("estado", "pendiente")).lower()
        if est_txt in ("pendiente", "completada"):
            estado = Estado(est_txt)

        tarea_id = str(data.get("id", "")).strip()
        if tarea_id == "":
            tarea_id = str(uuid.uuid4())

        fc_txt = data.get("fecha_creacion")
        if isinstance(fc_txt, str) and fc_txt.strip() != "":
            try:
                fecha_creacion = datetime.fromisoformat(fc_txt)
            except ValueError:
                fecha_creacion = datetime.now()

        return Tarea(
            titulo=titulo if titulo else "(Sin título)",
            descripcion=descripcion,
            fecha_limite=fecha_limite,
            prioridad=prioridad,
            etiquetas=etiquetas,
            estado=estado,
            id=tarea_id,
            fecha_creacion=fecha_creacion,
        )


class GestorTareas:
    def __init__(self):
        self._tareas: List[Tarea] = []

    def anadir(self, tarea: Tarea):
        self._tareas.append(tarea)

    def listar(self):
        return list(self._tareas)

    def reemplazar_todas(self, tareas: List[Tarea]):
        self._tareas = list(tareas)

    def obtener_por_id(self, tarea_id: str):
        for tarea in self._tareas:
            if tarea.id == tarea_id:
                return tarea
        return None
        
    def obtener_por_id(self, tarea_id: str):
        for tarea in self._tareas:
            if tarea.id == tarea_id:
                return tarea
        return None

    def eliminar_por_id(self, tarea_id: str):
        indice = 0
        for t in self._tareas:
            if t.id == tarea_id:
                del self._tareas[indice]
                return True
            indice += 1
        return False

    def marcar_completada(self, tarea_id: str):
        tarea = self.obtener_por_id(tarea_id)
        if tarea is None:
            return False
        tarea.estado = Estado.COMPLETADA
        return True

    def desmarcar_completada(self, tarea_id: str):
        tarea = self.obtener_por_id(tarea_id)
        if tarea is None:
            return False
        tarea.estado = Estado.PENDIENTE
        return True
    
    def buscar_texto(self, texto: str):
        texto = texto.strip().lower()
        if texto == "":
            return []

        resultados = []
        for t in self._tareas:
            titulo = t.titulo.lower()
            descripcion = t.descripcion.lower()

            if texto in titulo or texto in descripcion:
                resultados.append(t)

        return resultados

    def filtrar(
        self,
        estado: Optional[str] = None,
        prioridad: Optional[str] = None,
        etiqueta: Optional[str] = None
    ):

        # Variables al inicio
        resultado = []
        est = None
        pr = None
        et = None

        est = estado.strip().lower() if isinstance(estado, str) else None
        pr = prioridad.strip().lower() if isinstance(prioridad, str) else None
        et = etiqueta.strip().lower() if isinstance(etiqueta, str) else None

        for t in self._tareas:
            if est and t.estado.value != est:
                continue
            if pr and t.prioridad.value != pr:
                continue
            if et:
                etiquetas_tarea = [x.lower() for x in t.etiquetas]
                if et not in etiquetas_tarea:
                    continue
            resultado.append(t)

        return resultado

    def ordenar(self, tareas: List[Tarea], criterio: str):
        criterio = criterio.strip().lower()

        if criterio == "fecha_limite":
            # None al final
            return sorted(tareas, key=lambda t: (t.fecha_limite is None, t.fecha_limite))
        if criterio == "prioridad":
            # alta primero
            mapa = {"alta": 0, "media": 1, "baja": 2}
            return sorted(tareas, key=lambda t: mapa.get(t.prioridad.value, 99))
        if criterio == "fecha_creacion":
            return sorted(tareas, key=lambda t: t.fecha_creacion)

        # Devuelve igual
        return list(tareas)

