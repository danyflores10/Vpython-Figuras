from vpython import *
import asyncio
import random


scene = canvas(title="", width=700, height=700, background=color.purple)

# Título 3D
titulo3d = text(text=" Multimedia-2 | VPython ",
                pos=vector(0,5,0),   # posición en el espacio
                depth=0.5,           # profundidad 3D
                height=1,            # altura del texto
                color=color.yellow,
                billboard=False,     # False para que no siempre mire a la cámara
                emissive=True)       # para que brille


# Colores aleatorios

colores = [color.red, color.green, color.blue, color.yellow, color.cyan, color.magenta, color.orange, color.white]

def color_random():
    return random.choice(colores)


# conos verticales 

def crear_conos_vertical(posicion, tamaño, n):
    if n == 0:
        return
    cono = cone(pos=posicion, axis=vector(0, tamaño*2, 0), radius=tamaño, color=color_random())
    crear_conos_vertical(posicion + vector(0, 2*tamaño, 0), tamaño * 0.8, n - 1)

crear_conos_vertical(vector(-5, -2, 0), 1.5, 5)

# Figuras principales

cilindro = cylinder(pos=vector(2, -2, -1), axis=vector(0, 1, 0), radius=0.5, color=color_random())
piramide = pyramid(pos=vector(-2, 2, 1), size=vector(1.5, 1.5, 1.5), color=color_random())


# fondo

particulas = []
for _ in range(100):
    x = random.uniform(-8,8)
    y = random.uniform(-5,5)
    z = random.uniform(-5,5)
    p = sphere(pos=vector(x,y,z), radius=0.05, color=color.white, opacity=0.6)
    particulas.append(p)

async def mover_particulas():
    while True:
        for p in particulas:
            p.pos.y -= 0.05
            if p.pos.y < -6:
                p.pos.y = 6
                p.pos.x = random.uniform(-8,8)
                p.pos.z = random.uniform(-5,5)
        await asyncio.sleep(0.02)


# Movimiento 

async def mover_objeto(objeto, velocidad):
    while True:
        objeto.pos += velocidad * 0.1
        if objeto.pos.x > 3 or objeto.pos.x < -3:
            velocidad.x *= -1
        if objeto.pos.y > 3 or objeto.pos.y < -3:
            velocidad.y *= -1
        await asyncio.sleep(0.05)

# Cambio de color

async def cambiar_color(objeto):
    while True:
        objeto.color = color_random()
        await asyncio.sleep(0.5)

# Función principal

async def main():
    # Movimientos
    task1 = asyncio.create_task(mover_objeto(cilindro, vector(-1,1,0)))
    task2 = asyncio.create_task(mover_objeto(piramide, vector(1,-1,0)))
    # Colores
    task3 = asyncio.create_task(cambiar_color(cilindro))
    task4 = asyncio.create_task(cambiar_color(piramide))
    # Partículas
    task5 = asyncio.create_task(mover_particulas())
    # Cambiar color de todos los conos
    for obj in scene.objects:
        asyncio.create_task(cambiar_color(obj))

    await asyncio.gather(task1, task2, task3, task4, task5)

asyncio.run(main())
