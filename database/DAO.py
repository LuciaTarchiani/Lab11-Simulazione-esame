from database.DB_connect import DBConnect
from model.Artista import Artista
from model.genere import Genere


class DAO():

    @staticmethod
    def getAllGeneri():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select *
                    from Genre g  """

        cursor.execute(query)

        for row in cursor:
            result.append(Genere(**row))

        cursor.close()
        conn.close()
        return result


    @staticmethod
    def getAllArtisti():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select ar.ArtistId , ar.Name , sum(il.Quantity ) as popolarita
                    from InvoiceLine il , track t, album al, artist ar
                    where il.TrackId = t.TrackId and t.AlbumId = al.AlbumId and al.ArtistId = ar.ArtistId 
                    group by ar.ArtistId , ar.Name  """

        cursor.execute(query)

        for row in cursor:
            result.append(Artista(**row))

        cursor.close()
        conn.close()
        return result


    @staticmethod
    def getNodi(genereId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        # devo mettere il left join per non perdere i tack che non non sono stati venduti
        # e per cui quindi non esisete una corrispondenza il.TrackId = t.TrackId
        # verrà messo NUll e poi con coalesce associamo lo 0
        query = """select ar.ArtistId, ar.Name, coalesce(sum(il.Quantity),0) as popolarita
                    from Album al, Artist ar, track t
                    left join InvoiceLine il on il.TrackId = t.TrackId
                    where al.ArtistId = ar.ArtistId and t.AlbumId = al.AlbumId
                    and t.GenreId = %s
                    group by ar.ArtistId, ar.Name """

        cursor.execute(query, (genereId, ))

        for row in cursor:
            result.append(Artista(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def checkEdge(uId,vId, genereId):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select i.CustomerId
                    from Invoice i , InvoiceLine il , track t, album al, artist ar
                    where il.InvoiceId =i.InvoiceId and il.TrackId = t.TrackId and t.AlbumId = al.AlbumId and al.ArtistId = ar.ArtistId 
                    and t.GenreId = %s and (ar.ArtistId = %s or ar.ArtistId = %s)
                    group by i.CustomerId
                    having count(distinct ar.ArtistId) > 1 """

        cursor.execute(query, (genereId, uId,vId))

        for row in cursor:
            result.append([row["CustomerId"]])

        cursor.close()
        conn.close()
        return result