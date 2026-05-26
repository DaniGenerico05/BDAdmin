import sqlite3

conn = sqlite3.connect('veterinaria.db')
cursor = conn.cursor()

print("Conexión a la base de datos establecida.")

#crear tabla clientes
cursor.execute('''create table if not exists clientes (
               id integer primary key autoincrement,
               nombre text not null,
               telefono text
               )
''')
cursor.execute(''' insert into clientes (nombre, telefono) values ("Almejandro", "123456789")
               '''
)
conn.commit()
conn.close()