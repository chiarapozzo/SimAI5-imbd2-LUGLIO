from database.DB_connect import DBConnect
from model.Movie import Movie


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllGenres():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct genre 
                    from genre 
                           """

        cursor.execute(query)

        for row in cursor:
            results.append(row["genre"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(genre):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct m.id , m.title , m.duration , m.`year` , cast(replace(replace(m.worlwide_gross_income, '$', ''),',', '') as unsigned) as incasso
                    from movie m, genre g 
                    where g.movie_id = m.id 
                    and m.duration is not null
                    and m.worlwide_gross_income is not null 
                    and g.genre = %s
                               """

        cursor.execute(query, (genre,))

        for row in cursor:
            results.append(Movie(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(genre):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select m1.id as id1 , m2.id as id2, m1.incasso as incasso1, m2.incasso as incasso2
                    from(select distinct m.id as id ,  m.duration as duration, m.`year` as year , cast(replace(replace(m.worlwide_gross_income, '$', ''),',', '') as unsigned) as incasso
                    from movie m, genre g 
                    where g.movie_id = m.id 
                    and m.duration is not null
                    and m.worlwide_gross_income is not null 
                    and g.genre = %s ) as m1, 
                    (select distinct m.id as id ,  m.duration as duration, m.`year` as year , cast(replace(replace(m.worlwide_gross_income, '$', ''),',', '') as unsigned) as incasso
                    from movie m, genre g 
                    where g.movie_id = m.id 
                    and m.duration is not null
                    and m.worlwide_gross_income is not null 
                    and g.genre = %s ) as m2
                    where m1.id < m2.id  
                    and ABS(m1.duration-m2.duration ) <= 10
                    group by m1.id , m2.id 
                                   """

        cursor.execute(query, (genre,genre))

        for row in cursor:
            results.append((row["id1"], row["id2"], row["incasso1"], row["incasso2"]))

        cursor.close()
        conn.close()
        return results

