import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.DiGraph()
        self.best_path = []
        self.best_costo = 0
        """
        self._idMapArtisti = {}
        artisti = DAO.getAllArtisti()
        for a in artisti:
            self._idMapArtisti[a.ArtistId] = a"""

    def getAllGeneri(self):
        return DAO.getAllGeneri()

    def buildGraph(self, genereId):
        self._grafo.clear()
        # i nodi sono una lista di artisti che hanno pubblicato almeno una canzone del genere selezioanto
        nodi = DAO.getNodi(genereId)
        self._grafo.add_nodes_from(nodi)


        for i in range (0,len(nodi)):
            # posso dimezzare le itearazioni da fare perchè gestitsco già il caso dell'arco al contrario
            for j in range(i, len(nodi)):
                u = nodi[i]
                v = nodi[j]
                # andiamo a cotrollare se esiste almeno un costumer che ha acquistato brani da entrambi gli artisti
                custumers= DAO.checkEdge(u.ArtistId,v.ArtistId, genereId)
                if len(custumers) > 0:
                    peso = u.popolarita + v.popolarita
                    if u.popolarita > v.popolarita:
                         self._grafo.add_edge(u, v, weight=peso)
                    elif u.popolarita < v.popolarita:
                        self._grafo.add_edge(v, u, weight=peso)
                    else:
                        self._grafo.add_edge(u, v, weight=peso)
                        self._grafo.add_edge(v, u, weight=peso)

    def get_artistaInfluente(self):
        nodo = None
        influ = 0
        for n in self._grafo.nodes:
            peso = self._grafo.out_degree(n, weight= "weight") - self._grafo.in_degree(n, weight= "weight")
            if peso > influ:
                influ = peso
                nodo = n

        return (nodo, influ)

    def get_archiMaggiori(self):
        archi = list(self._grafo.edges(data=True))
        archi.sort(key = lambda x: x[2]["weight"], reverse = True)
        maggiori = []
        for i in range(0,5):
            maggiori.append(archi[i])
        return maggiori

    def get_bestPath(self, source):
        self.best_path = []
        self.best_costo = 0
        parziale = [source]
        self._ricorsione(parziale)
        return self.best_path, self.best_costo

    def _ricorsione(self, parziale):
        # controllo ottimalità
        if self.costo(parziale) > self.best_costo:
            self.best_path = copy.deepcopy(parziale)
            self.best_costo = self.costo(parziale)

        # se in parziale è presente solo la source posso aggiungere qualsiasi arco.
        if len(parziale) < 2:
            for n in self._grafo.neighbors(parziale[-1]):
                parziale.append(n)
                self._ricorsione(parziale)
                parziale.pop()
        else:
            for n in self._grafo.neighbors(parziale[-1]):
                if  self._grafo[parziale[-1]][n]["weight"] > self._grafo[parziale[-2]][parziale[-1]]["weight"] :
                    parziale.append(n)
                    self._ricorsione(parziale)
                    parziale.pop()

    def costo(self, parziale):
        costo = 0
        for n in range(0, len(parziale)-1):
            costo = costo + self._grafo[parziale[n]][parziale[n+1]]["weight"]

        return costo


    def getNodi(self):
        return (list(self._grafo.nodes))

    def get_numNodi(self):
        return len(self._grafo.nodes)
    def get_numArchi(self):
        return len(self._grafo.edges)