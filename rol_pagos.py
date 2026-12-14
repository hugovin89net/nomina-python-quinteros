# Actividad Integradora 1 - Programación I
# Autor: Hugo Quinteros
# Rol de Pagos Mensual
import sys


def finalizar(mensaje):
    # Muestra un mensaje y espera Enter para que la ventana del ejecutable no se cierre
    print(mensaje)
    input("\nPresione Enter para salir...")
    sys.exit()


print("-" * 46)
print("        ROL DE PAGOS MENSUAL")
print("-" * 46)

# ---------- 1. INGRESO DE DATOS PERSONALES ----------
nombre_empleado = input("Nombre del empleado: ").strip()
if nombre_empleado == "":
    finalizar("Error: el nombre no puede estar vacío.")

cedula = input("Número de cédula: ").strip()

# ---------- 2. VALIDACIÓN DE LA CÉDULA ----------
# Regla 1: se permite el ingreso solo de 10 caracteres y solo números.
if len(cedula) != 10 or not cedula.isdecimal():
    finalizar("Cédula inválida: debe tener exactamente 10 números.")

# Regla 2: se valida que el código de provincia esté entre 01 y 24, o 30 para ecuatorianos en el exterior.
provincia = int(cedula[0:2])
if not (1 <= provincia <= 24 or provincia == 30):
    finalizar("Cédula inválida: el código de provincia no existe.")

# Regla 3: el tercer dígito debe ser menor que 6.
if int(cedula[2]) >= 6:
    finalizar("Cédula inválida: el tercer dígito debe ser menor que 6.")

# Reglas 4 y 5: se multiplican por los coeficientes y se suman.
coeficientes = "212121212"
suma = 0
for posicion in range(9):
    producto = int(cedula[posicion]) * int(coeficientes[posicion])
    if producto > 9:
        producto = producto - 9
    suma = suma + producto

# Regla 6: calculamos el dígito verificador.
residuo = suma % 10
if residuo == 0:
    digito_verificador = 0
else:
    digito_verificador = 10 - residuo

# Regla 7: comparamos con el décimo dígito.
if digito_verificador != int(cedula[9]):
    finalizar("Cédula inválida: el dígito verificador no coincide.")

print("Cédula válida.")

cargo = input("Cargo: ").strip()
if cargo == "":
    finalizar("Error: el cargo no puede estar vacío.")

# ---------- 3. INGRESO DE VALORES (con manejo de errores) ----------
try:
    sueldo_base = float(input("Sueldo base mensual (USD): "))
    if not sueldo_base > 0:
        finalizar("Error: el sueldo base debe ser mayor que 0.")

    horas_extra = int(input("Horas extra trabajadas en el mes (0 a 60): "))
    if horas_extra < 0 or horas_extra > 60:
        finalizar("Error: las horas extra deben estar entre 0 y 60.")

    bono = float(input("Bono adicional (USD, puede ser 0): "))
    if not bono >= 0:
        finalizar("Error: el bono no puede ser negativo.")

    anticipos = float(input("Anticipos o préstamos a descontar (USD): "))
    if not anticipos >= 0:
        finalizar("Error: los anticipos no pueden ser negativos.")
except ValueError:
    finalizar("Error: ingrese solo números. Use punto para los decimales "
              "y un número entero para las horas extra.")

# ---------- 4. CÁLCULOS ----------
valor_hora = sueldo_base / 240
pago_horas_extra = horas_extra * valor_hora * 1.5
total_ingresos = sueldo_base + pago_horas_extra + bono

if anticipos > total_ingresos:
    finalizar("Error: los anticipos no pueden ser mayores que el total de ingresos.")

aporte_iess = total_ingresos * 0.0945
total_descuentos = aporte_iess + anticipos
sueldo_neto = total_ingresos - total_descuentos

# Clasificación según el sueldo neto (redondeado a centavos)
if round(sueldo_neto, 2) < 500:
    rango = "Bajo"
elif round(sueldo_neto, 2) <= 1000:
    rango = "Medio"
else:
    rango = "Alto"

# ---------- 5. RECIBO DE PAGO ----------
print("\n" + "-" * 46)
print("            RECIBO DE PAGO MENSUAL")
print("-" * 46)
print(f"Empleado : {nombre_empleado}")
print(f"Cédula   : {cedula}")
print(f"Cargo    : {cargo}")
print("-" * 46)
print("INGRESOS")
print(f"  {'Sueldo base':<30} $ {sueldo_base:>10.2f}")
print(f"  {f'Horas extra ({horas_extra})':<30} $ {pago_horas_extra:>10.2f}")
print(f"  {'Bono adicional':<30} $ {bono:>10.2f}")
print(f"  {'TOTAL INGRESOS':<30} $ {total_ingresos:>10.2f}")
print("-" * 46)
print("DESCUENTOS")
print(f"  {'Aporte IESS (9,45 %)':<30} $ {aporte_iess:>10.2f}")
print(f"  {'Anticipos o préstamos':<30} $ {anticipos:>10.2f}")
print(f"  {'TOTAL DESCUENTOS':<30} $ {total_descuentos:>10.2f}")
print("=" * 46)
print(f"  {'SUELDO NETO A RECIBIR':<30} $ {sueldo_neto:>10.2f}")
print(f"  Rango salarial: {rango}")

# Mejora: Cálculo referencial de fondo de reserva (8.33%)
fondo_reserva = total_ingresos * 0.0833
print("-" * 46)
print(f" {'Fondo reserva (8.33 %)':<30} $ {fondo_reserva:>10.2f}")
print("=" * 46)
print("=" * 46)

input("\nPresione Enter para salir...")
