import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.DiGraph()
        self._idMapArtisti = {}
        artisti = DAO.getAllArtisti()
        for a in artisti:
            self._idMapArtisti[a.ArtistId] = a

    def getAllGeneri(self):
        return DAO.getAllGeneri()

    def buildGraph(self, genereId):
        self._grafo.clear()
        # i nodi sono una lista di artisti che hanno pubblicato almeno una canzone del genere selezioanto
        nodi = DAO.getNodi(genereId, self._idMapArtisti)
        self._grafo.add_nodes_from(nodi)

        for u in nodi:
            for v in nodi:
                if u != v:
                    # andiamo a cotrollare se esiste almeno un costumer che ha acquistato brani da entrambi gli artisti
                    custumers= DAO.checkEdge(u.ArtistId,v.ArtistId)
                    if len(custumers) > 0:
                        peso = u.popolarita + v.popolarita
                        if u.popolarita > v.popularita:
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

    def get_numNodi(self):
        return len(self._grafo.nodes)
    def get_numArchi(self):
        return len(self._grafo.edges)