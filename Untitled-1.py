
def calcular_area_rectangulo():
    print("---Cálculo del Área de un Rectángulo---")
    
    num1 = float(input("Ingresa la base del rectángulo: "))
    num2 = float(input("Ingresa la altura del rectángulo: "))
    
    area = num1 * num2
    
    print(f"El área del rectángulo con base {num1} y altura {num2} es: {area}")

if __name__ == "__main__":
    calcular_area_rectangulo()