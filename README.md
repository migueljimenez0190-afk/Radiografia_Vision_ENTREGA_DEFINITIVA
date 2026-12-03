# Radiografía Vision

Proyecto final individual de visión por computadora — Universidad de Guadalajara.

**Autor:** Miguel Ángel Jiménez Jiménez.

## Aplicación
Clasificación educativa de radiografías pediátricas de tórax en dos categorías del dataset PneumoniaMNIST. No es un dispositivo ni un método de diagnóstico clínico.

## Dataset y procedimiento
MedMNIST/PneumoniaMNIST: 4,708 imágenes de entrenamiento, 524 de validación y 624 de prueba (5,856 total). La red se entrena e infiere con imágenes de **64×64 píxeles** y se presentan ejemplos del conjunto oficial **224×224** para facilitar su inspección visual. Se comparan una CNN propia y ResNet18, entrenadas desde cero. La selección del umbral se hace en validación.

**Advertencia de integridad:** la auditoría de hashes de la ejecución encontró **8 imágenes idénticas entre entrenamiento y validación** y cero coincidencias exactas entre entrenamiento y prueba o entre validación y prueba. La selección de arquitectura y umbral podría verse afectada por el solapamiento de validación. Se conserva el entrenamiento original y esta limitación se comunica en `docs/datasheet.md`; no se atribuye a los resultados una validación independiente de paciente.

## Resultados de ejecución

| Indicador | Valor |
|---|---:|
| Modelo seleccionado | ResNet18 |
| Umbral | 0.70 |
| F1 macro en prueba | 0.8852 |
| AUC en prueba | 0.9572 |
| Sensibilidad de la clase neumonía | 0.9795 |
| Matriz de confusión (TN/FP/FN/TP) | 178 / 56 / 8 / 382 |
| Evaluación externa exploratoria, F1 | 0.6270 en 100 imágenes |
| Demo, cuadros procesados | 900 |
| FPS medidos, procesamiento y escritura | 46.23 |
| Latencia PyTorch CPU | 13.91 ms media |
| Latencia TorchScript CPU | 12.73 ms media |

La evaluación con ChestMNIST no es clínicamente equivalente al conjunto original. Con perturbación de oscurecimiento, el F1 se reduce a 0.5393. Estos resultados son limitaciones documentadas, no métricas corregidas artificialmente.

## Estructura

- `notebooks/Radiografia_Vision_Colab.ipynb`: **notebook original ejecutado**, con resultados registrados.
- `models/`: modelos CNN, ResNet18, final y TorchScript.
- `eval/`: métricas, revisión de 20 imágenes, cinco errores, evaluación externa, latencia y robustez.
- `docs/`: defensa, figuras, datasheet, justificación, ética, costos, interpretabilidad y videos.
- `results/`: secuencia pública original y secuencia anotada con predicciones y confianza.
- `src/`: funciones de apoyo para el procesamiento.

## Reproducción

Abrir el notebook en Google Colab y seguir las celdas en orden; descarga datasets oficiales y comprueba MD5, entrena CNN y ResNet18 y exporta los resultados. **Una ejecución desde cero vuelve a entrenar los modelos**; para inspeccionar resultados ya obtenidos se incluyen pesos, videos, tablas y PDF listos para revisar. No se requiere subir imágenes ni videos personales.

## Demostración

`results/radiografias_original.mp4` y `results/radiografias_analizadas.mp4`: secuencia sintética de radiografías descargadas (no una cámara clínica). `docs/videos/defensa_respaldo.mp4`: video explicativo de respaldo. FPS de procesamiento y FPS del video exportado son cantidades distintas.

## Riesgos y uso responsable

No se ha evaluado diagnóstico clínico independiente, separación por paciente, población adulta, hospitales distintos ni desempeño en entornos clínicos. Grad-CAM indica regiones influyentes y no segmenta lesiones. No utilizar para decidir tratamientos ni atender pacientes.

## Fuentes y créditos

MedMNIST v2 (PneumoniaMNIST y ChestMNIST), Zenodo record 10519652; PyTorch, torchvision, scikit-learn, OpenCV, reportlab. Se utilizó asistencia de IA generativa para desarrollar y documentar el proyecto. Datos, cifras y capturas provienen de las ejecuciones registradas, no de pacientes reales incorporados por el alumno.
