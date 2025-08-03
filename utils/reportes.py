def mostrar_reporte_final(participantes: list):
    # Función que muestra el reporte final de todos los participantes.
    print("\n"+"="*80)
    print("REPORTE DEL PROMEDIO Y CLASIFICACIÓN DE PARTICIPANTES".center(80))
    print("="*80)
    
    print("\n")
    print("-"*80)
     # Encabezados del reporte
    print(f"{'CÓDIGO':<15} | {'NOMBRE COMPLETO':<30} | {'PROMEDIO':<10} | {'CLASIFICACIÓN'}")
    print("-"*80)
    
    # Resumen de las promedios de los participantes
    for p in participantes:
        print(f"{p['codigo']:<15} | {p['nombre']:<30} | {p['promedio']:<10} | {p['clasificacion']}")
        
def mostrar_reporte_estadisticas(analisis: dict):
    # Función que muestra las estadísticas generales del curso.
    mejor_participante = analisis['mejor_participante']
    peor_participante = analisis['peor_participante']
    conteo = analisis['conteo_clasificacion']
    
    print("\n" + "="*80)
    print("REPORTE ESTADÍSTICAS GENERALES".center(80))
    print("="*80)
    
    if mejor_participante:
        print(f"Mejor Promedio: {mejor_participante['nombre']} ({mejor_participante['promedio']})")
        
    if peor_participante:
        print(f"Peor Promedio: {peor_participante['nombre']} ({peor_participante['promedio']})")
        
    print("\n--- Total de participantes por Clasificación ---")
    for clasificacion, total in conteo.items():
        print(f"    - {clasificacion}: {total} participantes(s)")
        
    print("="*80)