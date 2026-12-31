import oracledb
import getpass

# Initialize Oracle Instant Client
oracledb.init_oracle_client(
    lib_dir=r"C:\oracle\instantclient_19_25\instantclient_23_26"
)

# Oracle connection details
username = "hr"
password = getpass.getpass("Enter Oracle password: ")

connection = oracledb.connect(
    user=username,
    password=password,
    dsn="localhost:1521/xe"
)

print("Successfully connected to Oracle 11g!")

connection.close()