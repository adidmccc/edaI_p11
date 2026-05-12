#diseña un algoritmo recursivo que imptima yodos los elementos de un arreglo
#defina el caso base 
#escriba el caso recursivo
#encuentre la ecuacion de concurrencia
#encuentra la complejidad del algoritmo usando la solucion de ecuaciones de recurrencia

def elementosArreglo(array):
    if len(array) == 0:
        return false
    elif len(array) >0:
        return print(f"los elementos del arreglo son: {array}")

        
try: 
    n = int(input("ingresa los elementos de tu arreglo: "))
    array = []
    for i in range(n):
        dato = input(f"ingresa el elemento {i+1}: ")
        array.append(dato)
    if len(array) > 0:
        resultado = elementosArreglo(array)
    else:
        print("error")

except ValueError:
    print("debes ingresar un numero valido")    

