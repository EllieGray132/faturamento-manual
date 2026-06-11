import customtkinter as ctk
import pandas as pd
import pyautogui
import pyperclip
import time
from tkinter import filedialog
import threading
import re

ctk.set_appearance_mode("dark")

pyautogui.PAUSE = 0.3
pyautogui.FAILSAFE = True

arquivo_excel = None


def log(msg):
    terminal.insert("end", msg + "\n")
    terminal.see("end")


def selecionar_excel():
    global arquivo_excel
    arquivo_excel = filedialog.askopenfilename(
        filetypes=[("Excel Files", "*.xlsx")]
    )
    label_arquivo.configure(text=arquivo_excel)


# =============================
# ESPERA INTELIGENTE
# =============================

def esperar(segundos):
    time.sleep(segundos)


# =============================
# FORMATAR DATA
# =============================

def formatar_data(valor):

    if pd.isna(valor):
        return ""

    valor = str(valor)
    numeros = re.sub(r"\D", "", valor)

    if len(numeros) == 8:
        dia = numeros[0:2]
        mes = numeros[2:4]
        ano = numeros[4:8]
        return f"{dia}/{mes}/{ano}"

    return valor


def iniciar_robo():

    log("Lendo arquivo Excel...")

    df = pd.read_excel(arquivo_excel, dtype=str)

    for index, row in df.iterrows():

        pedido = str(row[0])
        nota = str(row[1])

        if nota == "0":
            log(f"Linha {index+1} pulada (NF = 0)")
            continue

        serie = "03"
        chave = str(row[3])
        data_formatada = formatar_data(row[4])

        log(f"Processando pedido {pedido}")

        # =============================
        # PESQUISAR PEDIDO
        # =============================

        pyautogui.click(527,407)
        esperar(1)

        pyautogui.hotkey("ctrl","a")
        pyautogui.press("delete")

        pyperclip.copy(pedido)
        pyautogui.hotkey("ctrl","v")
        pyautogui.press("enter")

        esperar(2)

        # =============================
        # RESETAR SELEÇÃO DA TABELA
        # =============================

        pyautogui.click(300,300)  # clicar fora da tabela
        esperar(0.5)

        # =============================
        # CLICAR NA LINHA
        # =============================

        pyautogui.click(792,441)

        esperar(2)

        # =============================
        # BOTÃO FATURAR
        # =============================

        pyautogui.click(500,294)

        esperar(2)

        # =============================
        # BOTÃO DIGITAR
        # =============================

        pyautogui.click(511,364)

        esperar(1)

        # =============================
        # SÉRIE
        # =============================

        pyautogui.click(738,476)

        pyautogui.hotkey("ctrl","a")
        pyautogui.press("delete")

        pyperclip.copy(serie)
        pyautogui.hotkey("ctrl","v")

        # =============================
        # NOTA FISCAL
        # =============================

        pyautogui.click(1047,407)

        pyautogui.hotkey("ctrl","a")
        pyautogui.press("delete")

        pyperclip.copy(nota)
        pyautogui.hotkey("ctrl","v")

        # =============================
        # DATA EMISSÃO
        # =============================

        pyautogui.click(756,528)

        pyautogui.hotkey("ctrl","a")
        pyautogui.press("delete")

        pyautogui.write(data_formatada)

        # =============================
        # CHAVE DE ACESSO
        # =============================

        pyautogui.click(1076,466)

        pyautogui.hotkey("ctrl","a")
        pyautogui.press("delete")

        pyperclip.copy(chave)
        pyautogui.hotkey("ctrl","v")

        esperar(1)

        # =============================
        # SALVAR
        # =============================

        pyautogui.click(1147,907)

        log(f"Pedido {pedido} faturado com sucesso")

        esperar(2)

        # =============================
        # BOTÃO FECHAR
        # =============================

        pyautogui.click(1308,842)

        esperar(1)


    log("Automação finalizada")


def iniciar_thread():
    threading.Thread(target=iniciar_robo).start()


# =============================
# INTERFACE
# =============================

app = ctk.CTk()

app.title("Robô Faturamento NF")
app.geometry("600x520")

titulo = ctk.CTkLabel(app,text="Robô Faturamento NF",font=("Arial",26))
titulo.pack(pady=20)

btn_excel = ctk.CTkButton(app,text="Selecionar Excel",command=selecionar_excel)
btn_excel.pack(pady=10)

label_arquivo = ctk.CTkLabel(app,text="Nenhum arquivo selecionado")
label_arquivo.pack()

btn_start = ctk.CTkButton(app,text="Iniciar Automação",command=iniciar_thread)
btn_start.pack(pady=20)

terminal = ctk.CTkTextbox(app,width=520,height=280)
terminal.pack(pady=20)

app.mainloop()