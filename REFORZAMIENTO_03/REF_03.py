"""
Escribe un programa que reciba dos flotantes, luego estos pasarán a
ser convertidos en enteros. Indique si el primero es múltiplo del
segundo. Usar mod para la verificación si el residuo es 0

"""
var_1=12.4
var_2=7.6
var_3=int(var_1)
var_4=int(var_2)
print(var_3)
print(var_4)
if var_3%var_4==0:
    print(var_3%var_4)
    print("el primero es múltiplo del segundo")
else:
    print("El primero no es multiplo del segundo")