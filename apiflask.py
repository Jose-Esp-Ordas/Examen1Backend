#Api flask para una tiendita
from flask import Flask,jsonify,request
from producto import db, Producto
from orden import orden
import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tienda.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)
#Obtener libros
with app.app_context():
    db.create_all()
    p = Producto.query.all()
    if not p :
        productos = [
  { "id": 1, "nombre": "Leche Lala 1L", "precio": 25, "stock": 100, "categoria": "Lácteos" },
  { "id": 2, "nombre": "Pan Bimbo Blanco", "precio": 38, "stock": 80, "categoria": "Panadería" },
  { "id": 3, "nombre": "Huevos San Juan 18 pzas", "precio": 65, "stock": 60, "categoria": "Abarrotes" },
  { "id": 4, "nombre": "Arroz Verde Valle 1kg", "precio": 32, "stock": 90, "categoria": "Granos" },
  { "id": 5, "nombre": "Frijol Negro 1kg", "precio": 45, "stock": 70, "categoria": "Granos" },
  { "id": 6, "nombre": "Aceite Nutrioli 1L", "precio": 58, "stock": 50, "categoria": "Abarrotes" },
  { "id": 7, "nombre": "Azúcar Estándar 1kg", "precio": 29, "stock": 100, "categoria": "Abarrotes" },
  { "id": 8, "nombre": "Sal La Fina 1kg", "precio": 15, "stock": 110, "categoria": "Abarrotes" },
  { "id": 9, "nombre": "Coca Cola 2.5L", "precio": 48, "stock": 75, "categoria": "Bebidas" },
  { "id": 10, "nombre": "Agua Ciel 1.5L", "precio": 20, "stock": 120, "categoria": "Bebidas" },
  { "id": 11, "nombre": "Jugo Jumex Naranja 1L", "precio": 28, "stock": 60, "categoria": "Bebidas" },
  { "id": 12, "nombre": "Manzanas Rojas 1kg", "precio": 55, "stock": 40, "categoria": "Frutas" },
  { "id": 13, "nombre": "Plátano Chiapas 1kg", "precio": 32, "stock": 50, "categoria": "Frutas" },
  { "id": 14, "nombre": "Tomate Saladet 1kg", "precio": 27, "stock": 65, "categoria": "Verduras" },
  { "id": 15, "nombre": "Cebolla Blanca 1kg", "precio": 24, "stock": 55, "categoria": "Verduras" },
  { "id": 16, "nombre": "Papel Higiénico Suavel 12 pzas", "precio": 95, "stock": 30, "categoria": "Higiene" },
  { "id": 17, "nombre": "Shampoo Pantene 750ml", "precio": 85, "stock": 25, "categoria": "Higiene" },
  { "id": 18, "nombre": "Detergente Ariel 1kg", "precio": 70, "stock": 35, "categoria": "Limpieza" },
  { "id": 19, "nombre": "Cloro Cloralex 1L", "precio": 22, "stock": 40, "categoria": "Limpieza" },
  { "id": 20, "nombre": "Croquetas Pedigree 2kg", "precio": 120, "stock": 20, "categoria": "Mascotas" }
]

    #To do cargar datos del Json
    for p in productos:
        nuevo = Producto(
            nombre = p["nombre"] ,
            precio = p["precio"],
            stock = p["stock"],
            categoria = p["categoria"] 
        )
        db.session.add(nuevo)
        db.session.commit()


#Verificar que la API funciona
@app.route('/', methods=['GET'])
def index():
    return "<p>Hola mundo</p>"

#CRUD básicos
# Obtener todos los productos 
@app.get('/productos')
def get_productos():
    categoria  = request.args.get("categoria ")
    precio_min = request.args.get("precio_min")
    precio_max = request.args.get("precio_max")

    query = Producto.query
    if categoria:
        query = query.filter(Producto.categoria.ilike(f"%{categoria}%"))
    productos = query.all()
    
    return jsonify([producto.to_dict() for producto in productos])


# Obtener un producto por ID
@app.get('/productos/<int:id>')
def get_producto(id):
    productos = Producto.query.all()
    productoId = next((p for p in productos if p['id'] == id), None)
    return jsonify(productoId) if productoId else (jsonify({'message': 'Producto no encontrado'}), 404)

# Agregar un producto
@app.post("/productos")
def add_producto():
    data = request.json
    if not data:
        return jsonify({"error": "no json provided"}), 400
    
    required_fields = ["nombre", "precio", "stock", "categoria"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Campo requerido: {field}"}), 400
    
    try:
        precio = int(data.get("precio"))
        stock = int(data.get("stock"))
        if precio <= 0 or stock <= 0:
             return jsonify({"error": "precio y stock deben ser mayores a 0"}), 400
    except: 
        return jsonify({"error": "precio y stock deben ser un entero"}), 400
    
    nuevo = Producto(
        nombre = data.get("nombre") ,
        precio = data.get("precio"),
        stock = data.get("stock"),
        categoria = data.get("categoria") 
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({
        "post": "insertado",
        "producto": {
            "nombre": nuevo.nombre,
            "precio": nuevo.precio,
            "stock": nuevo.stock,
            "categoria": nuevo.categoria
        }
    }), 201

# Agregar una orden
@app.post("/orden")
def add_orden():
    data = request.json
    if not data:
        return jsonify({"error": "no json provided"}), 400
    
    required_fields = ["cliente", "items"]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Campo requerido: {field}"}), 400
    
    try:
        productos = Producto.query.all()
        total = 0
        items_string = ""
        for i in data.get("items"):
            productoId = next((p for p in productos if p[i['producto_id']] == id), None)
            if productoId["stock"] >= i["cantidad"]:
                total += i["cantidad"] * productoId["precio"]
            else:
                return jsonify({"error": "no hay suficiente stock"}), 400
            items_string + productoId["nombre"] + ", cantidad: " + i["cantidad"]
    except: 
        return jsonify({"error": "no existen los productos"}), 400
    

    nueva = orden(
       fecha =  "19-sept",
        cliente = data.get("cliente"),
        items = items_string,
        total = total
    )
    db.session.add(nueva)
    db.session.commit()
    return jsonify({
        "post": "insertado",
        "producto": {
            "fecha": nueva.fecha,
            "cliente": nueva.cliente,
            "items": nueva.items,
            "total": nueva.total
        }
    }), 201

if __name__ == "__main__":
    app.run(debug=True)