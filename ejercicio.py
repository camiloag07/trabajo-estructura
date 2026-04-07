import tkinter as tk
import math

# Crear ventana
root = tk.Tk()
root.title("Vector-JS Lab (Python)")
root.geometry("600x650")

# Canvas
canvas = tk.Canvas(root, width=500, height=500, bg="white")
canvas.pack()

# ---------------- FUNCIONES ---------------- #

def draw_axis():
    canvas.delete("all")
    canvas.create_line(250, 0, 250, 500, fill="gray")
    canvas.create_line(0, 250, 500, 250, fill="gray")

def draw_vector(x, y, color):
    canvas.create_line(
        250, 250,
        250 + x * 20,
        250 - y * 20,
        fill=color,
        width=2,
        arrow=tk.LAST
    )

def get_values():
    return (
        float(ax.get()),
        float(ay.get()),
        float(bx.get()),
        float(by.get())
    )

def actualizar():
    draw_axis()
    a_x, a_y, b_x, b_y = get_values()

    draw_vector(a_x, a_y, "blue")
    draw_vector(b_x, b_y, "red")

    producto_y_angulo(a_x, a_y, b_x, b_y)

def sumar():
    actualizar()
    a_x, a_y, b_x, b_y = get_values()

    rx = a_x + b_x
    ry = a_y + b_y

    draw_vector(rx, ry, "green")
    log(f"Suma: ({rx}, {ry})")

def escalar(valor):
    actualizar()
    a_x, a_y, _, _ = get_values()

    n = float(valor)
    rx = a_x * n
    ry = a_y * n

    draw_vector(rx, ry, "purple")
    log(f"Escalar: {n} * A = ({rx}, {ry})")

def distancia():
    a_x, a_y, b_x, b_y = get_values()

    dx = b_x - a_x
    dy = b_y - a_y

    d = math.sqrt(dx**2 + dy**2)
    log(f"Distancia: {round(d, 2)}")

def producto_y_angulo(ax, ay, bx, by):
    dot = ax * bx + ay * by

    magA = math.sqrt(ax**2 + ay**2)
    magB = math.sqrt(bx**2 + by**2)

    if magA == 0 or magB == 0:
        return

    angulo = math.degrees(math.acos(dot / (magA * magB)))

    log(f"Producto Punto: {dot}")
    log(f"Ángulo: {round(angulo,2)}°")

def log(texto):
    consola.insert(tk.END, texto + "\n")
    consola.see(tk.END)

# ---------------- INTERFAZ ---------------- #

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Vector A").grid(row=0, column=0)
ax = tk.Entry(frame, width=5)
ax.insert(0, "3")
ax.grid(row=0, column=1)

ay = tk.Entry(frame, width=5)
ay.insert(0, "2")
ay.grid(row=0, column=2)

tk.Label(frame, text="Vector B").grid(row=1, column=0)
bx = tk.Entry(frame, width=5)
bx.insert(0, "1")
bx.grid(row=1, column=1)

by = tk.Entry(frame, width=5)
by.insert(0, "4")
by.grid(row=1, column=2)

# Botones
tk.Button(root, text="Sumar Vectores", command=sumar).pack(pady=5)
tk.Button(root, text="Calcular Distancia", command=distancia).pack(pady=5)

# Slider
tk.Label(root, text="Escalar Vector A").pack()
slider = tk.Scale(root, from_=1, to=5, orient="horizontal", command=escalar)
slider.pack()

# Consola
consola = tk.Text(root, height=8, bg="black", fg="lime")
consola.pack(fill="x")

# Eventos
for entry in [ax, ay, bx, by]:
    entry.bind("<KeyRelease>", lambda e: actualizar())

# Inicializar
actualizar()

root.mainloop()