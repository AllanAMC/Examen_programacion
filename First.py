productos = {"Agua": 100, "Pollo": 120, "Refresco": 60, "Jugo": 50, "Manzana": 30,
             "Ensalada": 125, "Sandwitch": 75, "Helado": 110, "Papas": 65, "Pizza": 225}

precios_vendidos = []
productos_vendidos = []

print("-"*65)
print("                              Menu")
print("-"*65)

for producto, precio in productos.items():
    print(f"{producto}: ${precio}")
print()

cantidad = int(input("Ingrese la cantidad de productos que comprara: "))

for _ in range(cantidad):
    seleccion = (input("Ingrese el numbre del producto que desea: ")).lower()
    seleccion = seleccion.capitalize()
    precios_vendidos.append(productos[seleccion])
    productos_vendidos.append(seleccion)
valor_total = sum(precios_vendidos)
print()
print("-"*65)
print("Productos vendidos: ")
print("-"*65)
for product, valor in productos.items():
    for vendido in productos_vendidos:
        if product == vendido:
            print(f"{product} ${valor}")
print()
print(f"Valor total: ${valor_total}")
print("-"*65)
