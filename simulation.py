import tkinter as tk
from tkinter import ttk
import maquinaDeEstados
import serial

# Global variables for vehicle counts
vehicles_north = 0
vehicles_south = 0
vehicles_west = 0
vehicles_east = 0
pedestrians = 0

current_state = 0
state_timer = 10
emergencia = False
prioridad0_flag = False
prioridad1_flag = False
prioridad2_flag = False
prioridad3_flag = False
prioridad4_flag = False

#Initialize serial port
ser = serial.Serial('/dev/ttyACM1', 9600)

def set_prioridad0():
    global prioridad0_flag
    prioridad0_flag = True

def set_prioridad1():
    global prioridad1_flag
    prioridad1_flag = True

def set_prioridad2():

def reiniciar_semaforo():
    global current_state, state_timer, emergencia, prioridad0_flag, prioridad1_flag, prioridad2_flag, prioridad3_flag, prioridad4_flag
    current_state = 0
    state_timer = 10
    emergencia = False
    prioridad0_flag = False
    prioridad1_flag = False
    prioridad2_flag = False
    prioridad3_flag = False
    prioridad4_flag = False

def set_emergency():
    global emergencia
    emergencia = True

def run_lights():
    global current_state, state_timer, emergencia, prioridad0_flag, prioridad1_flag, prioridad2_flag, prioridad3_flag, prioridad4_flag
    current_state, state_timer = maquinaDeEstados.get_next_state(current_state, state_timer, prioridad0_flag, prioridad1_flag, prioridad2_flag, prioridad3_flag, prioridad4_flag, emergencia)
    ser.write(f"{current_state}\n".encode())
    print(current_state)
    root.after(1000, run_lights)

def create_slider_block(row, text):
    label = ttk.Label(root, text=text)
    label.grid(row=row, column=0, padx=5, pady=5)
    slider = ttk.Scale(root, from_=0, to=120, orient='horizontal')
    slider.grid(row=row, column=1, padx=5, pady=5, sticky='ew')
    value_label = ttk.Label(root, text="0")
    value_label.grid(row=row, column=2, padx=5, pady=5)
    slider.configure(command=lambda value, label=value_label: update_label(value, label))
    return slider


# Create main window
root = tk.Tk()
root.title("Control de flujo vehicular")
root.geometry("400x300")

# Create and configure grid
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=0)

#Create instructions label
label = ttk.Label(root, text="Indicar prioridad, reinicio, y modo de emergencia")
label.grid(row=0, column=0, columnspan=3, padx=5, pady=5)

prioridad0_button = ttk.Button(root, text="Prioridad para semaforo direccion norte")
prioridad0_button.grid(row=1, column=0, padx=5, pady=5)

prioridad1_button = ttk.Button(root, text="Prioridad para semaforo direccion sur")
prioridad1_button.grid(row=2, column=0, padx=5, pady=5)

prioridad2_button = ttk.Button(root, text="Prioridad para semaforo direccion este")
prioridad2_button.grid(row=3, column=0, padx=5, pady=5)

prioridad3_button = ttk.Button(root, text="Prioridad para semaforo direccion oeste")
prioridad3_button.grid(row=4, column=0, padx=5, pady=5)

prioridad4_button = ttk.Button(root, text="Prioridad para semaforo peatonal")
prioridad4_button.grid(row=5, column=0, padx=5, pady=5)

emergency_button = ttk.Button(root, text="Emergencia", command=set_emergency)
emergency_button.grid(row=6, column=0, padx=5, pady=20)

reset_button = ttk.Button(root, text="Reiniciar", command=reiniciar_semaforo)
reset_button.grid(row=6, column=1, padx=5, pady=20)

cancel_button = ttk.Button(root, text="Salir", command=root.destroy)
cancel_button.grid(row=6, column=2, padx=5, pady=20)

root.after(0, run_lights)

# Start main loop
root.mainloop()
