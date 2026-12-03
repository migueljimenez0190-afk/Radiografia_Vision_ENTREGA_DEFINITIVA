# MODEL CARD — Radiografía Vision

**Modelo seleccionado:** ResNet18 (pesos incluidos), entrenado desde inicialización aleatoria en PneumoniaMNIST. **Comparador:** CNN base.

**Entrada:** imagen de tórax en escala de grises a 64×64; **salida:** probabilidad de la clase neumonía conforme a las etiquetas del dataset; umbral 0.70.

**Propósito:** experimentación y exposición académica. **No aprobado para diagnóstico, triaje ni decisiones clínicas.**

**Datos:** 4,708/524/624 imágenes de train/val/test, dominio pediátrico. Se observaron 8 hashes compartidos train/val y ninguno compartido con test. Sin identificadores de paciente no se garantiza independencia de sujeto.

**Desempeño en test:** F1 macro 0.8852; sensibilidad 0.9795; precisión positiva 0.8721; AUC 0.9572. Matriz [[178,56],[8,382]].

**Fuera de distribución:** F1 exploratorio 0.6270 sobre 100 imágenes ChestMNIST; las definiciones de etiqueta/población no son equivalentes.

**Limitaciones:** 56 falsos positivos, 8 falsos negativos, 8 duplicados exactos entre train/val, F1=0.5393 bajo oscurecimiento, resolución 64×64, falta de validación clínica e imposibilidad de evaluar desempeño por subgrupos de paciente.

**Interpretabilidad:** Grad-CAM no implica localización ni evidencia médica de enfermedad.

**Uso recomendado:** únicamente demo de clasificación de imágenes públicas con discusión de limitaciones.
