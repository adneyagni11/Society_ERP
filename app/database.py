from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import urllib

# Define your database connection details
DATABASE_CONFIG = {
    "driver": "ODBC Driver 17 for SQL Server",
    "server": "DESKTOP-F05D41Q\SQLEXPRESS",
    "database": "SocietyDB",
    "trusted_connection": "yes"  # or use UID/PWD if using SQL authentication
}

# Build the connection string safely
connection_string = (
    "mssql+pyodbc:///?odbc_connect=" +
    urllib.parse.quote_plus(
        f"DRIVER={{{DATABASE_CONFIG['driver']}}};"
        f"SERVER={DATABASE_CONFIG['server']};"
        f"DATABASE={DATABASE_CONFIG['database']};"
        f"Trusted_Connection={DATABASE_CONFIG['trusted_connection']};"
    )
)

# Create the engine
engine = create_engine(connection_string)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# ✅ Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
        print(...)
    finally:
        db.close()
