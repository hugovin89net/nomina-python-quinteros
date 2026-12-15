# Actividad Integradora 1 - Programación I
# Autor: Hugo Quinteros
# Rol de Pagos Mensual

print("-" * 46)
print("        ROL DE PAGOS MENSUAL")
print("-" * 46)

# ---------- 1. INGRESO DE DATOS PERSONALES ----------
while True:
    nombre_empleado = input("Nombre del empleado: ").strip()
    if nombre_empleado != "":
        break
    print("Error: el nombre no puede estar vacío.")

while True:
    cedula = input("Número de cédula: ").strip()
    mensaje_error = ""

    # Regla 1: exactamente 10 caracteres y solo números
    if len(cedula) != 10 or not cedula.isdecimal():
        mensaje_error = "Cédula inválida: debe tener exactamente 10 números."
    # Regla 2: provincia entre 01 y 24, o 30 para ecuatorianos en el exterior
    elif not (1 <= int(cedula[0:2]) <= 24 or int(cedula[0:2]) == 30):
        mensaje_error = "Cédula inválida: el código de provincia no existe."
    # Regla 3: el tercer dígito debe ser menor que 6
    elif int(cedula[2]) >= 6:
        mensaje_error = "Cédula inválida: el tercer dígito debe ser menor que 6."
    else:
        # Reglas 4 a 7: dígito verificador
        coeficientes = "212121212"
        suma = 0
        for posicion in range(9):
            producto = int(cedula[posicion]) * int(coeficientes[posicion])
            if producto > 9:
                producto = producto - 9
            suma = suma + producto

        residuo = suma % 10
        if residuo == 0:
            digito_verificador = 0
        else:
            digito_verificador = 10 - residuo

        if digito_verificador != int(cedula[9]):
            mensaje_error = "Cédula inválida: el dígito verificador no coincide."

    if mensaje_error == "":
        break
    print(mensaje_error)

print("Cédula válida.")

while True:
    cargo = input("Cargo: ").strip()
    if cargo != "":
        break
    print("Error: el cargo no puede estar vacío.")

# ---------- 3. INGRESO DE VALORES (se repite hasta que sean válidos) ----------
while True:
    try:
        sueldo_base = float(input("Sueldo base mensual (USD): "))
        if sueldo_base > 0:
            break
        print("Error: el sueldo base debe ser mayor que 0.")
    except ValueError:
        print("Error: escriba solo números (use punto para los decimales).")

while True:
    try:
        horas_extra = int(input("Horas extra trabajadas en el mes (0 a 60): "))
        if 0 <= horas_extra <= 60:
            break
        print("Error: las horas extra deben estar entre 0 y 60.")
    except ValueError:
        print("Error: escriba un número entero.")

while True:
    try:
        bono = float(input("Bono adicional (USD, puede ser 0): "))
        if bono >= 0:
            break
        print("Error: el bono no puede ser negativo.")
         # Mejora (Manuel Arce): porcentaje de cumplimiento de metas del empleado
        cumplimiento = float(input("Porcentaje de cumplimiento de metas (0 a 100): "))
        if cumplimiento < 0 or cumplimiento > 100:
            finalizar("Error: el porcentaje de cumplimiento debe estar entre 0 y 100.")
    except ValueError:
        print("Error: escriba solo números (use punto para los decimales).")


# ---------- 4. CÁLCULOS ----------
valor_hora = sueldo_base / 240
pago_horas_extra = horas_extra * valor_hora * 1.5

# Mejora (Manuel Arce): bono o descuento según el porcentaje de cumplimiento
#   90 a 100 %  -> bono del 20 % del sueldo base
#   60 a 89 %   -> bono del 5 % del sueldo base
#   51 a 59 %   -> sin bono ni descuento
#   0 a 50 %    -> descuento del 5 % del sueldo base
bono_cumplimiento = 0
descuento_cumplimiento = 0
if cumplimiento >= 90:
    bono_cumplimiento = sueldo_base * 0.20
elif cumplimiento >= 60:
    bono_cumplimiento = sueldo_base * 0.05
elif cumplimiento <= 50:
    descuento_cumplimiento = sueldo_base * 0.05
 
total_ingresos = sueldo_base + pago_horas_extra + bono + bono_cumplimiento

#codigo anterior comentado
#total_ingresos = sueldo_base + pago_horas_extra + bono

while True:
    try:
        anticipos = float(input("Anticipos o préstamos a descontar (USD): "))
        if 0 <= anticipos <= total_ingresos:
            break
        print(f"Error: los anticipos deben estar entre 0 y {total_ingresos:.2f}.")
    except ValueError:
        print("Error: escriba solo números (use punto para los decimales).")

aporte_iess = total_ingresos * 0.0945

#cod anterior comentado
#total_descuentos = aporte_iess + anticipos

total_descuentos = aporte_iess + anticipos + descuento_cumplimiento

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
print(f"  {'Bono por cumplimiento':<30} $ {bono_cumplimiento:>10.2f}")
print(f"  {'TOTAL INGRESOS':<30} $ {total_ingresos:>10.2f}")
print("-" * 46)
print("DESCUENTOS")
print(f"  {'Aporte IESS (9,45 %)':<30} $ {aporte_iess:>10.2f}")
print(f"  {'Anticipos o préstamos':<30} $ {anticipos:>10.2f}")
print(f"  {'Descuento por cumplimiento':<30} $ {descuento_cumplimiento:>10.2f}")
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
