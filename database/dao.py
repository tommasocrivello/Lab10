from database.DB_connect import DBConnect
from model.collegamento import Collegamento
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                cursor.execute("select * from filiale ")
                result = []
                for row in cursor:
                    result.append(Filiale(*row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_collegamenti():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                query="""SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                                GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                                AVG(importo) AS valore_medio
                       FROM bonifico
                       GROUP BY f1, f2"""
                cursor.execute(query)
                result = []
                for row in cursor:
                    result.append(Collegamento(*row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()