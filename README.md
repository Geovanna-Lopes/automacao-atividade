# Automação de Desktop com Python e OpenCV

Projeto da aula prática **“Um robô que enxerga a tela”**. O objetivo é demonstrar automação de desktop com `pynput`, captura de tela com `mss` e reconhecimento de imagem com OpenCV.

## Requisitos
- Python 3.10 ou superior
- VS Code com extensão Python
- Windows recomendado; no Linux, o `pynput` pode falhar em sessões Wayland
- Bloco de Notas aberto para os testes

## Preparar o ambiente (Windows)
No terminal do VS Code, dentro desta pasta:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Selecione o interpretador da pasta `.venv` no VS Code e confirme a instalação:

```powershell
python teste.py
```

O ideal é usar escala de tela em 100% e apenas um monitor. Conceda as permissões necessárias caso o sistema solicite.

## Roteiro dos cenários
Execute os arquivos na ordem:

| Arquivo | Demonstração |
|---|---|
| `01_posicao_fixa.py` | Limitação de coordenadas fixas |
| `02_indicacao.py` | Captura da posição indicada com F8 |
| `03_teclado.py` | Foco da janela e digitação |
| `04_referencia.py` | Recorte manual de referência visual |
| `05_localizar.py` | Template matching e limiar |
| `06_esperar.py` | Busca repetida com timeout |
| `07_multiescala.py` | Reconhecimento em diferentes tamanhos |
| `08_alvo_verde.py` | Janela de teste com botão verde |
| `09_localizar_cor.py` | Detecção de cor em HSV |
| `10_projeto.py` | Projeto final com plano B |

Antes de executar os cenários 05, 06, 07 ou 10, crie `referencia.png` com `python 04_referencia.py`. Selecione um trecho detalhado da barra de título do Bloco de Notas e pressione Enter.

## Projeto final
Com o Bloco de Notas visível e a referência criada:

```powershell
python 10_projeto.py
```

O robô aguarda cinco segundos, tenta localizar o editor por escala única, tenta multiescala e, se necessário, solicita indicação humana com F8. Depois clica, escreve um título e cinco linhas numeradas, usa Ctrl+A e Ctrl+C e salva `resultado.png`.

## Segurança
- **Emergência:** pressione `Esc` no projeto final ou `Ctrl+C` no terminal.
- O script controla mouse e teclado reais. Teste somente em editor de texto.
- Confira o foco antes de digitar: o teclado escreve na janela ativa.
- Não automatize ações irreversíveis nem use dados sensíveis.
- Imagens geradas são locais e não estão versionadas no Git.

## Perguntas de verificação
1. Uma coordenada fixa representa um ponto da tela, não um elemento; resolução e posição da janela podem mudar.
2. O OpenCV reduz a necessidade de indicação manual, mas depende de o alvo estar visível e parecido com a referência.
3. Similaridade 0,95 indica grande semelhança; 0,40 indica pouca semelhança.
4. O centro fica dentro do alvo; o canto superior esquerdo pode estar na borda ou fora da área clicável.
5. O texto é enviado à janela em foco. Para evitar erro, clique no editor correto e aguarde a mudança de foco.

## Estrutura
```text
aula_automacao/
├── visao.py
├── teste.py
├── 01_posicao_fixa.py
├── 02_indicacao.py
├── 03_teclado.py
├── 04_referencia.py
├── 05_localizar.py
├── 06_esperar.py
├── 07_multiescala.py
├── 08_alvo_verde.py
├── 09_localizar_cor.py
├── 10_projeto.py
├── requirements.txt
└── .gitignore
```
