from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.bonifico import Bonifico
from model.banca import Banca
from model.collegamento import Collegamento


class DAO:

    @staticmethod
    def get_all_filiali():
        """
        Restituisce tutte le filiali
        :return: un dizionario {id_filiale: Filiale}
        """
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""

        cursor.execute(query)

        for row in cursor:
            result[row["id"]] = Filiale(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_bonifici():
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM bonifico"""

        cursor.execute(query)

        for row in cursor:
            result.append(Bonifico(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_banche():
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * FROM banca"""

        cursor.execute(query)

        for row in cursor:
            result.append(Banca(**row))

        cursor.close()
        conn.close()
        return result


    @staticmethod
    def get_all_collegamenti_v1():
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT 
                    id_filiale_origine      AS f1,
                    id_filiale_destinazione AS f2,
                    SUM(importo)            AS importo_totale,
                    COUNT(*)                AS n_bonifici
                FROM bonifico
                GROUP BY id_filiale_origine, id_filiale_destinazione
                """

        cursor.execute(query)

        for row in cursor:
            f1, f2 = sorted([row["f1"], row["f2"]])
            if (f1, f2) in result:
                result[f1, f2].importo_totale += row["importo_totale"]
                result[f1, f2].n_bonifici += row["n_bonifici"]
            else:
                result[f1, f2] = Collegamento(f1, f2, row["importo_totale"], row["n_bonifici"])

        cursor.close()
        conn.close()
        return result.values()


    @staticmethod
    def get_all_collegamenti_v2():
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT
                    LEAST(id_filiale_origine, id_filiale_destinazione)      AS f1,
                    GREATEST(id_filiale_origine, id_filiale_destinazione)   AS f2,
                    SUM(importo)                                            AS importo_totale,
                    COUNT(*)                                                AS n_bonifici
                FROM bonifico
                GROUP BY f1, f2
                """

        cursor.execute(query)

        for row in cursor:
            result.append(Collegamento(**row))

        cursor.close()
        conn.close()
        return result