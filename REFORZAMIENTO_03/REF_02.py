"""
Crea un programa que calcule el Índice de Masa Corporal (IMC) de
una persona.
La fórmula es:

IMC: peso(hg)/altura(m)^2
En el mensaje también indicar el nombre de la persona indicando su
IMC también

"""
nombre="Oscar"
peso=70
altura=1.70
IMC=peso/pow(altura,2)
print("{} tiene un IMC de: {}".format(nombre,f'{IMC: .2f}'))
