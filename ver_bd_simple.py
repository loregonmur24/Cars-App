# ver_db.py - Versión corregida y simplificada
import sqlite3
import os

print("=" * 60)
print("🔍 VERIFICANDO BASE DE DATOS 'carros.db'")
print("=" * 60)

# 1. Verificar si el archivo existe
if not os.path.exists('carros.db'):
    print("❌ ERROR: El archivo 'carros.db' NO existe")
    print("\nPosibles soluciones:")
    print("1. Ejecuta primero: py app.py")
    print("2. O crea la BD manualmente:")
    print("   py crear_bd.py")
    
    # Preguntar si quiere crear la BD
    respuesta = input("\n¿Quieres crear la base de datos ahora? (s/n): ")
    if respuesta.lower() == 's':
        print("\nCreando base de datos...")
        
        # Conexión simple
        conn = sqlite3.connect('carros.db')
        cursor = conn.cursor()
        
        # Crear tabla
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS marcas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                pais TEXT,
                año_fundacion INTEGER,
                es_lujo BOOLEAN
            )
        ''')
        
        # Datos de ejemplo
        marcas = [
            ('Toyota', 'Japón', 1937, 0),
            ('Mercedes', 'Alemania', 1926, 1),
            ('Ford', 'USA', 1903, 0),
            ('Ferrari', 'Italia', 1939, 1),
            ('Tesla', 'USA', 2003, 1)
        ]
        
        for marca in marcas:
            cursor.execute('''
                INSERT INTO marcas (nombre, pais, año_fundacion, es_lujo)
                VALUES (?, ?, ?, ?)
            ''', marca)
        
        conn.commit()
        conn.close()
        print("✅ Base de datos creada con 5 marcas de ejemplo")
        print("Ahora ejecuta: py app.py")
    else:
        print("Saliendo...")
    
    exit()

# 2. Si el archivo existe, verificar contenido
try:
    conn = sqlite3.connect('carros.db')
    cursor = conn.cursor()
    
    # Ver tablas
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tablas = cursor.fetchall()
    
    if not tablas:
        print("❌ El archivo existe pero NO tiene tablas")
    else:
        print(f"✅ Tablas encontradas: {len(tablas)}")
        for tabla in tablas:
            print(f"   📋 {tabla[0]}")
        
        # Ver datos de marcas
        print("\n" + "=" * 60)
        print("🚗 DATOS EN TABLA 'marcas':")
        print("=" * 60)
        
        cursor.execute("SELECT * FROM marcas;")
        marcas = cursor.fetchall()
        
        if not marcas:
            print("📭 La tabla 'marcas' está vacía")
        else:
            print(f"Total de registros: {len(marcas)}")
            print("\nID  | Nombre           | País        | Año  | Lujo")
            print("-" * 55)
            
            for marca in marcas:
                id_, nombre, pais, año, lujo = marca
                lujo_texto = "✅ Sí" if lujo else "❌ No"
                print(f"{id_:3} | {nombre:15} | {pais:10} | {año:4} | {lujo_texto}")
            
            # Estadísticas
            print("\n" + "=" * 60)
            print("📊 ESTADÍSTICAS:")
            
            cursor.execute("SELECT COUNT(*) FROM marcas WHERE es_lujo = 1")
            lujo = cursor.fetchone()[0]
            print(f"Marcas de lujo: {lujo}/{len(marcas)}")
            
            cursor.execute("SELECT pais, COUNT(*) FROM marcas GROUP BY pais")
            print("Por país:")
            for pais, cantidad in cursor.fetchall():
                print(f"  {pais}: {cantidad}")

except Exception as e:
    print(f"❌ Error al leer la base de datos: {e}")

finally:
    if 'conn' in locals():
        conn.close()

print("=" * 60)
print("✅ Verificación completada")
print("=" * 60)