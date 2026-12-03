# Alcance de las comprobaciones

**Evidencia incluida:** notebook original con ejecución, métricas en prueba, cuatro modelos exportados, Grad-CAM, auditoría técnica/visual no diagnóstica de 20 imágenes, cinco falsos positivos analizados, dos videos de radiografías, PDF y video de defensa.

**Limitación conocida:** 8 imágenes idénticas entre train y val en el split descargado. La independencia por paciente es desconocida. La comparación contra ChestMNIST es exploratoria; su F1 no demuestra desempeño equivalente en hospitales.

**No se afirma:** validación de etiquetas por radiólogos, eficacia clínica, ausencia de fugas por paciente, corrección de los 56 falsos positivos ni repetición de entrenamiento con particiones depuradas.
