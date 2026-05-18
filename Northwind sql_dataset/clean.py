import pandas as pd
import mysql.connector as mysql

from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("mysql+mysqlconnector://root:muneeb%4011233@127.0.0.1/northwind")

    # Fetch data from the database    query = "SELECT * FROM customers"
# df = pd.read_sql("select * from customers", con=db)
# print(df)

# print(df.isnull().sum())
# print(df.duplicated().sum())
# ====================================================================
# df1 = pd.read_sql("select * from employees", con=db)
# print(df1.to_string())
# print(df1.isnull().sum())
# print(df1.duplicated().sum())
# print(df1.info())
# ====================================================================
# def inventory_transactions():
#     df2 = pd.read_sql("select * from inventory_transactions", con=db)
#     df2.drop(columns=['purchase_order_id',"customer_order_id"], inplace=True)
#     print(df2.isnull().sum())
#     print(df2.duplicated().sum())
#     print(df2.to_string())
#     df2 = pd.DataFrame.to_sql(df2, name="inventory_transactions", con=db, if_exists="replace", index=False)
# inventory_transactions()
# ====================================================================
# df2 = pd.read_sql("SELECT * FROM orders", con=engine)
# print(df2.head())
# 
# print(df2.isnull().sum())
# df2["paid_date"] = df2["paid_date"].fillna(df2["shipped_date"].mode()[0], inplace=True)
# print(df2.isnull().sum())
# df2 = pd.DataFrame.to_sql(df2, name="orders", con=engine, if_exists="replace", index=False)
# ====================================================================
# df3 = pd.read_sql("SELECT * FROM order_details", con=engine)
# print(df3.info())
# print(df3.isnull().sum())
# print(df3.duplicated().sum())
# ====================================================================
# df4 = pd.read_sql("SELECT * FROM purchase_order_details", con=engine)
# print(df4.info())
# print(df4.isnull().sum())
# ====================================================================
df5 = pd.read_sql("SELECT * FROM products", con=engine)
print(df5.info())
print(df5.isnull().sum())