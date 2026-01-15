import pandas as pd
from dotenv import load_dotenv
import os

import pyautogui
import pyperclip


load_dotenv()

login = os.getenv("LOGIN")
senha = os.getenv("SENHA")

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# 1 - abrir o google chrome e acessar o site

pyautogui.PAUSE = 1

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(610, 465)
pyautogui.click(x=293, y=73)
pyautogui.press("backspace")
pyautogui.write(link)
pyautogui.press("enter")

# 2 - Fazer login

pyautogui.click(x=692, y=518)
pyautogui.write(login)
pyautogui.press("tab")
pyautogui.write(senha)
pyautogui.press("tab")
pyautogui.press("enter")

# 3 - importar dados da base

dados = pd.read_csv("produtos.csv", dtype=str)
dados.fillna("")  # substituindo NaN por vazio


# 4 - Cadastrar produtos

for i in dados.index:

    pyautogui.click(x=722, y=367)
    codigo = dados.loc[i, "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = dados.loc[i, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = dados.loc[i, "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = dados.loc[i, "categoria"]
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = dados.loc[i, "preco_unitario"]
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    custo = dados.loc[i, "custo"]
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = dados.loc[i, "obs"]
    if pd.isna(obs):
        pyperclip.copy("Sem observações")
        pyautogui.hotkey("ctrl", "v")
    else:
        pyautogui.write(obs)

    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(2000)
