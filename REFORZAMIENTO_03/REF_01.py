"""
Escribe un programa que convierta cierta cantidad de soles a dólares,
usando un tipo de cambio que se proporciona en el programa.
Estos valores estarán dentro de sus variables respectivamente.
La salida mostrará tres cambios que hagas respectivamente de tres
montos a convertir.

"""
tipo_cambio = 3.56

monto_soles=[150,118,314]
monto_dolares1=monto_soles[0]/tipo_cambio
monto_dolares2=monto_soles[1]/tipo_cambio
monto_dolares3=monto_soles[2]/tipo_cambio
print("monto1: {}".format(f'{monto_dolares1:.2f}'))
print("monto2:  {}".format(f'{monto_dolares2:.2f}'))
print("monto3: {}".format(f'{monto_dolares3:.2f}'))
