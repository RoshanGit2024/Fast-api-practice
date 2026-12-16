import psycopg2
from psycopg2.extras import RealDictCursor

def fetch_all_blogs(conn, page=1, limit=10):

    cursor = None

    try:
        offset = (page - 1) * limit

        cursor = conn.cursor(cursor_factory=RealDictCursor)

        query = """
            SELECT *
            FROM aidivaa.tbl_static_site_blogs
            ORDER BY blog_date DESC
            LIMIT %s OFFSET %s
        """

        cursor.execute(query, (limit, offset))

        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()


conn = psycopg2.connect(
 host = '192.168.30.14',
        database="lyfngo_sit",
        user="lyfngobg1",
        password="lyfNg0_BG!2k25",
        port="5432"
)

try:
    blogs = fetch_all_blogs(conn, page=1, limit=10)

    for blog in blogs:
        print(blog)

finally:
    conn.close()