"""
Calculadora Open Source de Métricas de Marketing Digital
Autor: Kevin Gualotuña
Licencia: MIT
"""

def analizar_campana(inversion_ads, clics, ventas_cerradas, ticket_promedio, costo_producto):
    if inversion_ads <= 0 or clics <= 0:
        return "Error: La inversión y los clics deben ser mayores a cero."

    ingresos_totales = ventas_cerradas * ticket_promedio
    costo_total_productos = ventas_cerradas * costo_producto
    utilidad_neta = ingresos_totales - costo_total_productos - inversion_ads
    
    roas = ingresos_totales / inversion_ads
    cac = inversion_ads / ventas_cerradas if ventas_cerradas > 0 else 0
    tasa_conversion = (ventas_cerradas / clics) * 100

    return {
        "Ingresos Totales ($)": round(ingresos_totales, 2),
        "Utilidad Neta ($)": round(utilidad_neta, 2),
        "ROAS (Retorno por cada $1 invertido)": round(roas, 2),
        "CAC - Costo por Cliente ($)": round(cac, 2),
        "Tasa de Conversión (%)": round(tasa_conversion, 2)
    }

if __name__ == "__main__":
    print("=== Simulador de Rentabilidad de Campaña ===")
    resultado = analizar_campana(
        inversion_ads=150.0,
        clics=1200,
        ventas_cerradas=30,
        ticket_promedio=25.0,
        costo_producto=10.0
    )
    for clave, valor in resultado.items():
        print(f"{clave}: {valor}")
