from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String (60) , nullable = False)
    precio = db.Column(db.Integer , nullable = False)
    stock = db.Column(db.Integer , nullable = False)
    categoria = db.Column(db.String (20) , nullable = False)

    def __init__(self, nombre, precio, stock, categoria):
        self.nombre = nombre 
        self.precio = precio
        self.stock = stock
        self.categoria = categoria    

    def to_dict(self):
        """Convierte el objeto a diccionario para serialización JSON"""
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock,
            "categoria":self.categoria
        }
    
