import os

def get_base_url():

    """
    Checks for an environment variable named ENV and returns
    its' contents - being the base URL for the website.
    """

    env = os.environ.get('ENV', 'prod')

    if env.lower() == 'dev':
        return 'http://mavstore.dev'
    elif env.lower() == 'test':
        return 'http://mavstore.test'
    elif env.lower() == 'prod':
        return 'http://mavstore'
    else:
        raise Exception(f"Unknown environment: '{env}'.")

def get_db_credentials():

    """
    Checks for an environment variable named ENV, DB_USER and DB_PASS
    returns a dict with the DB user, pass, host and port.
    """
    
    env = os.environ.get('ENV', 'prod')
    db_user = os.environ.get('DB_USER')
    db_pass = os.environ.get('DB_PASS')

    if not (db_user and db_pass):
        raise Exception("Environment variables DB_USER and DB_PASS must be set!")
    
    
    if env.lower() == 'dev' or env.lower() == 'test' or env.lower() == 'prod':
        db_host = '127.0.0.1'
        db_port = 3306
    else:
        raise Exception(f"Unknown environment '{env}'")

    db_info = {'db_user': db_user, 'db_pass': db_pass,
               'db_host': db_host, 'db_port': db_port}
    
    return db_info

    