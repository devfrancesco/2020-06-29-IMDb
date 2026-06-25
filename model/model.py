import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._registi = []
        self._idMapR = {}
        self._bestPath = []

    def getBestPath(self, nodo_partenza, nMax):
        self._bestPath = []
        parziale = [nodo_partenza]
        self._ricorsione(parziale,nMax, 0) # lista, peso_precedente
        return self._bestPath

    def _ricorsione(self, parziale, nMax, ultimo_peso):
        if len(parziale) > len(self._bestPath):
            self._bestPath = list(parziale)
        nodo_corrente = parziale[-1]
        for vicino in self._graph.neighbors(nodo_corrente):
            if vicino not in parziale:
                peso_corrente = self._graph[nodo_corrente][vicino]['weight']
                nuovo_peso = ultimo_peso + peso_corrente
                if nuovo_peso <= nMax:
                    parziale.append(vicino)
                    self._ricorsione(parziale, nMax, nuovo_peso)
                    parziale.pop()

    def buildGraph(self, anno):
        self._graph.clear()
        self._idMapR = {}
        self._registi = DAO.getAllRegisti(anno)
        for r in self._registi:
            self._idMapR[r.id] = r
        self._graph.add_nodes_from(self._registi)
        allEdges = DAO.getAllEdges(anno, self._idMapR)
        for e in allEdges:
            self._graph.add_edge(e.r1, e.r2, weight=e.peso)

    def getGraphDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getRegistaById(self, id_regista):
        return self._idMapR[int(id_regista)]

    def getRegistiInGrafo(self):
        return self._graph.nodes

    def getVicini(self, regista):
        vicini = list(self._graph.neighbors(regista))
        viciniTuples = []
        for v in vicini:
            viciniTuples.append((v, self._graph[regista][v]['weight'])) # nodo, peso
        viciniTuples.sort(key=lambda x: x[1], reverse=True)
        return viciniTuples


