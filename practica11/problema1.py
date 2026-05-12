# crear un algoritmo que calcule la suma de los primeros n numeros naturales
#escriba el caso base
#escribe el caso recursivo
#encuentra la ecuacion de concurrencia
#encuentra la complejidad del algoritmo usando la solución de ecuaciones de recurrencia

def SumaNaturales(n):
    if n <= 0: #caso base
        return 0
    elif n == 1:
        return 1
    else:
        return n + SumaNaturales (n - 1)
        

try: 
    n = int(input("ingresa un numero natural: "))
    if n > 0:
        resultado = SumaNaturales(n)
        print(f"la suma de los primeros {n} numeros naturales es {resultado}")
    else:
        print("error")

except ValueError:
    print("debes ingresar un numero valido")    

