from database import getConnection
import json


def getMovieDetails()->str:
    '''getting all movie from the sqlite3 database '''
    (con,cursor) = getConnection()
    cursor.execute("SELECT m.movie_name,m.genre,mx.multiplex_name,h.hall_name,s.show_date,s.show_time FROM show_schedule s JOIN movie m ON s.movie_id = m.movie_id JOIN hall h ON s.hall_id = h.hall_id JOIN multiplex mx ON h.multiplex_id = mx.multiplex_id ORDER BY mx.multiplex_name,h.hall_name,s.show_time")
    rows=cursor.fetchall()
    cursor.close()
    con.close()
    movie = []
    if not rows:
        return 'No such user found'
    else :
        for row in rows:
            movie.append({
            "movie_name":row[0],
            "genre":row[1],
            "multiplex_name":row[2],
            "hall_name":row[3],
            "show_date":row[4],
            "show_time":row[5]
        })
    return json.dumps(movie)
x = getMovieDetails()
print(x)