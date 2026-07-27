def salario_neto():
    print("cálculo de salario neto")
    salario_bruto = float(input("ingrese su salario bruto: "))
    deducciones = float(input("ingrese el total de deducciones: "))
    impuesto = float(input("ingrese el porcentaje de impuesto: "))

    salario_neto = salario_bruto - deducciones - (salario_bruto * impuesto / 100)
    print(f"Su salario neto es: {salario_neto:.2f}")
if __name__ == "__main__":
    salario_neto()