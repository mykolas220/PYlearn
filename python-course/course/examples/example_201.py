# Example for Level 201: Ursina rotating cube
from ursina import *

app = Ursina()

cube = Entity(model='cube', color=color.orange, scale=Vec3(1,1,1))

def update():
    cube.rotation_y += 1

    if held_keys['space']:
        cube.color = color.azure
    else:
        cube.color = color.orange

app.run()
