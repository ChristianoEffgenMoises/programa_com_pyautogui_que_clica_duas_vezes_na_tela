
import pyautogui
from tkinter import simpledialog
import threading

def ler_input():
    global confirma
    try:
        confirma = simpledialog.askstring("Entrada", "Podemos parar? Digite 2 [ ]")
    except:
        confirma = None

while True:
    confirma = None
    tempo = threading.Thread(target=ler_input)
    tempo.daemon = True
    tempo.start()

    # espera até 5 segundos pela digitação
    tempo.join(5)

    if confirma is None or confirma == "":
        print("⏱ Ninguém digitou nada, continuando o loop...")
        tempo.join(3)
        # Espera 3 segundos para você preparar a tela
        

        # Primeiro clique na posição (500, 400)
        pyautogui.click(x=347, y=212)
        #print("Primeiro clique realizado!")

        # Espera 2 segundos antes do próximo clique
        tempo.join(3)
        # Segundo clique na posição (800, 600)
        pyautogui.click(x=735, y=217)
        #print("Segundo clique realizado!")
        
    else:
        print(f"Você digitou: {confirma}")
        if confirma == "2":
            print("✅ Encerrando loop.")
            break
    












    