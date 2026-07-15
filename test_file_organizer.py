"""Tests para file_organizer.py — ejecutar con: pytest test_file_organizer.py -v"""
from pathlib import Path
import pytest
from file_organizer import categoria_para, organizar


def test_categoria_para_documentos():
    assert categoria_para(".pdf") == "Documentos"
    assert categoria_para(".DOCX") == "Documentos"  # insensible a mayúsculas


def test_categoria_para_imagenes():
    assert categoria_para(".png") == "Imagenes"


def test_categoria_para_desconocida():
    assert categoria_para(".xyz") == "Otros"


def test_organizar_mueve_archivos(tmp_path):
    (tmp_path / "reporte.pdf").write_text("contenido")
    (tmp_path / "foto.png").write_text("contenido")
    (tmp_path / "notas.txt").write_text("contenido")

    resumen = organizar(tmp_path, dry_run=False)

    assert resumen == {"Documentos": 2, "Imagenes": 1}
    assert (tmp_path / "Documentos" / "reporte.pdf").exists()
    assert (tmp_path / "Documentos" / "notas.txt").exists()
    assert (tmp_path / "Imagenes" / "foto.png").exists()
    # las carpetas originales quedan vacías de archivos sueltos
    assert not (tmp_path / "reporte.pdf").exists()


def test_organizar_dry_run_no_mueve_nada(tmp_path):
    (tmp_path / "reporte.pdf").write_text("contenido")

    resumen = organizar(tmp_path, dry_run=True)

    assert resumen == {"Documentos": 1}
    # en dry-run el archivo debe seguir en su lugar original
    assert (tmp_path / "reporte.pdf").exists()
    assert not (tmp_path / "Documentos").exists()


def test_organizar_evita_sobrescribir_archivo_existente(tmp_path):
    (tmp_path / "Documentos").mkdir()
    (tmp_path / "Documentos" / "notas.txt").write_text("version vieja")
    (tmp_path / "notas.txt").write_text("version nueva")

    organizar(tmp_path, dry_run=False)

    assert (tmp_path / "Documentos" / "notas.txt").read_text() == "version vieja"
    assert (tmp_path / "Documentos" / "notas_copia.txt").read_text() == "version nueva"


def test_organizar_carpeta_invalida():
    with pytest.raises(NotADirectoryError):
        organizar(Path("/ruta/que/no/existe/123456"))
