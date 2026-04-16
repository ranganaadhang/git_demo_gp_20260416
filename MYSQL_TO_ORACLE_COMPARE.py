from sqlalchemy import create_engine
import pandas as pd
mysql_engine = create_engine('mysql+pymysql://root:password@localhost:3306/etlqalabs_feb_2026')
df_mysql = pd.read_sql("SELECT * FROM employee_processed",mysql_engine)
oracle_engine = create_engine('oracle+oracledb://system:password@localhost:1521/xe')
myOracle_engine = oracle_engine.connect()
df_oracle = pd.read_sql("select * from employee",myOracle_engine)
df_result = pd.merge(df_mysql,df_oracle, left_on='EmpID',right_on='emp_id',how='inner')
print(df_result)