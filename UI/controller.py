import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDRegista(self):
        registi = self._model.getRegistiInGrafo()
        for r in registi:
            self._view._dd_regista.options.append(ft.dropdown.Option(key=r.id, text=r))
        self._view.update_page()

    def handleCreaGrafo(self, e):
        self._view.txt_result.controls.clear()
        anno = self._view._dd_anno.value
        if anno is None:
            self._view.create_alert("Seleziona un anno")
            return
        self._model.buildGraph(anno)
        nNodes, nEdges = self._model.getGraphDetails()
        self._view.txt_result.controls.append(ft.Text("Grafo creato correttamente:"))
        self._view.txt_result.controls.append(ft.Text(f"Il grafo contiene {nNodes} nodi e {nEdges} archi."))
        self._view._dd_regista.clean()
        self.fillDDRegista()
        self._view.update_page()

    def handleRegistiAdiacenti(self, e):
        self._view.txt_result.controls.clear()
        regista_id = self._view._dd_regista.value
        if regista_id is None:
            self._view.create_alert("Seleziona un registi")
            return
        regista = self._model.getRegistaById(regista_id)
        vicini = self._model.getVicini(regista)
        self._view.txt_result.controls.append(ft.Text(f"Vicini creato di {regista}:"))
        for v in vicini:
            self._view.txt_result.controls.append(ft.Text(f"{v[0]} - {v[1]} "))
        self._view.update_page()


    def handleCercaRegistiAffini(self, e):
        self._view.txt_result.controls.clear()
        regista_id = self._view._dd_regista.value
        c = self._view._txt_attori_condivisi.value
        if regista_id is None:
            self._view.create_alert("Seleziona un registi")
            return
        if c is None:
            self._view.create_alert("Scrivi un valore intero")
            return
        try:
            intC = int(c)
        except ValueError:
            self._view.create_alert("Scrivi un valore intero")
        regista = self._model.getRegistaById(regista_id)
        bestPath = self._model.getBestPath(regista, intC)
        if bestPath == []:
            self._view.txt_result.controls.append(ft.Text("Nessun elenco trovato"))
            self._view.update_page()
            return
        self._view.txt_result.controls.append(ft.Text(f"Registi adiacenti"))
        for r in bestPath:
            self._view.txt_result.controls.append(ft.Text(r))
        self._view.update_page()