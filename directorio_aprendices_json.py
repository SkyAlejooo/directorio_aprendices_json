import json
from typing import List, Dict
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

# Archivo JSON donde se almacenan los aprendices
ARCHIVO_JSON = "aprendices.json"

def cargar_aprendices() -> List[Dict]:
    """
    Carga los aprendices desde el archivo JSON.
    """
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_aprendices(aprendices: List[Dict]) -> None:
    """
    Guarda los aprendices en el archivo JSON.
    """
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(aprendices, f, ensure_ascii=False, indent=4)

def mostrar_aprendices(aprendices: List[Dict]) -> None:
    """
    Muestra los aprendices en una tabla bonita usando rich.
    """
    if not aprendices:
        console.print(Panel("[bold green]📭 No se encontraron registros de aprendices.[/bold green]", title="Estado del Sistema", style="green"))
        return

    table = Table(title="👥 [bold red]Registro de Estudiantes[/bold red]")
    table.add_column("ID", style="red", justify="right")
    table.add_column("Nombre", style="blue")
    table.add_column("Apellido", style="blue")
    table.add_column("Ubicación", style="red")
    table.add_column("Contacto", style="magenta")
    table.add_column("Grupo", style="yellow")

    for idx, aprendiz in enumerate(aprendices):
        table.add_row(
            str(idx),
            aprendiz["nombre"],
            aprendiz["apellido"],
            aprendiz["direccion"],
            str(aprendiz["telefono"]),
            str(aprendiz["ficha"])
        )
    console.print(table)

def solicitar_entero(mensaje: str) -> int:
    """
    Solicita un número entero al usuario con validación y decoración Rich.
    """
    while True:
        valor = console.input(f"[bold magenta]{mensaje}[/bold magenta] ")
        if valor.isdigit():
            return int(valor)
        console.print("[bold green]⚠ Valor incorrecto. Introduzca un número válido.[/bold green]")

def solicitar_texto(mensaje: str) -> str:
    """
    Solicita un texto no vacío al usuario con decoración Rich.
    """
    while True:
        valor = console.input(f"[bold magenta]{mensaje}[/bold magenta] ").strip()
        if valor:
            return valor
        console.print("[bold green]⚠ Campo obligatorio. No puede permanecer vacío.[/bold green]")

def agregar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Agrega un nuevo aprendiz al directorio.
    """
    console.print(Panel("[bold red]➕ Incorporar nuevo estudiante[/bold red]", title="Alta de Registro", style="red"))
    nombre = solicitar_texto("Nombre del estudiante")
    apellido = solicitar_texto("Apellidos del estudiante")
    direccion = solicitar_texto("Domicilio particular")
    telefono = solicitar_entero("Número de contacto")
    ficha = solicitar_entero("Código de grupo formativo")
    aprendiz = {
        "nombre": nombre,
        "apellido": apellido,
        "direccion": direccion,
        "telefono": telefono,
        "ficha": ficha
    }
    aprendices.append(aprendiz)
    guardar_aprendices(aprendices)
    console.print("[bold red]✅ Registro completado exitosamente.[/bold red]")

def actualizar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Actualiza los datos de un aprendiz por índice.
    """
    console.print(Panel("[bold magenta]✏️ Modificar información del estudiante[/bold magenta]", title="Actualización de Datos", style="magenta"))
    mostrar_aprendices(aprendices)
    if not aprendices:
        return
    indice = solicitar_entero("Seleccione el ID del registro a modificar")
    if 0 <= indice < len(aprendices):
        nombre = solicitar_texto("Nombre actualizado")
        apellido = solicitar_texto("Apellidos actualizados")
        direccion = solicitar_texto("Nueva ubicación")
        telefono = solicitar_entero("Nuevo contacto telefónico")
        ficha = solicitar_entero("Nuevo código de grupo")
        aprendices[indice] = {
            "nombre": nombre,
            "apellido": apellido,
            "direccion": direccion,
            "telefono": telefono,
            "ficha": ficha
        }
        guardar_aprendices(aprendices)
        console.print("[bold red]✅ Información actualizada correctamente.[/bold red]")
    else:
        console.print("[bold green]❌ Identificador no válido. Verifique el ID seleccionado.[/bold green]")

def eliminar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Elimina un aprendiz por índice.
    """
    console.print(Panel("[bold green]🗑️ Retirar estudiante del sistema[/bold green]", title="Baja de Registro", style="green"))
    mostrar_aprendices(aprendices)
    if not aprendices:
        return
    indice = solicitar_entero("Seleccione el ID del registro a eliminar")
    if 0 <= indice < len(aprendices):
        del aprendices[indice]
        guardar_aprendices(aprendices)
        console.print("[bold red]✅ Registro eliminado del sistema.[/bold red]")
    else:
        console.print("[bold green]❌ Identificador no válido. Verifique el ID seleccionado.[/bold green]")

def menu() -> None:
    """
    Muestra el menú principal y permite al usuario gestionar aprendices.
    """
    aprendices = cargar_aprendices()
    while True:
        console.clear()
        console.rule("[bold red]🎓 Sistema de Gestión Estudiantil 🎓[/bold red]")
        console.print(Panel(
            "[bold yellow]1.[/bold yellow] [blue]Consultar estudiantes registrados[/blue]\n"
            "[bold yellow]2.[/bold yellow] [blue]Registrar nuevo estudiante[/blue]\n"
            "[bold yellow]3.[/bold yellow] [blue]Editar información estudiantil[/blue]\n"
            "[bold yellow]4.[/bold yellow] [blue]Eliminar registro estudiantil[/blue]\n"
            "[bold yellow]5.[/bold yellow] [blue]Finalizar sesión[/blue]",
            title="Panel de Control", style="yellow"
        ))
        opcion = console.input("[bold cyan]Elija una opción del menú:[/bold cyan] ")

        if opcion == "1":
            console.clear()
            mostrar_aprendices(aprendices)
            console.input("[bold yellow]Presione Enter para regresar...[/bold yellow]")
        elif opcion == "2":
            console.clear()
            agregar_aprendiz(aprendices)
            console.input("[bold yellow]Presione Enter para regresar...[/bold yellow]")
        elif opcion == "3":
            console.clear()
            actualizar_aprendiz(aprendices)
            console.input("[bold yellow]Presione Enter para regresar...[/bold yellow]")
        elif opcion == "4":
            console.clear()
            eliminar_aprendiz(aprendices)
            console.input("[bold yellow]Presione Enter para regresar...[/bold yellow]")
        elif opcion == "5":
            console.print(Panel("[bold yellow]👋 Sesión finalizada. ¡Hasta pronto![/bold yellow]", title="Cierre del Sistema", style="yellow"))
            break
        else:
            console.print("[bold green]❌ Selección incorrecta. Intente nuevamente.[/bold green]")
            console.input("[bold yellow]Presione Enter para continuar...[/bold yellow]")

if __name__ == "__main__":
    menu()