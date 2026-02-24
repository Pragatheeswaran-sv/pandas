

DB_USER = "postgres"
DB_PASSWORD = "2025"
DB_HOST = "localhost"  
DB_PORT = "5432"       
DB_NAME = "pandas"

SQLALCHEMY_DATABASE_URL = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'