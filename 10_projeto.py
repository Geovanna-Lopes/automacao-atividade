"""Projeto final: localiza o editor, digita um relatório e salva a captura."""
import threading
import time
from datetime import datetime
import cv2
from pynput import keyboard
from pynput.keyboard import Controller, Key
from pynput.mouse import Button, Controller as Mouse
from visao import esperar_e_localizar, localizar_multiescala, posicao_por_indicacao, capturar

def main():
    teclado, mouse = Controller(), Mouse()
    parar = threading.Event()
    ouvinte = keyboard.GlobalHotKeys({"<esc>": parar.set})
    ouvinte.start()
    try:
        print("Deixe o Bloco de Notas visível. Começando em 5 segundos... (Esc para parar)")
        time.sleep(5)
        if parar.is_set():
            return
        posicao = None
        achou = esperar_e_localizar("referencia.png", limiar=0.85, timeout=4, parar=parar)
        metodo = "OpenCV (escala única)"
        if achou is None and not parar.is_set():
            achou = esperar_e_localizar("referencia.png", limiar=0.80, timeout=4,
                                         parar=parar, funcao=localizar_multiescala)
            metodo = "OpenCV (multiescala)"
        if achou is not None:
            posicao = achou[:2]
            print(f"Alvo achado por {metodo}, similaridade {achou[2]:.2f}.")
        elif not parar.is_set():
            print("Não achei pela imagem. Leve o mouse até o editor e aperte F8.")
            posicao = posicao_por_indicacao(parar=parar)
        if posicao is not None and not parar.is_set():
            mouse.position = posicao
            time.sleep(0.5)
            mouse.click(Button.left, 1)
            time.sleep(0.5)
            teclado.type(f"Relatório automático - {datetime.now():%d/%m/%Y %H:%M}")
            teclado.tap(Key.enter)
            for i in range(1, 6):
                if parar.is_set():
                    break
                teclado.type(f"{i}. Linha escrita pelo robô")
                teclado.tap(Key.enter)
                time.sleep(0.4)
            if not parar.is_set():
                with teclado.pressed(Key.ctrl):  # No macOS, substitua por Key.cmd.
                    teclado.tap("a")
                    teclado.tap("c")
                tela, _, _ = capturar()
                cv2.imwrite("resultado.png", tela)
                print("Concluído. Captura salva em resultado.png")
        elif not parar.is_set():
            print("Não foi possível localizar o editor.")
    finally:
        ouvinte.stop()
        print("Fim.")

if __name__ == "__main__":
    main()
