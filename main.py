import sqlite3 as sql

cars = [
    ('Audi', 52642),
    ('Mercedes', 57127),
    ('Skoda', 9000),
    ('Volvo', 29000),
    ('Bentley', 350000)
]


with sql.connect('cars.db') as con:
    con.row_factory = sql.Row
    cur = con.cursor()

    with open(f"cars_bump.sql", "w") as f:
        for sq in con.iterdump():
            f.write(sq)



# def ava(n):
#     try:З
#         with open(f"image/{n}.jpg", "rb") as f:
#             return f.read()
#     except IOError as e:
#         print(e)
#         return False
#
# def write_ava(name, data):
#     try:
#         with open(name, "wb") as f:
#             return f.write(data)
#     except IOError as e:
#         print(e)
#         return False
#
#     return True
#
# with sql.connect('ava.db') as con:
#     con.row_factory = sql.Row
#     cur = con.cursor()
#
#     cur.executescript(""" CREATE TABLE IF NOT EXISTS users (
#     name TEXT,
#     ava BLOP,
#     score INTEGER
#     );
#     """)
#
#     cur.execute("SELECT ava FROM users LIMIT 1")
    #
    # img = cur.fetchone()['ava']
    #
    # write_ava('out.jpg', img)

    # img = ava(1)
    # if img:
    #     binary = sql.Binary(img)
    #     cur.execute("INSERT INTO users VALUES ('Николай', ?, ?)", (binary, 1))

# con = None
#
# try:
#     con = sql.connect('aaa.db')
#     con.row_factory = sql.Row
#     cur = con.cursor()
#     cur.executescript("""CREATE TABLE IF NOT EXISTS cars (
#     car_id INTEGER PRIMARY KEY AUTOINCREMENT,
#     model TEXT,
#     price INTEGER );
#     CREATE TABLE IF NOT EXISTS cust (name TEXT, tr_in INTEGER, buy INTEGER); BEGIN;""")
#
#     #cur.executemany("INSERT INTO cars VALUES (NULL, ?, ?)", cars)
#     cur.execute("SELECT model, price FROM cars")
#
#     for row in cur.fetchmany(5):
#         print(row['model'], row['price'])
#
#
#     # cur.execute("INSERT INTO cars VALUES (NULL, 'запорожец', 1000)")
#     # trade_in_id = cur.lastrowid
#     # buy_in_id = 2
#     # cur.execute("INSERT INTO cust VALUES ('Фёдор', ?, ?)", (trade_in_id, buy_in_id))
#
#     con.commit()
#
# except sql.Error as e:
#     if con: con.rollback()
#     print('error')
#
# finally:
#     if con: con.close()
# try:
#     con = sql.connect ("carses.db")
#     cur = con.cursor()
#     cur.execute ("""CREATE TABLE IF NOT EXISTS cars (
#     car_id INTEGER PRIMARY KEY AUTOINCREMENT,
#     model TEXT,
#     price INTEGER
#     );
#     BEGIN;
#     """)
#
#     cur.executemany("""INSERT INTO cars VALUES (NULL, ?, ?)""", cars)
#
#     cur.execute("UPDATE cars SET price = price + :price WHERE model LIKE 'B%'", {'price': 100000})
#
#     cur.executescript("""DELETE FROM cars WHERE model LIKE 'A%';
#     UPDATE cars SET price = price + 1000""")
#
#     con.commit()
# except sql.Error as e:
#     if con: con.rollback()
#     print("Ошибка выполнения запроса")
#
# finally:
#     if con: con.close()


# with sql.connect("cars.db") as con:
#     cur = con.cursor()
#     #cur.execute("DROP TABLE IF EXISTS cars")
#     cur.execute("""CREATE TABLE IF NOT EXISTS cars (
#          car_id INTEGER PRIMARY KEY AUTOINCREMENT,
#          model TEXT,
#          price INTEGER
#          )""")
#
#     cur.executescript("""DELETE FROM cars WHERE model LIKE 'A%';
#                       UPDATE cars SET price = price + 1000 """)

# cur.execute("UPDATE cars SET price = :price WHERE model LIKE 'A%'", {'price': 0})

# cur.executemany("INSERT INTO cars VALUES (NULL, ?, ?)", cars)

# cur.execute("INSERT INTO cars VALUES (1, 'Audi', 52642)")
# cur.execute("INSERT INTO cars VALUES (2, 'Mercedes', 57127)")
# cur.execute("INSERT INTO cars VALUES (3, 'Skoda', 9000)")
# cur.execute("INSERT INTO cars VALUES (4, 'Volvo', 29000)")
# cur.execute("INSERT INTO cars VALUES (5, 'Bentley', 350000)")
