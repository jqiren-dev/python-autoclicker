#!/usr/bin/env nix-shell
#!nix-shell -i python3 -p python3Packages.pynput

import threading

DELAY = 0.005


def main():
    from pynput.keyboard import Key, Listener
    from pynput.mouse import Button, Controller

    mouse = Controller()
    state = threading.Condition()
    clicking = False
    stopped = False
    toggle_held = False
    worker_error = None

    def clicker():
        nonlocal worker_error
        try:
            while True:
                with state:
                    state.wait_for(lambda: stopped or clicking)
                    if stopped:
                        return
                    mouse.click(Button.left, 1)
                    state.wait_for(lambda: stopped, timeout=DELAY)
        except Exception as error:
            worker_error = error
            listener.stop()

    def on_press(key):
        nonlocal toggle_held, clicking, stopped
        with state:
            if key == Key.f9:
                stopped = True
                state.notify()
                return False
            if key == Key.f8 and not toggle_held and not stopped:
                toggle_held = True
                clicking = not clicking
                state.notify()
                print("Autoclicker:", "ATTIVO" if clicking else "INATTIVO")

    def on_release(key):
        nonlocal toggle_held
        with state:
            if key == Key.f8:
                toggle_held = False

    print("Premi F8 per avviare o fermare i click, F9 per uscire.")
    worker = threading.Thread(target=clicker)
    with Listener(on_press=on_press, on_release=on_release) as listener:
        worker.start()
        try:
            listener.join()
        finally:
            with state:
                stopped = True
                state.notify()
            worker.join()
    if worker_error is not None:
        raise RuntimeError("Impossibile simulare il click") from worker_error


if __name__ == "__main__":
    main()
