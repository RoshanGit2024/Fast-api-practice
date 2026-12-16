from psycopg2.extras import RealDictCursor



def fetch_all_blogs(conn,page=1,limit = 5):
    cursor = None

    try:
        if page < 1 or limit < 1:
            raise ValueError(
                "page cannot less than 1"
            )

        offset = (page - 1) * limit

        cursor = conn.cursor(cursor_factory = RealDictCursor)
        query = """
      SELECT 
        blog_id,
        slug,
        image,
        title,
        intro,
        tag,
        blog_date,
        is_feature
      FROM aidivaa.tbl_static_site_blogs
      ORDER BY blog_date DESC
      LIMIT %s OFFSET %s
        """

        cursor.execute(query,(limit,offset))
        blogs = cursor.fetchall()
        return blogs
    except Exception as e:
       print("something went wrong")
       raise


    finally:
        if cursor:
            cursor.close()
        conn.close()    
        print("closing connection")    