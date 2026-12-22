"calculadora de ganancias"

def Ingresos (a, b):
   ingresos = a * b
   print("Los ingresos son: ", ingresos)
   return ingresos

def Costo_total (a,b):
    costo_total = a*b
    print("El costo total es: ", costo_total)
    return costo_total

def Ganancia (a , b):
    ganancia = a - b
    print("La ganancia es: ", ganancia)
    if ganancia > 0:
        print("Hubo ganancia")
    elif ganancia < 0:
        print("Hubo pérdida")
    else:
        print("No hubo ganancia ni pérdida")
    return ganancia

def Margen (a,b):
    if b == 0:
        print("No es posible la division entre 0")
    else:
        margen = a / b * 100
        print(f"El margen de ganancia es:  {margen: .2f}%")

print("esta es una calculadora de ganancias, presiona 0 para salir.")
while True: 
    name = input("Ingresa el nombre del producto: ")
    if name == "0":
        break
    try:
        costo_unitario = float(input("Ingrese el costo por unidad: "))
        precio_de_venta = float(input("Ingrese el precio de venta: "))
        cantidad_vendida = int(input("Ingrese la cantidad vendida: "))
    except ValueError:
        print("Dato no valido, intenta de nuevo.")
        continue
    
    if costo_unitario < 0 or precio_de_venta < 0 or cantidad_vendida < 0:
        print("No se permiten numeros negativos.")
        continue
    
    print(f"\nResumen de {name}")
    
    ing = Ingresos(precio_de_venta, cantidad_vendida)
    cost = Costo_total(costo_unitario, cantidad_vendida)
    gan = Ganancia(ing, cost)
    Margen(gan, ing)
    