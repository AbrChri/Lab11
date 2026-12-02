from database.DB_connect import DBConnect
from model.stazione import  Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_tratte(anno):
        try:
            cnx = DBConnect.get_connection()

            try:
                cursor = cnx.cursor(dictionary=True)

                query = """select id as idt, id_stazione1 as id1, id_stazione2 as id2
                from tratta
                where anno <= %s
                group by id,id_stazione1, id_stazione2"""

                cursor.execute(query,(anno,))
                result = {}
                for row in cursor:
                    result[row["idt"]] = (row["id1"], row["id2"])

                return result

            finally:
                cursor.close()
        finally:
            cnx.close()


    @staticmethod
    def get_stazioni():
            try:
                cnx = DBConnect.get_connection()

                try:
                    cursor = cnx.cursor(dictionary=True)

                    query = """select id, nome
                    from stazione"""

                    cursor.execute(query)
                    result = []
                    for row in cursor:
                        result.append(Stazione(**row))
                    return result

                finally:
                    cursor.close()
            finally:
                cnx.close()

