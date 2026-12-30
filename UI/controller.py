import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._genere = None

    def fillDDGenre(self):
        generi = self._model.getAllGeneri()
        # andiamo a riempire il dd
        for g in generi:
            self._view._ddGenre.options.append(
                ft.dropdown.Option(key = g.__str__(), data = g, on_click= self.read_genre)
            )
        self._view.update_page()

    def read_genre(self, e):
        if e.control.data is None:
            self._genere = None
        else:
            self._genere = e.control.data
            print(f"il genere selezionato è {self._genere}")

    def handleCreaGrafo(self, e):
        if self._genere is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("Selezionare un genere dal Drop Down", color="red")
            )
            self._view.update_page()
            return

        self._model.buildGraph(self._genere.GenreId)

        numNodi = self._model.get_numNodi()
        numArchi = self._model.get_numArchi()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text("grafo creato correttamente", color = "green")
        )
        self._view.txt_result.controls.append(
            ft.Text(f"il grafo contiene {numNodi} nodi e {numArchi} archi", color="green")
        )
        artistaInfluente, influenza = self._model.get_artistaInfluente()

        self._view.txt_result.controls.append(
            ft.Text(f"Artista più influente {artistaInfluente} con influenza {influenza}", color="green")
        )
        self._view.update_page()


   # def handleCreaGrafo(self,e):
        #pass

    def handleCammino(self,e):
        pass