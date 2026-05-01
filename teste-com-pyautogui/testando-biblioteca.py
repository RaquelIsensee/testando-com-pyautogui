# bibliotecas usadas
import pyautogui
import time
import webbrowser
import pyperclip

# variáveis
site_proway = "https://www.proway.com.br/"
curso_pesquisado = "Fundamentos em Python"

# abre o site direto na url
webbrowser.open(site_proway)

# espera a página carregar
time.sleep(2)

# pesquisar o curso no site
# procura a imagem do campo de busca na tela usando o print salvo nessa pasta
campo_pesquisa = pyautogui.locateOnScreen("teste-com-pyautogui/barra-de-pesquisa.png", confidence=0.8)

if campo_pesquisa:
    # pega o centro da imagem encontrada
    centro_pesquisa = pyautogui.center(campo_pesquisa)

    # clica no campo de busca
    pyautogui.click(centro_pesquisa)

    # escreve o texto
    pyautogui.write(curso_pesquisado, interval=0.03)

    # pressiona Enter
    pyautogui.press("enter")

    # validar que fez a pesquisa
    # espera carregar o resultado da busca
    time.sleep(2)

    # copia os textos visiveis da pagina inteira
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.5)
    pyautogui.hotkey("ctrl", "c")
    time.sleep(1)

    texto_pagina_pesquisada = pyperclip.paste()

    #compara texto pesquisado com o texto que copiamos na pagina
    if curso_pesquisado.lower() in texto_pagina_pesquisada.lower():
        print("Curso foi encontrado na página!")
    else:
        print("Curso não foi encontrado na página.")

else:
    print("Campo de busca não encontrado na tela.")
