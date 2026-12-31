import os
import oracledb
from dotenv import load_dotenv

load_dotenv()

# Initialize Oracle Instant Client
if oracledb.is_thin_mode():
    oracledb.init_oracle_client(
        lib_dir=r"C:\oracle\instantclient_19_25\instantclient_23_26"
    )

def get_connection():
    return oracledb.connect(
        user=os.getenv("ORACLE_USER"),
        password=os.getenv("ORACLE_PASSWORD"),
        dsn=os.getenv("ORACLE_DSN")
    )