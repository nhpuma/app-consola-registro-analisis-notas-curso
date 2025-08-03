# Pesos de las evaluaciones
PESO_ACT1 = 0.25 # 15%
PESO_ACT2 = 0.25 # 20%
PESO_ACT3 = 0.25 # 25%
PESO_EXAMEN_FINAL = 0.40 # 40%

def calcular_promedio_ponderado(notas: tuple) -> float:
    # Función que calcual el promedio ponderado a partir de uan tupla de notas.
    
    act1, act2, act3, exa_final = notas
    promedio = (act1 * PESO_ACT1) + (act2 * PESO_ACT2) + (act3 * PESO_ACT3) + (exa_final * PESO_EXAMEN_FINAL)
    return round(promedio, 2)

def determinar_clasificacion(promedio: float) -> str:
    # Función que determina la clasificación del participante según su promedio.
    if promedio >= 19:
        return "Destacado"
    elif promedio >= 17:
        return "Satisfactorio"
    elif promedio < 15:
        return "Necesita mejorar"
    else:
        return "Regular"
    
def analizar_resultados(participantes: list) -> dict:
    # Función que Analiza la lista de participantes para encontrar el mejor/peor promedio y contar las clasificaciones
    
    if not participantes:
        return {
            "mejor_participante": None,
            "peor_participante": None,
            "conteo_clasificacion": {}
        }
        
    mejor_participante = max(participantes, key=lambda p: p['promedio'])
    peor_participante = min(participantes, key=lambda p: p['promedio'])
    
    conteo = {
        "Destacado": 0,
        "Satisfactorio": 0,
        "Regular": 0,
        "Necesita mejorar": 0
    }
    
    for p in participantes:
        conteo[p['clasificacion']] += 1
            
    return {
        "mejor_participante": mejor_participante,
        "peor_participante": peor_participante,
        "conteo_clasificacion": conteo
    }