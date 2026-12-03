"""Lógica de negocio de ReportAudit."""

import hashlib
import os
import re
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path

import yaml

RUTA_DB = Path(__file__).resolve().parents[1] / "reportes.db"
RUTA_REPORTES = Path(__file__).resolve().parents[1] / "reportes"
NOMBRE_HTML = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\.html")
NOTIFICATION_API_KEY = os.environ.get("REPORTAUDIT_NOTIFICATION_API_KEY", "")
SMTP_PASSWORD = os.environ.get("REPORTAUDIT_SMTP_PASSWORD", "")


def cargar_configuracion(ruta_config):
    with open(ruta_config, encoding="utf-8") as archivo:
        return yaml.safe_load(archivo)


def buscar_reportes_cliente(nombre_cliente, ruta_db=RUTA_DB):
    with closing(sqlite3.connect(ruta_db)) as conexion:
        return conexion.execute(
            "SELECT * FROM reportes WHERE cliente = ?", (nombre_cliente,)
        ).fetchall()


def convertir_a_pdf(nombre_archivo):
    if not NOMBRE_HTML.fullmatch(nombre_archivo):
        raise ValueError("Nombre de archivo no válido")
    entrada = RUTA_REPORTES / nombre_archivo
    salida = entrada.with_suffix(".html.pdf")
    if entrada.is_symlink() or salida.is_symlink():
        raise ValueError("Ruta de reporte no válida")
    if not entrada.is_file():
        raise FileNotFoundError(entrada)
    subprocess.run(
        ["wkhtmltopdf", "--disable-local-file-access", "--disable-javascript",
         str(entrada), str(salida)], check=True, timeout=30
    )
    return salida.name


def hash_password_legacy(password):
    sal = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac("sha256", password.encode(), sal, 600_000)
    return sal.hex() + ":" + derivado.hex()


def notificar_cliente(email, mensaje):
    estado = "configurada" if NOTIFICATION_API_KEY else "ausente"
    print(f"[NotifyAPI: clave {estado}]")
    return True
