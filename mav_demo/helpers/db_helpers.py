import pymysql
from mav_demo.helpers.config_helpers import get_db_credentials
from mav_demo.configs.general_configs import GeneralConfig


def read_from_db(sql, params=None):
    """
    This methid is used to establish a connection to the DB
    and read the tables' contents. User by get_order_from_db method.
    """

    db_credentials = get_db_credentials()
    connection = pymysql.connect(
        host=db_credentials["db_host"], port=db_credentials["db_port"],
        user=db_credentials["db_user"], password=db_credentials["db_pass"]
    )
    try:
        cursor = connection.cursor(pymysql.cursors.DictCursor)
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        db_data = cursor.fetchall()
        cursor.close()
    finally:
        connection.close()

    return db_data

def get_order_from_db(order_id):

    schema = GeneralConfig.DATABASE_SCHEMA
    table_prefix = GeneralConfig.DATABASE_TABLE_PREFIX
    sql = f'SELECT * FROM {schema}.{table_prefix}wc_orders WHERE ID = %s'
    db_order = read_from_db(sql, (order_id,))
    
    return db_order