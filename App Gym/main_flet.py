import flet as ft
from flet import Icons
from modelo_flet import Conexion, BaseDeDatos

def main(page: ft.Page):
    db = BaseDeDatos()
    Conexion.crear_tabla()

    page.title = "Rutinas diarias Gimnasio"
    page.scroll = "auto"
    page.padding = 20

    # Controles de entrada
    nombre = ft.TextField(label="Ejercicio", width=300)
    series = ft.TextField(label="Series", width=100)
    repeticiones = ft.TextField(label="Repeticiones", width=100)
    peso = ft.TextField(label="Peso (kg)", width=100)
    salida_base = ft.Column()
    id_editando_base = ft.Ref[int]()

    dia_base_dropdown = ft.Dropdown(
        label="Seleccionar día",
        options=[ft.dropdown.Option(d) for d in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]],
        width=200
    )

    def cargar_rutina_base(e=None):
        salida_base.controls.clear()
        if dia_base_dropdown.value:
            ejercicios = db.obtener_ejercicios_base(dia_base_dropdown.value)
            for ej_id, nombre_ej, s, r, p in ejercicios:
                fila = ft.Row([
                    ft.Text(f"{nombre_ej} - {s}x{r} - {p} kg", expand=True),
                    ft.IconButton(icon=Icons.EDIT, on_click=lambda e, id=ej_id: cargar_para_editar_base(id)),
                    ft.IconButton(icon=Icons.DELETE, on_click=lambda e, id=ej_id: eliminar_ejercicio_base(id)),
                ])
                salida_base.controls.append(fila)
        page.update()

    def agregar_o_editar_base(e):
        if all([dia_base_dropdown.value, nombre.value, series.value, repeticiones.value, peso.value]):
            if id_editando_base.current:
                db.editar_ejercicio_base(
                    id_editando_base.current,
                    nombre.value,
                    int(series.value),
                    int(repeticiones.value),
                    float(peso.value)
                )
                page.snack_bar = ft.SnackBar(ft.Text("Ejercicio editado"), open=True)
                id_editando_base.current = None
            else:
                db.agregar_ejercicio_base(
                    dia_base_dropdown.value,
                    nombre.value,
                    int(series.value),
                    int(repeticiones.value),
                    float(peso.value)
                )
                page.snack_bar = ft.SnackBar(ft.Text("Ejercicio agregado"), open=True)
            limpiar_formulario()
            cargar_rutina_base()

    def cargar_para_editar_base(id_ejercicio, e=None):
        ejercicios = db.obtener_ejercicios_base(dia_base_dropdown.value)
        for ej_id, nombre_ej, s, r, p in ejercicios:
            if ej_id == id_ejercicio:
                id_editando_base.current = id_ejercicio
                nombre.value = nombre_ej
                series.value = str(s)
                repeticiones.value = str(r)
                peso.value = str(p)
                page.snack_bar = ft.SnackBar(ft.Text("Editando ejercicio"), open=True)
                page.update()
                break

    def eliminar_ejercicio_base(id_ejercicio):
        db.eliminar_ejercicio_base(id_ejercicio)
        cargar_rutina_base()
        page.snack_bar = ft.SnackBar(ft.Text("Ejercicio eliminado"), open=True)
        page.update()

    def limpiar_formulario():
        nombre.value = ""
        series.value = ""
        repeticiones.value = ""
        peso.value = ""
        id_editando_base.current = None
        page.update()

    # UI
    page.add(
        ft.Text("Anotá los ejercicios y editalos según el dia y los cambios que hagas", size=20, weight="bold"),
        ft.Row([dia_base_dropdown, ft.ElevatedButton("Cargar rutina", on_click=cargar_rutina_base)]),
        ft.Row([nombre, series, repeticiones, peso]),
        ft.ElevatedButton("Agregar / Editar", on_click=agregar_o_editar_base),
        salida_base
    )

    cargar_rutina_base()
    page.update()

ft.app(target=main, view=ft.WEB_BROWSER port=8000)
