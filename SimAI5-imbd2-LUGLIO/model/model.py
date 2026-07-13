import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._nodes = []
        self._idMap = {}
        self._migliore = []

    def getGenre(self):
        return DAO.getAllGenres()

    def buildGraph(self, genre):
        self._graph.clear()
        self._nodes = DAO.getAllNodes(genre)

        for n in self._nodes:
            self._idMap[n.id] = n
        self._graph.add_nodes_from(self._nodes)

        archi = DAO.getAllEdges(genre)
        for id1, id2, incasso1, incasso2 in archi:
            m1 = self._idMap[id1]
            m2 = self._idMap[id2]

            peso = abs(int(incasso1)-int(incasso2))

            if m1.year < m2.year:
                self._graph.add_edge(m1, m2, peso=peso)
            elif m1.year > m2.year:
                self._graph.add_edge(m2, m1, peso=peso)





    def getNumNodes(self):
        return len(self._nodes)
    def getNumEdges(self):
        return len(self._graph.edges)

    def getTop5Film(self):
        # self._graph.degree restituisce tuple (nodo, grado). Ordino in base al grado (x[1])
        top_nodo = sorted(self._graph.out_degree, key=lambda x: x[1], reverse=True)[:5]
        return top_nodo

    #controllo se il grafo è aciclico
    def isDAG(self):
        return nx.is_directed_acyclic_graph(self._graph)

    def getCompConnesse(self):
        comp = list(nx.weakly_connected_components(self._graph))

        largest = max(comp, key=len)
        return len(comp) , largest

    def getFilmById(self, film_id):
        return self._idMap.get(film_id)

    def getCamminoLungo(self, film_start):
        """PUNTO 2.a - cammino semplice più lungo a partire da film_start"""
        self._migliore = []
        self._ricorsioneLungo([film_start], {film_start})
        return self._migliore

    def _ricorsioneLungo(self, parziale, visitati):
        if len(parziale) > len(self._migliore):
            self._migliore = parziale[:]

        ultimo = parziale[-1]
        for succ in self._graph.successors(ultimo):
            if succ not in visitati:
                parziale.append(succ)
                visitati.add(succ)
                self._ricorsioneLungo(parziale, visitati)
                parziale.pop()
                visitati.remove(succ)

    def getCamminoBudget(self, film_start, budget):
        """PUNTO 2.b - cammino semplice più lungo, a partire da film_start,
        con somma dei pesi degli archi <= budget"""
        self._migliore = []
        self._ricorsioneBudget([film_start], {film_start}, 0, budget)
        return self._migliore

    def _ricorsioneBudget(self, parziale, visitati, spesa, budget):
        if len(parziale) > len(self._migliore):
            self._migliore = parziale[:]

        ultimo = parziale[-1]
        for succ in self._graph.successors(ultimo):
            if succ in visitati:
                continue
            peso = self._graph[ultimo][succ]["peso"]
            if spesa + peso <= budget:
                parziale.append(succ)
                visitati.add(succ)
                self._ricorsioneBudget(parziale, visitati, spesa + peso, budget)
                parziale.pop()
                visitati.remove(succ)