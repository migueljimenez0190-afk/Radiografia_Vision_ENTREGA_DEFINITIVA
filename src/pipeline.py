"""Modelos y funciones de inferencia usados en el notebook de investigación."""
from pathlib import Path
import hashlib
import json
import random
import time
import urllib.request

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, Dataset
from torchvision import models, transforms

SEMILLA = 2026
NOMBRES = ['Sin neumonía', 'Patrón compatible con neumonía']
URLS = {
    'pneumoniamnist_64.npz': ('https://zenodo.org/records/10519652/files/pneumoniamnist_64.npz?download=1', '8f4eceb4ccffa70c672198ea285246c6'),
    'pneumoniamnist_224.npz': ('https://zenodo.org/records/10519652/files/pneumoniamnist_224.npz?download=1', 'd6a3c71de1b945ea11211b03746c1fe1'),
    'chestmnist_64.npz': ('https://zenodo.org/records/10519652/files/chestmnist_64.npz?download=1', '9de6cd0b934ebb5b7426cfba5efbae16'),
}


def fijar_semilla(valor=SEMILLA):
    random.seed(valor)
    np.random.seed(valor)
    torch.manual_seed(valor)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(valor)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def descargar(nombre, carpeta='data/raw'):
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    ruta = carpeta / nombre
    url, md5 = URLS[nombre]
    if not ruta.exists() or hashlib.md5(ruta.read_bytes()).hexdigest() != md5:
        temporal = ruta.with_suffix('.part')
        urllib.request.urlretrieve(url, temporal)
        if hashlib.md5(temporal.read_bytes()).hexdigest() != md5:
            temporal.unlink(missing_ok=True)
            raise ValueError('La descarga no coincide con el MD5 oficial')
        temporal.replace(ruta)
    return ruta




class Radiografias(Dataset):
    def __init__(self, imagenes, etiquetas, aumento=False):
        self.imagenes = np.asarray(imagenes, dtype=np.uint8)
        self.etiquetas = np.asarray(etiquetas).reshape(-1).astype(np.int64)
        self.aumento = aumento

    def __len__(self):
        return len(self.etiquetas)

    def __getitem__(self, indice):
        imagen = torch.from_numpy(self.imagenes[indice].copy()).float().unsqueeze(0) / 255.0
        if self.aumento:
            if torch.rand(()) < 0.5:
                imagen = torch.clamp(imagen * (0.90 + 0.20 * torch.rand(())), 0, 1)
        return imagen, torch.tensor(self.etiquetas[indice], dtype=torch.long)


class CNNBase(nn.Module):
    def __init__(self):
        super().__init__()
        self.caracteristicas = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(1)
        )
        self.clasificador = nn.Linear(64, 2)

    def forward(self, x):
        return self.clasificador(self.caracteristicas(x).flatten(1))


class ResNetRadiografias(nn.Module):
    def __init__(self):
        super().__init__()
        self.red = models.resnet18(weights=None)
        self.red.conv1 = nn.Conv2d(1, 64, kernel_size=7, stride=2, padding=3, bias=False)
        self.red.fc = nn.Linear(self.red.fc.in_features, 2)

    def forward(self, x):
        return self.red(x)




def crear_modelo(nombre):
    if nombre == 'cnn_base':
        return CNNBase()
    if nombre == 'resnet18':
        return ResNetRadiografias()
    raise ValueError('Modelo desconocido')


def probabilidades(modelo, imagenes, dispositivo, lote=128):
    modelo.eval()
    valores = []
    with torch.inference_mode():
        for inicio in range(0, len(imagenes), lote):
            x = torch.from_numpy(np.asarray(imagenes[inicio:inicio+lote]).copy()).float().unsqueeze(1).to(dispositivo) / 255.0
            valores.extend(torch.softmax(modelo(x), dim=1)[:, 1].cpu().numpy().tolist())
    return np.asarray(valores)


def entrenar_epoca(modelo, cargador, optimizador, dispositivo, pesos):
    modelo.train()
    total = 0.0
    cuenta = 0
    for x, y in cargador:
        x, y = x.to(dispositivo), y.to(dispositivo)
        optimizador.zero_grad(set_to_none=True)
        salida = modelo(x)
        perdida = nn.functional.cross_entropy(salida, y, weight=pesos)
        perdida.backward()
        optimizador.step()
        total += float(perdida.detach()) * len(y)
        cuenta += len(y)
    return total / max(cuenta, 1)


def inferir_cuadro(modelo, imagen, dispositivo):
    import cv2
    if imagen.ndim == 3:
        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    else:
        gris = imagen
    gris = cv2.resize(gris, (64, 64), interpolation=cv2.INTER_AREA)
    x = torch.from_numpy(gris.copy()).float().to(dispositivo)[None, None] / 255.0
    with torch.inference_mode():
        p = torch.softmax(modelo(x), dim=1).cpu().numpy()[0]
    return float(p[1]), p




def anotar(imagen, p, umbral=0.5, fps=None):
    import cv2
    cuadro = imagen.copy()
    alto, ancho = cuadro.shape[:2]
    etiqueta = 'Patrón compatible' if p >= umbral else 'No identificado'
    texto = f'{etiqueta} | P(neumonia) {p:.1%}'
    cv2.rectangle(cuadro, (0, 0), (ancho, min(95, alto)), (20, 25, 36), -1)
    cv2.putText(cuadro, texto, (12, min(36, alto - 8)), cv2.FONT_HERSHEY_SIMPLEX,
                max(0.45, min(0.80, ancho/900)), (255, 230, 155), 2)
    if fps is not None:
        cv2.putText(cuadro, f'FPS {fps:.1f}', (12, min(74, alto - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (180, 255, 185), 2)
    return cuadro


def cargar_checkpoint(ruta, dispositivo='cpu'):
    datos = torch.load(ruta, map_location='cpu', weights_only=True)
    modelo = crear_modelo(datos['arquitectura'])
    modelo.load_state_dict(datos['estado'])
    return modelo.to(dispositivo).eval(), datos