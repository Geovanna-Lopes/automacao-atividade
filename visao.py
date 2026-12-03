"""Técnicas de localização de elementos na tela."""
import threading
import time

import cv2
import mss
import numpy as np


def capturar(monitor_idx=1):
    """Captura o monitor e devolve imagem BGR, dados do monitor e fator de escala."""
    with mss.mss() as sct:
        if monitor_idx >= len(sct.monitors):
            raise ValueError(f"Monitor {monitor_idx} não encontrado.")
        monitor = sct.monitors[monitor_idx]
        captura = sct.grab(monitor)
        imagem = cv2.cvtColor(np.array(captura), cv2.COLOR_BGRA2BGR)
    fator = imagem.shape[1] / monitor["width"]
    return imagem, monitor, fator


def _centro(monitor, fator, canto, largura, altura):
    x = monitor["left"] + (canto[0] + largura / 2) / fator
    y = monitor["top"] + (canto[1] + altura / 2) / fator
    return int(x), int(y)


def posicao_por_indicacao(tecla="<f8>", parar=None):
    """Espera F8 e devolve a posição atual do mouse."""
    from pynput import keyboard
    from pynput.mouse import Controller

    mouse = Controller()
    pronto = threading.Event()
    escolhida = {}

    def marcar():
        escolhida["xy"] = mouse.position
        pronto.set()

    with keyboard.GlobalHotKeys({tecla: marcar}):
        while not pronto.wait(0.2):
            if parar is not None and parar.is_set():
                return None
    return escolhida["xy"]


def localizar(referencia, limiar=0.85, monitor_idx=1):
    """Procura uma imagem na tela; devolve x, y e similaridade ou None."""
    ref = cv2.imread(referencia)
    if ref is None:
        raise FileNotFoundError(f"Não consegui abrir a referência: {referencia}")
    tela, monitor, fator = capturar(monitor_idx)
    if ref.shape[0] > tela.shape[0] or ref.shape[1] > tela.shape[1]:
        return None
    res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
    _, sim, _, canto = cv2.minMaxLoc(res)
    if sim < limiar:
        return None
    altura, largura = ref.shape[:2]
    x, y = _centro(monitor, fator, canto, largura, altura)
    return x, y, float(sim)


def esperar_e_localizar(referencia, limiar=0.85, timeout=10, intervalo=0.5,
                         parar=None, funcao=None):
    """Repete a busca até encontrar, atingir timeout ou receber parada."""
    if funcao is None:
        funcao = localizar
    inicio = time.monotonic()
    while time.monotonic() - inicio < timeout:
        if parar is not None and parar.is_set():
            return None
        achou = funcao(referencia, limiar)
        if achou is not None:
            return achou
        time.sleep(intervalo)
    return None


def localizar_multiescala(referencia, limiar=0.80, monitor_idx=1,
                          escalas=(0.8, 1.0, 1.2, 1.4)):
    """Procura a referência em vários tamanhos."""
    ref = cv2.imread(referencia)
    if ref is None:
        raise FileNotFoundError(f"Não consegui abrir a referência: {referencia}")
    tela, monitor, fator = capturar(monitor_idx)
    melhor = None
    for escala in escalas:
        redimensionada = cv2.resize(ref, None, fx=escala, fy=escala)
        altura, largura = redimensionada.shape[:2]
        if altura < 8 or largura < 8 or altura > tela.shape[0] or largura > tela.shape[1]:
            continue
        res = cv2.matchTemplate(tela, redimensionada, cv2.TM_CCOEFF_NORMED)
        _, sim, _, canto = cv2.minMaxLoc(res)
        if melhor is None or sim > melhor[0]:
            melhor = (sim, canto, largura, altura)
    if melhor is None or melhor[0] < limiar:
        return None
    sim, canto, largura, altura = melhor
    x, y = _centro(monitor, fator, canto, largura, altura)
    return x, y, float(sim)


def localizar_por_cor(hsv_min, hsv_max, area_minima=500, monitor_idx=1):
    """Acha a maior região dentro de uma faixa HSV; devolve centro e área."""
    tela, monitor, fator = capturar(monitor_idx)
    hsv = cv2.cvtColor(tela, cv2.COLOR_BGR2HSV)
    mascara = cv2.inRange(hsv, np.array(hsv_min), np.array(hsv_max))
    contornos, _ = cv2.findContours(mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contornos:
        return None
    maior = max(contornos, key=cv2.contourArea)
    area = cv2.contourArea(maior)
    if area < area_minima:
        return None
    x, y, largura, altura = cv2.boundingRect(maior)
    cx, cy = _centro(monitor, fator, (x, y), largura, altura)
    return cx, cy, float(area)
