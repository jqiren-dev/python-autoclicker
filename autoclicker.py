#!/usr/bin/env nix-shell
#!nix-shell -i python3 -p python3Packages.pynput

import time
import threading
from pynput.mouse import Button, Controller #type:ignore
from pynput.keyboard import Listener, Key #type:ignore

# Configurazione Tasti
TOGGLE_KEY = Key.f8
EXIT_KEY = Key.f9

# 0.001s è il limite per non bloccare CPU e server grafico, garantendo centinaia di CPS
DELAY = 0.005 

clicking = False
mouse = Controller()

def clicker():
    """Gestisce i click continui alla massima velocità sicura in un thread separato."""
    while True:
        if clicking:
            mouse.click(Button.left, 1)
            time.sleep(DELAY)
        else:
            time.sleep(0.05) # Riposa la CPU quando inattivo

def on_press(key):
    """Ascolta i comandi da tastiera."""
    global clicking
    if key == TOGGLE_KEY:
        clicking = not clicking
        print("Autoclicker:", "ATTIVO" if clicking else "INATTIVO")
    elif key == EXIT_KEY:
        print("Chiusura in corso...")
        return False # Interrompe il listener e chiude il programma

# Avvio del thread per permettere l'ascolto simultaneo della tastiera
thread = threading.Thread(target=clicker)
thread.daemon = True
thread.start()

print("=== Autoclicker Veloce NixOS ===")
print("Premi [F8] per Iniziare/Fermare i click.")
print("Premi [F9] per Uscire dal programma.")

with Listener(on_press=on_press) as listener:
    listener.join()