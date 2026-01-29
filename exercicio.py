def soma(a, b):
  return a + b

def sub(a, b):
  return a - b

def mult(a, b):
  return a * b

def div(a, b):
  return a / b

num1 = float(input("Digite o número 1: "))
num2 = float(input("Digite o número 2: "))

print("Soma: ", soma(num1, num2))
print("Subtração: ", sub(num1, num2))
print("Multiplicação: ", mult(num1, num2))
print("Divisão: ", div(num1, num2))