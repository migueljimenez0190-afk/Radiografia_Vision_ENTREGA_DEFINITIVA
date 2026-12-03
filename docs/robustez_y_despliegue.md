# Robustez y despliegue

## Rendimiento CPU medido en esta ejecución

| Variante | Media (ms) | p95 (ms) |
|---|---:|---:|
| PyTorch | 13.91 | 15.45 |
| TorchScript | 12.73 | 13.82 |

El video original y el anotado tienen 900 cuadros y 75 segundos. Se utilizaron 75 radiografías distintas y se midieron **46.23 FPS** de procesamiento y escritura CPU, 17.44 ms de inferencia media. La reproducción fue configurada a 12 FPS; no confundir FPS del archivo con FPS procesados.

## Robustez (F1 macro)

- Original: 0.8852.
- Oscurecida: 0.5393.
- Contraste bajo: 0.6972.
- Ruido: 0.8474.

**Evaluación externa:** ChestMNIST n=100, F1 exploratorio 0.6270. Ni las etiquetas ni las poblaciones son equivalentes.

## Riesgos de despliegue

Existe solapamiento exacto de 8 imágenes entre entrenamiento y validación (no con prueba). No existen identificadores de paciente para auditar fugas por sujeto. Se recomienda corregir particiones y repetir la selección antes de evaluar aplicaciones fuera del aula. La demo es una secuencia de archivos públicos, no una cámara hospitalaria. No utilizar para diagnóstico.
