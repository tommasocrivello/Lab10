from dataclasses import dataclass

@dataclass
class Collegamento:
    id_filiale_1: int
    id_filiale_2: int
    importo_medio: float

    def __hash__(self):
        return hash(self.id_filiale_1)
