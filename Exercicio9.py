entrada_tipo = input("Digite algo: ")

if type(entrada_tipo) == str:
    print("A entrada é uma string.")
elif type(entrada_tipo) == int:
    print("A entrada é um inteiro.")
elif type(entrada_tipo) == float:
    print("A entrada é um número decimal.")
else:
    print(f"A entrada é do tipo {type(entrada_tipo)}")