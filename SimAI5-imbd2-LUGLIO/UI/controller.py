import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDGeneri(self):
        generi = self._model.getGenre()
        for g in generi:
            self._view._dd_genere.options.append(ft.dropdown.Option(g))
        self._view._page.update()

    def handleCreaGrafo(self, e):

        generi = self._view._dd_genere.value
        if generi is None :
            self._view.create_alert("Selezionare un genere dal menu a tendina")
            return

        self._model.buildGraph(generi)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato:"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.getNumNodes()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.getNumEdges()}"))
        self._view._page.update()

        top5Film = self._model.getTop5Film()
        self._view.txt_result.controls.append(ft.Text(f" 5 film con il grado uscente maggiore:  "))
        for u, grado in top5Film:
            self._view.txt_result.controls.append(ft.Text(f"{u.title}  : grado : {grado}"))
        self._view._page.update()

        aciclico = self._model.isDAG()
        if aciclico:
            self._view.txt_result.controls.append(ft.Text("Il grafo è aciclico (DAG)"))
        else:
            self._view.txt_result.controls.append(ft.Text("Il grafo contiene almeno un ciclo"))
        self._view._page.update()

        numero, largest = self._model.getCompConnesse()
        self._view.txt_result.controls.append(ft.Text(f"Il grafo ha {numero} componenti connesse"))
        self._view.txt_result.controls.append(ft.Text(f"La più grande è lunga {len(largest)}"))

        for l in largest:
            self._view.txt_result.controls.append(ft.Text(l.title))

        # sblocca i controlli del Punto 2
        self._view._dd_film_start.disabled = False
        self._view._btnCercaCammino.disabled = False
        self._view._txt_budget.disabled = False
        self._view._btnCamminoBudget.disabled = False

        self._view._dd_film_start.options.clear()
        for f in self._model._nodes:
            self._view._dd_film_start.options.append(ft.dropdown.Option(key=f.id, text=str(f.title)))

        self._view._page.update()

    def handleCercaCammino(self, e):
        if self._model.getNumNodes() == 0:
            self._view.create_alert("Creare prima il grafo")
            return

        film_scelto_id = self._view._dd_film_start.value
        if film_scelto_id is None:
            self._view.create_alert("Selezionare un film di partenza")
            return

        start = self._model.getFilmById(film_scelto_id)



        cammino = self._model.getCamminoLungo(start)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Cammino più lungo da {start} ({len(cammino)} nodi):"))
        for f in cammino:
            self._view.txt_result.controls.append(ft.Text(str(f)))
        self._view._page.update()

    def handleCamminoBudget(self, e):
        if self._model.getNumNodes() == 0:
            self._view.create_alert("Creare prima il grafo")
            return

        film_scelto = self._view._dd_film_start.value
        if film_scelto is None:
            self._view.create_alert("Selezionare un film di partenza")
            return

        try:
            budget = int(self._view._txt_budget.value)
        except (ValueError, TypeError):
            self._view.create_alert("Inserire un budget numerico valido")
            return

        start = self._model.getFilmById(film_scelto)
        cammino = self._model.getCamminoBudget(start, budget)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Cammino con budget {budget} ({len(cammino)} nodi):"))
        tot = 0
        for i in range(len(cammino) - 1):
            u, v = cammino[i], cammino[i + 1]
            peso = self._model._graph[u][v]["peso"]
            tot += peso
            self._view.txt_result.controls.append(ft.Text(f"{u} -> {v} : {peso}"))
        self._view.txt_result.controls.append(ft.Text(f"Totale speso: {tot}"))
        self._view._page.update()