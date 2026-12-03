import cv2
from visao import capturar

if __name__ == "__main__":
    ref = cv2.imread("referencia.png")
    if ref is None:
        raise SystemExit("Crie referencia.png primeiro, executando 04_referencia.py.")
    tela, _, _ = capturar()
    if ref.shape[0] > tela.shape[0] or ref.shape[1] > tela.shape[1]:
        raise SystemExit("A referência é maior que a captura da tela.")
    res = cv2.matchTemplate(tela, ref, cv2.TM_CCOEFF_NORMED)
    _, sim, _, canto = cv2.minMaxLoc(res)
    print(f"Similaridade: {sim:.2f}")
    altura, largura = ref.shape[:2]
    cv2.rectangle(tela, canto, (canto[0] + largura, canto[1] + altura), (0, 255, 0), 3)
    cv2.imwrite("achado.png", tela)
    print("Marcação salva em achado.png")
    for limiar in (0.70, 0.80, 0.90, 0.95):
        print(f"Limiar {limiar:.2f}:", "achou" if sim >= limiar else "não achou")
