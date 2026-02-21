import pymysql

def fetching_from_table(cursor, table_name, column_selector, flag, condition):

    if flag == 'all_rows':
        query = f"SELECT {column_selector} FROM {table_name};"
    else:
        query = f"SELECT {column_selector} FROM {table_name} WHERE {condition};"

    print("Query =", query)
    cursor.execute(query)

    rows = cursor.fetchall()
    print("Total rows fetched =", len(rows))

    for row in rows[:5]:
        print(row)

    return len(rows)


connection = pymysql.connect(
    host='localhost',
    user='root',
    password='db12345',
    database='earthquake_insights'
)

cursor = connection.cursor()

table_name = 'earthquakes'
column_selector = '*'
flag = 'all_rows'
condition = ''

count = fetching_from_table(cursor, table_name, column_selector, flag, condition)
print("Number of records =", count)

cursor.close()
connection.close()
