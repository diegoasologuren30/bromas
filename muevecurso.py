from pynput.mouse import Controller
import time

mouse = Controller()

time.sleep(5)  # Tiempo para quitar el foco del script

for _ in range(10):
    mouse.move(100, 0)
    time.sleep(0.2)
    mouse.move(-100, 0)
    time.sleep(0.2)
