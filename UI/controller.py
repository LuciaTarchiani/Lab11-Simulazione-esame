import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._genere = None
        self._artist = None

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
        self._artist = None

        # creato il grafo vado a riempire il dropdown degli artisti
        nodi = self._model.getNodi()
        self._view._ddArtist.options.clear()
        for n in nodi:
            self._view._ddArtist.options.append(
                ft.dropdown.Option(key = n.__str__(), data = n, on_click= self.read_artist)
            )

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

        archiMaggiori = self._model.get_archiMaggiori()
        for a in archiMaggiori:
            self._view.txt_result.controls.append(
                ft.Text(f"{a[0]} -> {a[1]} : {a[2]["weight"]}", color="green")
            )

        self._view.update_page()

    def read_artist(self, e):
        if e.control.data is None:
            self._artist = None
        else:
            self._artist = e.control.data
            print(f"l'artista selezionato è {self._artist}")
   # def handleCreaGrafo(self,e):
        #pass

    def handleCammino(self,e):
        if self._artist is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("Selezionare un artista dal Drop Down", color="red")
            )
            self._view.update_page()
            return

        percorso, costo = self._model.get_bestPath(self._artist)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"trovato il percorso più lungo con costo {costo}. Ecco i nodi del percorso", color="green")
        )

        for n in percorso:
            self._view.txt_result.controls.append(
                ft.Text(n, color="green")
            )
        self._view.update_page()
