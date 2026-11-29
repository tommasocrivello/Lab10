from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._id_map = {}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        # 1. Pulisco il grafo da eventuali esecuzioni precedenti
        self.G.clear()

        # 2. Carico tutte le filiali e le aggiungo come nodi
        self._nodes = DAO.read_all_filiali()
        self._id_map = {f.id: f for f in self._nodes}
        self.G.add_nodes_from(self._nodes)

        # 3. Leggo i collegamenti e aggiungo solo gli archi con importo_medio >= threshold
        self._edges = DAO.read_collegamenti()
        for c in self._edges:
            peso = float(c.importo_medio)
            if peso >= threshold:
                u = self._id_map[c.id_filiale_1]
                v = self._id_map[c.id_filiale_2]
                self.G.add_edge(u, v, weight=peso)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)
        # [(Filiale1, Filiale2, {'weight': 450.50}), (Filiale1, Filiale3, {'weight': 320.00}), ...]