import pyautogui
import time 
# pytautogui.click -> clicar com o mouse
# pyautogui.write -> escrever um texto 
# pyautogui.press -> apertar 1 tecla
# pyautogui.hotkey -> combinacao de teclas
# passo a passo do desafio
# passo 1: entrar no sistema da empresa (link do drive)
# abrir o chrome

pyautogui.PAUSE = 1 

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(2)

# digitar o link do sistema
link = "https://drive.google.com/drive/folders/149xknr9JvrlEnhNWO49zPcw0PW5icxga"
pyautogui.write(link)
# apertar enter e esperar
pyautogui.press("enter")
time.sleep(2)

# apertar enter e esperar

# vamos precisar instalar
# pyautogui -> automacoes
# pandas -> dados
# openpyxl -> trabalhar com dados em excel (.xlsx)
# para instalar: abrir o terminal e rodar no cmd: pip install pyautogui pandas openpyxl
# passo 2: navegar no sistema para encontrar a base de dados
pyautogui.click(x=679, y=377, clicks=2)
time.sleep(2)

# passo 3: exportar a base de dados (baixar o arquivo)
pyautogui.click(x=1817, y=377) # seleciona o arquivo
time.sleep(1) 
pyautogui.click(x=1817, y=377) # clica nos 3 pontos
time.sleep(1)
pyautogui.click(x=1572, y=464) # baixa o arquivo
import pandas

# passo 4: calcular os indicadores (faturamento e quantidade de produtos vendidos)
# abrir a base de dados
caminho = r"C:\Users\Pichau\Downloads\Vendas - Dez.xlsx"
tabela = pandas.read_excel(caminho)
# coletar as informacoes da base de dados
print(tabela)


# somar o faturamento de todos os produtos = somar a coluna de valor final 
faturamento = tabela["Valor Final"].sum()
# somar a quantidade de produtos = somar a coluna de quantidade
quantidade_produtos = tabela["Quantidade"].sum()
print(faturamento)
print(quantidade_produtos)
# passo 5: enviar as informacoes por email
import pyperclip

pyautogui.hotkey("ctrl", "t")
pyautogui.write("https://mail.google.com/mail/")
pyautogui.press("enter")
time.sleep(5)

pyautogui.click(x=103, y=178)
time.sleep(6)
pyautogui.write("seugmail+diretoria@gmail.com")
pyautogui.press("tab")
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)
pyperclip.copy("Relatório do faturamento e da quantidade de produtos vendidos")
pyautogui.hotkey("ctrl", "v")
time.sleep(1)
pyautogui.press("tab")

# corpo do email
texto = f"""
Prezados,

Segue o relatório de vendas de hoje.

Faturamento: R${faturamento:,.2f}
Quantidade de produtos vendidos: R${quantidade_produtos:,.2f}

Qualquer dúvida, estarei à disposição.
Abs,
Gabriel Matos.

"""
pyperclip.copy(texto)
pyautogui.hotkey("ctrl", "v")




#usar o codigo abaixo para saber a posicao do .click

print(pyautogui.position())