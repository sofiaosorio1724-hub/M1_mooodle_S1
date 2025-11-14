nombre = input("Escribe el nombre del producto ") #esta variable la utilizo para solicitar el nombre y guardar ese mismo.

while True: #este while nos sirve para crear un bluce 
    cantidad = int(input("Escribe la cantidad que necesitas ")) #esta variable la utilizo para solicitar la cantidad y guardar esa mismo.
   
    if cantidad < 0: #pongo esta condicion para que no sean validos los numeros negativos
        print("El valor que ingresaste esr erroneo, por favor digita nuevamente ")
        continue

    precio = float(input("Escribe el precio del producto ")) #esta variable la utilizo para solicitar el precio y guardar ese mismo.
    
    if precio < 0: #pongo esta condicion para que no sean validos los numeros negativos
        print("El valor que ingresaste es erroneo, por favor digita nuevamente ")
        continue
 
    costo_total = cantidad * precio #operacion que se debe hacer para hallar el costo total del producto
    print(f"El nombre del producto es: {nombre}, el precio unitario es: {precio:,.0f}, la cantidad es: {cantidad} y por ende el total a pagar es: {costo_total:,.0f}")
    