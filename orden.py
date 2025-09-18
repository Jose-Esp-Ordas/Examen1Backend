from flask_sqlalchemy import SQLAlchemy
from producto import db

class orden(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String (60) , nullable = False)
    cliente = db.Column(db.String (40) , nullable = False)
    items = db.Column(db.String, nullable = False)
    total = db.Column(db.Integer)

    def __init__(self, fecha, cliente, items,total):
        self.fecha= fecha
        self.cliente = cliente
        self.items = items   
        self.total = total
