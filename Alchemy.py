from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Replace with your MySQL credentials
username = "username_here"
password = quote_plus("Password_here")
host = "localhost"
port = "3306"
database = "IBM_project"

# Create connection string
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# Test connection
try:
    with engine.connect() as conn:
        print("Connection Successful!")
except Exception as e:
    print("Error:", e)
