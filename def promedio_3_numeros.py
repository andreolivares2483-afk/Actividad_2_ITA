def promedio_3_numeros():
    print("calcula el promedio de 3 numeros")
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))
    num3 = float(input("Ingresa el tercer número: "))

    promedio = (num1 + num2 + num3) / 3

    print(f"El promedio de los números {num1}, {num2} y {num3} es: {promedio}")

if __name__ == "__main__":
    promedio_3_numeros()