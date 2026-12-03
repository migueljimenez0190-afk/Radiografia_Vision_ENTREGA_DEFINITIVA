# Datasheet — PneumoniaMNIST

**Origen:** MedMNIST v2, PneumoniaMNIST 64×64 y 224×224, Zenodo 10519652. Imágenes derivadas de radiografías pediátricas de tórax con clases normal/neumonía. Evaluación exploratoria externa: ChestMNIST, etiquetas distintas.

**Tamaños:** train 4,708, validación 524, prueba 624. El notebook descarga y verifica MD5 de los datos.

**Resolución:** red entrenada a 64×64; imágenes de 224×224 para visualizar y construir video, con conversión a 64×64 antes de inferencia. No afirmar que el modelo opere a resolución 224×224.

**Auditoría de particiones:** hashes SHA-256 de bytes crudos muestran **8 imágenes idénticas presentes en train y val; 0 en train y test; 0 en val y test**. Esto puede sesgar el criterio de selección y limita la interpretación de validación. No se modificó el entrenamiento previamente ejecutado. Para un experimento futuro más riguroso habría que eliminar solapamientos antes del ajuste y recalcular comparaciones. Sin IDs de paciente no se puede certificar independencia por paciente.

**Auditoría de 20:** `eval/auditoria20_revisada.csv` registra integridad, coincidencia de etiqueta con fuente y observaciones visuales no diagnósticas; no se reetiqueta clínicamente ni se afirma diagnóstico profesional.

**Sesgos y límites:** dominio pediátrico y baja resolución; no hay sexo/edad individual, centro, equipo ni IDs de paciente para métricas por subgrupo. Los 56 falsos positivos son errores en etiquetas de test, no diagnósticos médicos.
