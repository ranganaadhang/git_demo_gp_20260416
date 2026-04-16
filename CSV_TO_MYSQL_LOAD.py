from pymysql import connect
from sqlalchemy import create_engine
import pandas as pd
engine = create_engine('mysql+pymysql://root:password@localhost:3306/etlqalabs_feb_2026')
connection = engine.connect()
query='select * from employee_processed'
df_target = pd.read_sql(query,connection)
df_source = pd.read_csv('C:\\Users\\Dell-pc\\PycharmProjects\\JupyterProject\\emp.csv')
df_result = df_source[~df_source['eno'].isin(df_target['EmpID'])]
df_result
