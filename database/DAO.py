from database.DB_connect import DBConnect
from model.arco import Arco
from model.regista import Regista


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllRegisti(anno):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """select d.*
                    from directors d , movies_directors md , movies m 
                    where d.id = md.director_id 
                    and md.movie_id = m.id 
                    and m.`year` = %s
                    order by d.id"""
        cursor.execute(query, (anno,))
        for row in cursor:
            results.append(Regista(**row))
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(anno, idMapR):
        conn = DBConnect.get_connection()
        results = []
        cursor = conn.cursor(dictionary=True)
        query = """with attore_regista as (
                    select d.id as regista, r.actor_id as attore
                    from directors d 
                    join movies_directors md on md.director_id = d.id 
                    join movies m on m.id = md.movie_id 
                    join roles r on r.movie_id = m.id 
                    where m.`year` = %s
                    )
                select a1.regista as id1, a2.regista as id2, count(*) as peso
                from attore_regista a1
                join attore_regista a2 on a1.attore = a2.attore 
                and a1.regista < a2.regista 
                group by a1.regista, a2.regista """
        cursor.execute(query, (anno,))
        for row in cursor:
            results.append(Arco(idMapR[row['id1']], idMapR[row['id2']], row['peso']))
        cursor.close()
        conn.close()
        return results