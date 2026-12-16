from psycopg2.extras import RealDictCursor

def fetch_all_cust(cust_uuid,conn):

    cursor = None

    try:
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        query = """
           select *  from aidivaa.tbl_cust_master tcm  where cust_uuid = %s
         """

        cursor.execute(query,(cust_uuid,))

        result = cursor.fetchone()


        return result

    finally:
        if cursor:
            cursor.close()
        conn.close()            