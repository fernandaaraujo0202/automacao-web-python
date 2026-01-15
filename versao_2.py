from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import os
from dotenv import load_dotenv

import pandas as pd
import time


PAUSE = 1


def pause():
    time.sleep(PAUSE)


# lendo login e senha
load_dotenv()
login = os.getenv("LOGIN")
senha = os.getenv("SENHA")

# abrindo chrome
monitor = webdriver.Chrome()
monitor.get("https://dlp.hashtagtreinamentos.com/python/intensivao/login")

# logando pelo nome do elemento
monitor.find_element(By.NAME, "email").send_keys(login)
monitor.find_element(By.NAME, "password").send_keys(senha)
monitor.find_element(By.NAME, "password").send_keys(Keys.ENTER)

# importando dados da base
# 3 - importar dados da base

dados = pd.read_csv("produtos.csv", dtype=str)
dados.fillna("")  # substituindo NaN por vazio

# cadastrando elementos

for i in range(len(dados)):
    codigo = dados.loc[i, "codigo"]
    monitor.find_element(By.NAME, "codigo").send_keys(codigo)
    pause()

    marca = dados.loc[i, "marca"]
    monitor.find_element(By.NAME, "marca").send_keys(marca)
    pause()

    tipo = dados.loc[i, "tipo"]
    monitor.find_element(By.NAME, "tipo").send_keys(tipo)
    pause()

    categoria = dados.loc[i, "categoria"]
    monitor.find_element(By.NAME, "categoria").send_keys(categoria)
    pause()

    preco_unitario = dados.loc[i, "preco_unitario"]
    monitor.find_element(By.NAME, "preco_unitario").send_keys(preco_unitario)
    pause()

    custo = dados.loc[i, "custo"]
    monitor.find_element(By.NAME, "custo").send_keys(custo)
    pause()

    obs = dados.loc[i, "obs"]
    if pd.isna(obs):
        monitor.find_element(By.NAME, "obs").send_keys("Sem observações")
    else:
        monitor.find_element(By.NAME, "obs").send_keys(obs)

    monitor.find_element(By.ID, "pgtpy-botao").send_keys(Keys.ENTER)
    pause()


input("Pressione ENTER para fechar...")
monitor.quit()
