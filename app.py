from flask import Flask, jsonify, render_template
from flask_mysqldb import MySQL

app = Flask(__name__)


mysql = MySQL(app)

#conexion a la bd tienda_bd en mysql
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'tienda_bd'

@app.route('/testdb')
def test():
    cursor = mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    return "conexion exitosa !!!"

#ENDPOINT RAIZ o INICIO
@app.route('/')
def inicio():
    return render_template("index.html")

#ENDPOINT: GET/productos
@app.route('/productos', methods=['GET'])

def listar_Productos():
    cursor = mysql.connection.cursor()
    sql =   '''
            SELECT *
            FROM producto
            '''
    cursor.execute(sql)
    datos = cursor.fetchall()
    if datos is None:
        return jsonify({'error': 'Producto no encontrado'}), 404
    
    productos = []
    for fila in datos:
        productos.append(
            {
                'id': fila[0],
                'nombre': fila[1],
                'precio': float(fila[2]),
                'stock': fila[3],
                'categoria_id': fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)


#ENDPOINT GET/categorias
@app.route('/categorias', methods=['GET'])

def listar_categorias():
    cursor = mysql.connection.cursor()
    sql = 'SELECT * FROM categoria'
    cursor.execute(sql)
    datos = cursor.fetchall()

    if datos is None:
        msg = {
            "mensaje": "No se encontraron categorias"
        }
        return jsonify(msg)
    
    categorias = []
    for fila in datos:
        categorias.append(
            {
                'id': fila[0],
                'nombre': fila[1]
            }
        )
    cursor.close()
    return jsonify(categorias)

#ENDPOINT GET/productos/<id>
@app.route('/productos/<int:id>', methods=['GET'])

def producto_id(id):
    cursor = mysql.connection.cursor()
    sql = '''SELECT * 
             FROM producto 
             WHERE id_producto = %s '''
    cursor.execute(sql, (id,))
    datos = cursor.fetchone()

    if datos is None:
        return jsonify({'error': 'Producto no encontrado'}), 404
    
    productos = []
    productos.append(
        {
            'id': datos[0],
            'nombre': datos[1],
            'precio': float(datos[2]),
            'stock': datos[3],
            'categoria_id': datos[4]
        }
    )
    cursor.close()
    return jsonify(productos)

#TAREA
#ENDPOINT GET/categorias/<id>
@app.route('/categorias/<int:id>', methods=['GET'])

def categoria_id(id):
    cursor = mysql.connection.cursor()
    sql = '''
            SELECT *
            FROM categoria
            WHERE id_categoria = %s   '''
    
    cursor.execute(sql, (id,))
    datos = cursor.fetchone()

    if datos is None:
        return jsonify({'error': 'Categoria no encontrada'}), 404
    categorias = []
    categorias.append(
        {
            'id': datos[0],
            'nombre': datos[1]
        }
    )
    cursor.close()
    return jsonify(categorias)


#ENDPOINT GET/productos/categorias
@app.route('/productos_categorias', methods=['GET'])

def listar_productos_categorias():
    cursor = mysql.connection.cursor()
    sql = '''
            SELECT p.id_producto, p.nombre, p.precio, p.stock, c.nombre AS categoria
            FROM producto p
            JOIN categoria c ON p.id_categoria = c.id_categoria
            '''
    cursor.execute(sql)
    datos = cursor.fetchall()
    if datos is None:
        return jsonify({'error': 'No se encontraron productos con categorías'}), 404

    productos = []
    for fila in datos:
        productos.append(
            {
                'id': fila[0],
                'nombre': fila[1],
                'precio': float(fila[2]),
                'stock': fila[3],
                'categoria': fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

#ENDPOINT GET/productos/categorias/<id>
@app.route('/productos/categoria/<int:id>', methods=['GET'])

def productos_por_categoria(id):
    cursor = mysql.connection.cursor()
    sql = '''
            SELECT p.*, c.nombre AS categoria
            FROM producto p
            JOIN categoria c ON p.id_categoria = c.id_categoria
            WHERE c.id_categoria = %s
            '''
    cursor.execute(sql, (id,))
    datos = cursor.fetchall()
    if datos is None:
        return jsonify({'error': 'No se encontraron productos para la categoría especificada'}), 404

    productos = []
    for fila in datos:
        productos.append(
            {
                'id': fila[0],
                'nombre': fila[1],
                'precio': float(fila[2]),
                'stock': fila[3],
                'categoria': fila[5]
            }
        )
    cursor.close()
    return jsonify(productos)

# Implementar endpoints TAREA :implementacion de endpoints
# ENDPOINT GET/producto_mas_caro
@app.route('/producto_mas_caro', methods =['GET'])
def producto_mas_caro():
    cursor=mysql.connection.cursor()
    sql ='''
            SELECT *
            FROM producto
            WHERE precio = (SELECT MAX(precio) FROM producto)
        '''
    cursor.execute(sql)
    datos = cursor.fetchone()
    if datos is None:
        return jsonify({'error': 'No se encontraron productos'}), 404  
    producto =[] 
    producto.append(
        {
        'id': datos[0],
        'nombre': datos[1],
        'precio': float(datos[2]),
        'stock': datos[3],
        'categoria_id': datos[4]
        }
    )
    cursor.close()
    return jsonify(producto)

#ENDPOINT GET/productos_poco_stock
@app.route('/productos_poco_stock', methods =['GET'])
def producto_poco_stock():
    cursor=mysql.connection.cursor()
    sql ='''
            SELECT *
            FROM producto
            WHERE stock < 10
        '''
    cursor.execute(sql)
    datos = cursor.fetchall()
    if datos is None:
        return jsonify({'error': 'No se encontraron productos con poco stock'}), 404  
    productos =[] 
    for fila in datos:
        productos.append(
            {
            'id': fila[0],
            'nombre': fila[1],
            'precio': float(fila[2]),
            'stock': fila[3],
            'categoria_id': fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

#ENDPOINT GET/cantidad_productos_categoria
@app.route('/cantidad_productos_categoria', methods =['GET'])

def cantidad_productos_categoria():
    cursor = mysql.connection.cursor()
    sql = """
            SELECT c.id_categoria, c.nombre, COUNT(c.id_categoria) as nro_productos
            FROM categoria c
            JOIN producto p ON p.id_categoria= c.id_categoria
            GROUP BY c.id_categoria
            """
    cursor.execute(sql)
    datos = cursor.fetchall()

    categorias = []
    for fila in datos:
        categorias.append(
            {
                'id_cat': fila[0],
                'nombre_categoria': fila[1],
                'nro_Productos': fila[2]
            }
        )
    cursor.close()
    return jsonify(categorias)


if __name__ == '__main__':
    app.run(debug=True)
