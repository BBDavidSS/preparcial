# =============================
# main.py
# =============================
from controller.incidencia_controller import IncidenciaController


def main():
    controller = IncidenciaController()

    while True:
        print("\n--- Sistema de incidencias ---")
        print("1. Agregar incidencia")
        print("2. Mostrar incidencias")
        print("3. Guardar incidencias")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            controller.agregar_incidencia()
        elif opcion == "2":
            controller.mostrar_incidencias()
        elif opcion == "3":
            controller.guardar_incidencias()
        elif opcion == "4":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()


# =============================
# models/incidencia.py
# =============================
class Incidencia:
    def __init__(self, codigo, usuario, descripcion):
        self.codigo = codigo
        self.usuario = usuario
        self.descripcion = descripcion

    def resumen(self):
        return f"[GENERAL] {self.codigo} - {self.usuario} - {self.descripcion}"


class IncidenciaSoftware(Incidencia):
    def __init__(self, codigo, usuario, descripcion, aplicacion):
        super().__init__(codigo, usuario, descripcion)
        self.aplicacion = aplicacion

    def resumen(self):
        return (
            f"[SOFTWARE] {self.codigo} - {self.usuario} - {self.aplicacion} - {self.descripcion}"
        )


class IncidenciaHardware(Incidencia):
    def __init__(self, codigo, usuario, descripcion, dispositivo):
        super().__init__(codigo, usuario, descripcion)
        self.dispositivo = dispositivo

    def resumen(self):
        return (
            f"[HARDWARE] {self.codigo} - {self.usuario} - {self.dispositivo} - {self.descripcion}"
        )


# =============================
# controller/incidencia_controller.py
# =============================
from models.incidencia import (
    Incidencia,
    IncidenciaSoftware,
    IncidenciaHardware,
)
from storage.incidencia_storage import guardar_incidencias_txt


class IncidenciaController:
    def __init__(self):
        self.incidencias = []

    def agregar_incidencia(self):
        tipo = input("Tipo (software/hardware): ").strip().lower()
        codigo = input("Código: ").strip()
        usuario = input("Usuario: ").strip()
        descripcion = input("Descripción: ").strip()
        extra = input("Aplicación o dispositivo: ").strip()

        if tipo == "software":
            incidencia = IncidenciaSoftware(codigo, usuario, descripcion, extra)
        elif tipo == "hardware":
            incidencia = IncidenciaHardware(codigo, usuario, descripcion, extra)
        else:
            incidencia = Incidencia(codigo, usuario, descripcion)

        self.incidencias.append(incidencia)
        print("Incidencia registrada.")

    def mostrar_incidencias(self):
        if not self.incidencias:
            print("No hay incidencias registradas.")
            return

        for inc in self.incidencias:
            print(inc.resumen())

    def guardar_incidencias(self):
        guardar_incidencias_txt(self.incidencias)


# =============================
# storage/incidencia_storage.py
# =============================
def guardar_incidencias_txt(incidencias, archivo="incidencias.txt"):
    with open(archivo, "w", encoding="utf-8") as f:
        for inc in incidencias:
            f.write(inc.resumen() + "\n")

    print("Incidencias guardadas en incidencias.txt")


# =============================
# tests/test_incidencias.py
# =============================
from models.incidencia import IncidenciaSoftware, IncidenciaHardware


def test_resumen_software():
    inc = IncidenciaSoftware("001", "Brayan", "Error", "VSCode")
    assert "SOFTWARE" in inc.resumen()


def test_resumen_hardware():
    inc = IncidenciaHardware("002", "Ana", "Falla", "Teclado")
    assert "HARDWARE" in inc.resumen()


# =============================
# README.md
# =============================
"""
Sistema de Incidencias - Parcial

Estructura:
- models: clases del dominio (POO)
- controller: lógica del sistema (MVC)
- storage: persistencia
- tests: pruebas unitarias

Mejoras aplicadas:
- Eliminación de diccionarios → uso de clases
- Aplicación de herencia
- Separación de responsabilidades (MVC)
- Código más mantenible y escalable

Ejecución:
python main.py
"""

