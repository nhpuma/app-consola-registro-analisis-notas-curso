from utils import calculos, reportes, validaciones

def main():
    print("************************************************************")
    print("*** Aplicación de Registro y Evaluación de Participantes ***")
    print("***      Curso - Introducción al Machine Learning        ***")
    print("************************************************************")
    
    # 1. Registrar la cantidad total de participantes
    cantidad_participantes = validaciones.solicitar_entero_positivo("Ingrese la cantidad total de participantes a evaluar: ")
    
    participantes = []
    codigos_registrados = set()
    
    # 2. Bucle para ingresar datos de cada participante
    for i in range(cantidad_participantes):
        print(f"\n*** Ingresando datos del Participante Nro. {i+1} ***")
        
        codigo = validaciones.solicitar_codigo_unico("Código del participante: ", codigos_registrados)
        nombre = validaciones.solicitar_nombre_valido("Nombre Completo: ")
        
        print("Ingrese las notas (0-20):")
        nota_act1 = validaciones.solicitar_nota("    - Nota Actividad 1: ")
        nota_act2 = validaciones.solicitar_nota("    - Nota Actividad 2: ")
        nota_act3 = validaciones.solicitar_nota("    - Nota Actividad 3: ")
        nota_final = validaciones.solicitar_nota("    - Nota Examen Final: ")
        
        # Almacenamiento de las notas en una tupla
        notas = (nota_act1, nota_act2, nota_act3, nota_final)
        
        # 3. Calcular el promedio
        promedio = calculos.calcular_promedio_ponderado(notas)
        
        # 4. Determinar la clasificación
        clasificacion = calculos.determinar_clasificacion(promedio)
        
        # Creación de diccionario del participante
        participante_data = {
            "codigo": codigo,
            "nombre": nombre,
            "notas": notas,
            "promedio": promedio,
            "clasificacion": clasificacion
        }
        
        # Añadir a la lista de participantes y al conjunto de códigos
        participantes.append(participante_data)
        codigos_registrados.add(codigo)
        
    # 5. Mostrar el reporte final
    if participantes:
        reportes.mostrar_reporte_final(participantes)
        
        # 6. Análizar y mostrar el reporte con las estadísticas
        analisis = calculos.analizar_resultados(participantes)
        reportes.mostrar_reporte_estadisticas(analisis)
    else:
        print("\nNo se registraron participantes.")
        
    print("\nPrograma finalizado. Saludos!!! - By Nielsen Puma")
    

if __name__ == "__main__":
    main()