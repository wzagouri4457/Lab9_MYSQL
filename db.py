from mysql.connector import pooling

pool = pooling.MySQLConnectionPool(
    pool_name="app_pool",
    pool_size=5,
    host="localhost",
    user="root",
    password="wijdanzagouri2007",
    database="universite_python",
    autocommit=False
)

def get_conn():
    return pool.get_connection()