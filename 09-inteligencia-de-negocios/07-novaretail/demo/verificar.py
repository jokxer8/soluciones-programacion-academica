"""Ejecuta la consulta con datos ficticios y comprueba el resultado."""
import csv
import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
with (base / 'ventas.csv').open(encoding='utf-8', newline='') as archivo:
    filas = [
        (int(f['anio']), f['categoria'], int(f['ventas_centavos']), int(f['utilidad_centavos']))
        for f in csv.DictReader(archivo)
    ]
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE ventas(anio INTEGER, categoria TEXT, ventas_centavos INTEGER, utilidad_centavos INTEGER)')
db.executemany('INSERT INTO ventas VALUES (?, ?, ?, ?)', filas)
sql = (base / 'consulta.sql').read_text(encoding='utf-8')
esperado = {
    2025: [('Tecnologia', 150000, 4000), ('Oficina', 60000, 18000), ('Mobiliario', 35000, 7000)],
    2026: [('Tecnologia', 180000, 15000), ('Oficina', 45000, 9000)],
    2024: [],
}

for anio, resultado in esperado.items():
    observado = db.execute(sql, (anio,)).fetchall()
    if observado != resultado:
        raise SystemExit(f'{anio}: esperado {resultado!r}; obtenido {observado!r}')
    print(f'{anio}: {observado}')
print('3 comprobaciones correctas.')
db.close()
