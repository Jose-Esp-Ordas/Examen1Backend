from producto import db,Producto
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