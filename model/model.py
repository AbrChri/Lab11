import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.dizionario_tratte = None
        self.stazioni = None
        self.stazioni_valide = None
        self.lista_stazioni_valide = []
        self.archi = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.dizionario_tratte = DAO.get_tratte(year)
        self.stazioni = DAO.get_stazioni()

        self.stazioni_valide = set()
        for a in self.dizionario_tratte.values():
            nodo_1 = a[0]
            nodo_2 = a[1]
            self.stazioni_valide.add(nodo_1)
            self.stazioni_valide.add(nodo_2)


        for s in self.stazioni:
            if s.id in self.stazioni_valide:
                self.lista_stazioni_valide.append(s)
                self.G.add_node(s.id, nome=s.nome)

        for a in self.dizionario_tratte.values():
            self.G.add_edge(a[0], a[1])





    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return self.lista_stazioni_valide

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node.id)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        albero = nx.bfs_tree(self.G, start.id)
        nodi_id = list(albero.nodes())
        nodi_id.remove(start.id)

        risultato = []
        for s in self.lista_stazioni_valide:
            if s.id in nodi_id:
                risultato.append(s)

        return risultato

        visitati = []
        da_visitare = [start.id]

        while len(da_visitare) > 0:
            nodo = da_visitare.pop(0)
            if nodo not in visitati:
                visitati.append(nodo)
                for nodi_vicini in self.G.neighbors(nodo):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(nodi_vicini)

        visitati.remove(start.id)


        #restituisco una lista di classi
        risultato = []
        for s in self.lista_stazioni_valide:
            if s.id in visitati:
                risultato.append(s)

        return risultato