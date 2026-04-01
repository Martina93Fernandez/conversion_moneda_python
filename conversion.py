#definir el valor actual del euro y dolar con respecto al peso mecano
from unittest import result


tipo_cambio_euro_a_mexn= 23.70 #esto deberia consumir datos de api o base de datos
tipo_cambio_dolar_a_mexn= 20.75 #esto deberia consumir datos de api o base de datos

tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR,USD): ")

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

if tipo_conversion.upper() == "EUR":
    resultado_conversion = monto_a_convertir * tipo_cambio_euro_a_mexn
    print("el resultado de la conversion de EUR a MXN es: ", resultado_conversion)
elif tipo_conversion.upper() == "USD":
    resultado_conversion = monto_a_convertir * tipo_cambio_dolar_a_mexn
    print("el resultado de la conversion de USD a MXN es: ", resultado_conversion)
else:
    print("moneda no soportada, por favor ingrese EUR o USD")  
