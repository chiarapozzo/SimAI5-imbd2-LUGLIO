import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Lab12-Simulazione esame (variante 3)"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (non ancora inizializzato, viene passato dal main dopo la creazione)
        self._controller = None
        # graphical elements
        self._title = None
        self._dd_genere = None
        self._btnCreaGrafo = None
        self._dd_film_start = None
        self._txt_budget = None
        self._btnCercaCammino = None
        self._btnCamminoBudget = None
        self.txt_result = None

    def load_interface(self):
        # title
        self._title = ft.Text("TdP-Simulazione esame imdb (variante 3)", color="blue", size=24)
        self._page.controls.append(self._title)

        # PUNTO 1 - selezione genere e creazione grafo
        self._dd_genere = ft.Dropdown(label="Genere", hint_text="Genere")
        self._controller.fillDDGeneri()

        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo", on_click=self._controller.handleCreaGrafo)

        row1 = ft.Row(
            [self._dd_genere, self._btnCreaGrafo],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.END
        )
        self._page.controls.append(row1)

        # PUNTO 2 - scelta film di partenza, cammino libero e cammino con budget
        self._dd_film_start = ft.Dropdown(label="Film di partenza", hint_text="Seleziona film", disabled=True)
        self._btnCercaCammino = ft.ElevatedButton(text="Cerca Cammino", on_click=self._controller.handleCercaCammino)

        self._txt_budget = ft.TextField(label="Budget massimo", hint_text="Es. 2000000", width=200, disabled=True)
        self._btnCamminoBudget = ft.ElevatedButton(
            text="Cammino con Budget",
            on_click=self._controller.handleCamminoBudget
        )

        row2 = ft.Row(
            [self._dd_film_start, self._btnCercaCammino],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.END
        )
        self._page.controls.append(row2)

        row3 = ft.Row(
            [self._txt_budget, self._btnCamminoBudget],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.END
        )
        self._page.controls.append(row3)

        # List View dove viene stampato l'output
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()