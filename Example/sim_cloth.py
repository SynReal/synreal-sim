
import os
import sys
#sys.path.append("../build/lib/Debug")
sys.path.append("../build/lib/RelWithDebInfo")


import numpy as np
import style3dsim as sim


def log_callback(file_name: str, func_name: str, line: int, level: sim.LogLevel, message: str):
	if level == sim.LogLevel.INFO:
		print("[info]: ", message)
	elif level == sim.LogLevel.ERROR:
		print("[error]: ", message)
	elif level == sim.LogLevel.WARNING:
		print("[warning]: ", message)
	elif level == sim.LogLevel.DEBUG:
		print("[debug]: ", message)

def stage_callback(stage: sim.SimStage):
	if stage == sim.SimStage.FRAME_END:
		print("frame end")
	elif stage == sim.SimStage.FRAME_BEGIN:
		print("frame begin")
	elif stage == sim.SimStage.SIM_BEGIN:
		print("sim begin")
	elif stage == sim.SimStage.SIM_END:
		print("sim end")
	pass


def generate_square_cloth(nx: int, ny: int, width: float, height: float):

	x = np.linspace(-width / 2, width / 2, nx)
	y = np.linspace(height, height - width, ny)
	xx, yy = np.meshgrid(x, y, indexing = 'xy')
	pos = np.column_stack([xx.ravel(), yy.ravel(), np.zeros(nx * ny)])

	verts = sim.Arr3f()
	uvcoords = sim.Arr2f()
	verts.reserve(nx * ny)
	uvcoords.reserve(nx * ny)

	for i in range(nx * ny):
		verts.push_back(sim.Vec3f(pos[i][0], pos[i][1], pos[i][2]))
		uvcoords.push_back(sim.Vec2f(pos[i][0], pos[i][1]))

	faces = sim.Arr3i()
	faces.reserve(2 * (nx - 1) * (ny - 1))
	for i in range(nx - 1):
		for j in range(ny - 1):
			v0 = i * ny + j
			v1 = v0 + ny
			v2 = v0 + 1
			v3 = v2 + ny
			faces.push_back(sim.Vec3i(v0, v1, v2))
			faces.push_back(sim.Vec3i(v1, v3, v2))

	return verts, faces, uvcoords



if __name__ == "__main__":

	sim.set_log_callback(log_callback)

	# Login
	if os.path.exists("key.txt"):
		with open("key.txt", "r", encoding = "utf-8") as f:
			lines = f.read().splitlines()
			username = lines[0].strip()
			password = lines[1].strip()
	else:
		username = input("User Name: ")
		password = input("Password: ")
	sim.login(username, password, True, None)

	verts, faces, uvcoords = generate_square_cloth(10, 10, 1, 2)
	cloth = sim.Cloth(faces, verts, uvcoords)
	cloth_attrib = sim.ClothAttrib()
	cloth_attrib.stretch_stiff = sim.Vec3f(120, 100, 80)
	cloth_attrib.bend_stiff = sim.Vec3f(1e-6, 1e-6, 1e-6)
	cloth_attrib.density = 0.2
	cloth_attrib.static_friction = 0.03
	cloth_attrib.dynamic_friction = 0.03
	cloth.set_attrib(cloth_attrib)

	world = sim.World()
	world_attrib = sim.WorldAttrib()
	world_attrib.enable_gpu = True
	world.set_attrib(world_attrib)

	cloth.attach(world)

	for i in range(100):
		world.step_sim()
		world.fetch_sim(0)
		x = cloth.positions
		print(i, x[0].y)
