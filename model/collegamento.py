from dataclasses import dataclass


@dataclass
class Collegamento:
    f1: int
    f2: int
    importo_totale: float  # somma degli importi dei bonifici tra le due filiali
    n_bonifici: int        # numero complessivo di bonifici tra le due filiali

    def get_importo_medio(self) -> float:
        return float(self.importo_totale / self.n_bonifici) if self.n_bonifici > 0 else 0.0