import csv
import mysql.connector

query =''
params=[]

with open('sample.csv', 'r', encoding='utf8') as f:
    reader = csv.reader(f)
    columns = next(reader)
    query = f'INSERT INTO table1 ({", ".join(columns)}) VALUES ({", ".join(['%s' for _ in columns ])});'
        
    for row in reader:
        params.append(tuple(row))
        
print(query)
print(params)


cnx = mysql.connector.connect(
    host="localhost",
    user="root",
    db="testdb",
    use_pure=True
)

momo = cnx.cursor()
momo.execute('CREATE TABLE if not exists table1 (id int primary key auto_increment, name varchar(100), age int, city varchar(100))')

momo.executemany(query, params)
cnx.commit()