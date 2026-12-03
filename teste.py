from visao import capturar

if __name__ == "__main__":
    imagem, monitor, fator = capturar()
    print("Monitor:", monitor)
    print("Tamanho da captura (altura, largura, canais):", imagem.shape)
    print("Fator de escala:", round(fator, 2))
