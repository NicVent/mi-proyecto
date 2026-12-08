def extraer_datos():
    """Simula extraer datos de una fuente."""
    datos = [
        {"producto": "Laptop", "precio": 999, "cantidad": 5},
        {"producto": "Mouse", "precio": 29, "cantidad": 50},
        {"producto": "Teclado", "precio": 79, "cantidad": 30},
    ]
    return datos

def aplicar_descuento(item):
    if item["cantidad"] > 10:
        descuento = (item["precio"] * 10) / 100
        precio_final = item["precio"] - descuento
    else:
        precio_final = item["precio"]
    return precio_final

def calcular_iva(precio, tasa=0.21):
    """Calcula el IVA de un precio."""
    return precio * tasa

def calcular_total(datos, con_iva=True):
    """Calcula el total de ventas, opcionalmente con IVA."""
    total = sum(aplicar_descuento(item) * item["cantidad"] for item in datos)
    if con_iva:
        total += calcular_iva(total)
    return total

if __name__ == "__main__":
    datos = extraer_datos()
    total = calcular_total(datos)
    print(f"Total de ventas (con IVA): {total:,.2f} €")
    