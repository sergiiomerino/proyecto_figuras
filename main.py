from lib import circunferencia, cuadrado, rectangulo, triangulo

print("Proyecto Figuras")

# Cuadrado
lado = 4
print(cuadrado.get_identificador())
print(
    f"El área de un {cuadrado.get_identificador()} de lado {lado} es: {cuadrado.get_area(lado)} y el perímetro es {cuadrado.get_perimetro(lado)}"
)

# Rectángulo
base = 4
altura = 2
print(rectangulo.get_identificador())
print(
    f"El área de un {rectangulo.get_identificador()} de base {base} y altura {altura} es: {rectangulo.get_area(base, altura)} y el perímetro es {rectangulo.get_perimetro(base, altura)}"
)

# Triángulo
print(triangulo.get_identificador())
print(
    f"El área de un {triangulo.get_identificador()} de base {base} y altura {altura} es: {triangulo.get_area(base, altura)} y el perímetro es {triangulo.get_perimetro(base, base, base)}"
)

# Circunferencia
radio = 5.0
print(
    f"El área de una circunferencia de radio {radio} es: {circunferencia.get_area(radio)}"
)