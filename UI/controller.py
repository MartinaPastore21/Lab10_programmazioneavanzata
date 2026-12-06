import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        threshold = self._view.importo_medio_minimo.value
        try:
            min_value = float(threshold)
        except (ValueError, TypeError):
            self._view.show_alert("Valore numerico non valido per l'importo medio minimo (€).")
            return

        # Costruisce il grafo filtrando i collegamenti con importo medio >= min_value
        self._model.costruisci_grafo(min_value)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text("Numero di Filiali: " + str(self._model.get_num_nodes()))
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text("Numero di Collegamenti: " + str(self._model.get_num_edges()))
        )

        all_edges = self._model.get_all_edges()
        for i, (u, v, attr) in enumerate(all_edges, start=1):
            weight = attr.get("weight") if attr else None
            if weight is None:
                display_weight = "N/A"
            else:
                display_weight = f"€ {weight:.2f}"
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{i}) [{u} -> {v}] -- importo Medio Per Bonifico: {display_weight}")
            )

        self._view.update()