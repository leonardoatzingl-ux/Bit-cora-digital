import flet as ft
import datetime


def texto_valido(valor):
    return bool(valor and valor.strip())


def main(page: ft.Page):
    page.title = "Bitácora Digital de Investigación"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.window_width = 430
    page.window_height = 850
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    titulo = ft.Text(
        "🧭 Bitácora Digital de Investigación",
        size=28,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    subtitulo = ft.Text(
        "Registra hallazgos del viaje de forma rápida, ordenada y visual.",
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    equipo = ft.TextField(
        label="Nombre del equipo",
        hint_text="Ej. Guardianes del Cerro",
        prefix_icon=ft.Icons.GROUP,
        border_radius=14,
        width=360
    )

    responsable = ft.TextField(
        label="Responsable del registro",
        hint_text="Escribe tu nombre",
        prefix_icon=ft.Icons.PERSON,
        border_radius=14,
        width=360
    )

    variable = ft.Dropdown(
        label="Variable investigada",
        leading_icon=ft.Icons.SCIENCE,
        border_radius=14,
        width=360,
        options=[
            ft.dropdown.Option("Temperatura"),
            ft.dropdown.Option("Humedad"),
            ft.dropdown.Option("Flora"),
            ft.dropdown.Option("Fauna"),
            ft.dropdown.Option("Calidad del agua"),
            ft.dropdown.Option("Condiciones del suelo"),
        ]
    )

    lugar = ft.TextField(
        label="Lugar o zona observada",
        hint_text="Ej. Sendero norte / Zona del río / Área rocosa",
        prefix_icon=ft.Icons.PLACE,
        border_radius=14,
        width=360
    )

    prioridad = ft.Dropdown(
        label="Nivel de prioridad del registro",
        leading_icon=ft.Icons.PRIORITY_HIGH,
        border_radius=14,
        width=360,
        options=[
            ft.dropdown.Option("Baja"),
            ft.dropdown.Option("Media"),
            ft.dropdown.Option("Alta"),
            ft.dropdown.Option("Urgente"),
        ]
    )

    hallazgo = ft.TextField(
        label="Hallazgo principal",
        hint_text="Describe brevemente qué encontraste",
        prefix_icon=ft.Icons.TRAVEL_EXPLORE,
        border_radius=14,
        width=360
    )

    observaciones = ft.TextField(
        label="Observaciones de campo",
        hint_text="Escribe detalles importantes del registro...",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_radius=14,
        width=360
    )

    salida = ft.Container(
        content=ft.Text("Aquí aparecerá el resumen del registro 📋", size=14),
        padding=15,
        border_radius=16,
        bgcolor=ft.Colors.BLUE_50,
        width=380
    )

    def guardar_registro(e):
        if (
            not texto_valido(equipo.value)
            or not texto_valido(responsable.value)
            or not variable.value
            or not texto_valido(lugar.value)
            or not prioridad.value
            or not texto_valido(hallazgo.value)
            or not texto_valido(observaciones.value)
        ):

            salida.content = ft.Text(
                "⚠️ Completa todos los campos antes de guardar.",
                size=14,
                weight=ft.FontWeight.BOLD
            )
            salida.bgcolor = ft.Colors.RED_100

        else:
            resumen = (
                f"✅ Registro guardado con éxito\n\n"
                f"👥 Equipo: {equipo.value.strip()}\n"
                f"🧑 Responsable: {responsable.value.strip()}\n"
                f"🔬 Variable: {variable.value}\n"
                f"📍 Lugar: {lugar.value.strip()}\n"
                f"🚨 Prioridad: {prioridad.value}\n"
                f"🌟 Hallazgo: {hallazgo.value.strip()}\n"
                f"📝 Observaciones: {observaciones.value.strip()}"
            )

            salida.content = ft.Text(resumen, size=14)
            salida.bgcolor = ft.Colors.GREEN_100

        page.update()

    def limpiar_formulario(e):
        equipo.value = ""
        responsable.value = ""
        variable.value = None
        lugar.value = ""
        prioridad.value = None
        hallazgo.value = ""
        observaciones.value = ""

        salida.content = ft.Text(
            "Formulario limpio. Listo para un nuevo registro 🚀",
            size=14
        )
        salida.bgcolor = ft.Colors.AMBER_100

        page.update()

    botones = ft.Row(
        controls=[
            ft.ElevatedButton(
                "Guardar",
                icon=ft.Icons.SAVE,
                on_click=guardar_registro
            ),
            ft.OutlinedButton(
                "Limpiar",
                icon=ft.Icons.CLEANING_SERVICES,
                on_click=limpiar_formulario
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    tarjeta = ft.Container(
        content=ft.Column(
            controls=[
                titulo,
                subtitulo,
                ft.Divider(),
                equipo,
                responsable,
                variable,
                lugar,
                prioridad,
                hallazgo,
                observaciones,
                botones,
                salida
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        width=390,
        padding=20,
        border_radius=24,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=18,
            color=ft.Colors.BLACK12,
            offset=ft.Offset(0, 4)
        )
    )

    page.add(tarjeta)


ft.run(main)