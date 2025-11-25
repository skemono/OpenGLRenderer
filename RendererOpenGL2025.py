import pygame
from pygame.locals import *
import glm

from gl import Renderer
from model import Model
from vertexShaders import *
from fragmentShaders import *

width = 1280
height = 720

pygame.init()
screen = pygame.display.set_mode((width, height), pygame.DOUBLEBUF | pygame.OPENGL)
pygame.display.set_caption("Underwater Diorama")
clock = pygame.time.Clock()

rend = Renderer(screen)
rend.pointLight = glm.vec3(0, 5, 0)
rend.ambientLight = 0.3

rend.SetShaders(vertex_shader, fragment_shader)

skyboxTextures = ["skybox/right.png", "skybox/left.png", "skybox/top.png",
				  "skybox/bottom.png", "skybox/front.png", "skybox/back.png"]
rend.CreateSkybox(skyboxTextures)

oceanFloor = Model("models/plane.obj", "textures/sand_diffuse.jpg")
oceanFloor.position = glm.vec3(0, -3.5, 0)
oceanFloor.scale = glm.vec3(50, 50, 50)
rend.scene.append(oceanFloor)

class ModelInfo:
	def __init__(self, model, name, camera_pos, shader_vertex, shader_fragment):
		self.model = model
		self.name = name
		self.camera_target = model.position
		self.camera_radius = camera_pos
		self.shader_vertex = shader_vertex
		self.shader_fragment = shader_fragment

models_info = []

coralReef = Model("models/CoralReef.obj", "textures/TextureReef.jpeg")
coralReef.position = glm.vec3(0, -3.4, 0)
coralReef.scale = glm.vec3(1.8, 1.8, 1.8)
coralReef.rotation.y = 0
models_info.append(ModelInfo(coralReef, "Coral Reef", 10, vertex_shader, psychedelic_shader))
rend.scene.append(coralReef)

ancla = Model("models/ancla.obj", "textures/TextureAncla.jpg")
ancla.position = glm.vec3(-2.5, -3.3, 1.5)
ancla.scale = glm.vec3(0.04, 0.04, 0.04)
ancla.rotation.z = 15
models_info.append(ModelInfo(ancla, "Anchor", 3, twist_shader, fragment_shader))
rend.scene.append(ancla)

manatee = Model("models/manatee.obj", "textures/manatee_diffuse.png")
manatee.position = glm.vec3(3.5, 0.5, -2.5)
manatee.scale = glm.vec3(0.005, 0.005, 0.005)
manatee.rotation.y = -45
models_info.append(ModelInfo(manatee, "Manatee", 4, water_shader, chromatic_shader))
rend.scene.append(manatee)

# 4. MANATEE 2 - Nadando arriba
print("  [4/6] Manatee 2...")
manatee2 = Model("models/manatee.obj", "textures/manatee_diffuse.png")
manatee2.position = glm.vec3(-2, 1.5, -1)
manatee2.scale = glm.vec3(0.005, 0.005, 0.005)
manatee2.rotation.y = 120
models_info.append(ModelInfo(manatee2, "Manatee 2", 2, explode_shader, underwater_shader))
rend.scene.append(manatee2)

# 5. ROCK 1 - Roca en la arena
rock1 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock1.position = glm.vec3(1.5, -3.2, 1.5)
rock1.scale = glm.vec3(0.8, 0.8, 0.8)
rock1.rotation.y = 45
models_info.append(ModelInfo(rock1, "Rock 1", 2, vortex_shader, glitch_shader))
rend.scene.append(rock1)

rock2 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock2.position = glm.vec3(-2, -3.15, -1.5)
rock2.scale = glm.vec3(1.0, 0.9, 1.0)
rock2.rotation.y = 120
models_info.append(ModelInfo(rock2, "Rock 2", 2, fat_shader, toon_shader))
rend.scene.append(rock2)

manatee3 = Model("models/manatee.obj", "textures/manatee_diffuse.png")
manatee3.position = glm.vec3(-3, -0.5, 2)
manatee3.scale = glm.vec3(0.006, 0.006, 0.006)
manatee3.rotation.y = 200
rend.scene.append(manatee3)

manatee4 = Model("models/manatee.obj", "textures/manatee_diffuse.png")
manatee4.position = glm.vec3(0, 2, 1)
manatee4.scale = glm.vec3(0.004, 0.004, 0.004)
manatee4.rotation.y = 90
rend.scene.append(manatee4)

rock3 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock3.position = glm.vec3(3, -3.2, -2)
rock3.scale = glm.vec3(0.65, 0.7, 0.65)
rock3.rotation.y = 200
rend.scene.append(rock3)

rock4 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock4.position = glm.vec3(-3.5, -3.15, 1)
rock4.scale = glm.vec3(0.9, 0.8, 0.9)
rock4.rotation.y = 310
rend.scene.append(rock4)

rock5 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock5.position = glm.vec3(0.5, -3.25, -3)
rock5.scale = glm.vec3(0.55, 0.6, 0.55)
rock5.rotation.y = 85
rend.scene.append(rock5)

rock6 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock6.position = glm.vec3(-1.5, -3.2, -2.5)
rock6.scale = glm.vec3(0.7, 0.75, 0.7)
rock6.rotation.y = 155
rend.scene.append(rock6)

rock7 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock7.position = glm.vec3(2.5, -3.22, 0.5)
rock7.scale = glm.vec3(0.6, 0.65, 0.6)
rock7.rotation.y = 270
rend.scene.append(rock7)

rock8 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock8.position = glm.vec3(-0.8, -3.2, 2.5)
rock8.scale = glm.vec3(0.75, 0.72, 0.75)
rock8.rotation.y = 95
rend.scene.append(rock8)

print("  [+] Rock 9...")
rock9 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock9.position = glm.vec3(4, -3.15, 1.5)
rock9.scale = glm.vec3(0.85, 0.82, 0.85)
rock9.rotation.y = 330
rend.scene.append(rock9)

rock10 = Model("models/stone.obj", "textures/sand_diffuse.jpg")
rock10.position = glm.vec3(-2.8, -3.25, -0.5)
rock10.scale = glm.vec3(0.68, 0.7, 0.68)
rock10.rotation.y = 180
rend.scene.append(rock10)

current_model_index = 0

rend.camera.target = glm.vec3(0, -0.5, 0)
rend.camera.radius = 10
rend.camera.angle = 45
rend.camera.verticalAngle = 20
rend.camera.Update()

isRunning = True
is_mouse_down = False
mouse_last_pos = (0, 0)

mouse_sensitivity = 0.15
keyboard_sensitivity = 2.0
zoom_sensitivity = 0.5

MIN_RADIUS = 1.5
MAX_RADIUS = 30
MIN_VERTICAL_ANGLE = -85.0
MAX_VERTICAL_ANGLE = 85.0

view_mode = "free"

current_shader_index = 0
shader_options = [
	(vertex_shader, fragment_shader, "Default"),
	(twist_shader, fragment_shader, "Twist"),
	(explode_shader, fragment_shader, "Explode"),
	(water_shader, chromatic_shader, "Water + Chromatic"),
	(vortex_shader, glitch_shader, "Vortex + Glitch"),
	(fat_shader, psychedelic_shader, "Fat + Psychedelic"),
	(vertex_shader, toon_shader, "Toon"),
	(wave_shader, underwater_shader, "Wave + Underwater"),
	(vertex_shader, caustics_shader, "Caustics"),
]

animation_time = 0.0
manatee_base_y = manatee.position.y
manatee2_base_y = manatee2.position.y
manatee3_base_y = manatee3.position.y
manatee4_base_y = manatee4.position.y

print("=" * 60)
print("UNDERWATER DIORAMA - CONTROLES")
print("=" * 60)
print("\n[MOVIMIENTO DE CÁMARA]")
print("  Mouse: Click izquierdo + arrastrar para orbitar")
print("  Rueda del mouse: Zoom in/out")
print("  Flechas: ← → Orbitar | ↑ ↓ Movimiento vertical")
print("  Z/X: Zoom in/out (teclado)")
print("\n[CAMBIO DE VISTA A MODELOS]")
print("  Numpad 0: Vista general (libre)")
print("  Numpad 1: Enfocar Coral Reef")
print("  Numpad 2: Enfocar Ancla")
print("  Numpad 3: Enfocar Manatee")
print("  Numpad 4: Enfocar Manatee 2")
print("  Numpad 5: Enfocar Rock 1")
print("  Numpad 6: Enfocar Rock 2")
print("\n[SHADERS Y EFECTOS]")
print("  TAB: Cambiar shader del modelo enfocado")
print("  +/-: Ajustar intensidad de efectos")
print("\n[OTROS]")
print("  F: Toggle Wireframe/Filled")
print("  ESC: Salir")
print("=" * 60)
print("\n¡Disfruta del diorama submarino!")
print()

while isRunning:

	deltaTime = clock.tick(60) / 1000

	rend.elapsedTime += deltaTime
	animation_time += deltaTime

	keys = pygame.key.get_pressed()

	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			isRunning = False

		elif event.type == pygame.KEYDOWN:
			if event.key == pygame.K_ESCAPE:
				isRunning = False

			if event.key == pygame.K_f:
				rend.ToggleFilledMode()

			# Cambio de vista con Numpad
			if event.key == pygame.K_KP0:
				# Vista general libre
				view_mode = "free"
				rend.camera.target = glm.vec3(0, -0.5, 0)
				rend.camera.radius = 10
				print("Vista: General (Libre)")
				
			if event.key == pygame.K_KP1:
				# Enfocar Coral Reef
				view_mode = "focused"
				current_model_index = 0
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")
				
			if event.key == pygame.K_KP2:
				# Enfocar Ancla
				view_mode = "focused"
				current_model_index = 1
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")
				
			if event.key == pygame.K_KP3:
				# Enfocar Manatee
				view_mode = "focused"
				current_model_index = 2
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")
				
			if event.key == pygame.K_KP4:
				# Enfocar Manatee 2
				view_mode = "focused"
				current_model_index = 3
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")
				
			if event.key == pygame.K_KP5:
				# Enfocar Rock 1
				view_mode = "focused"
				current_model_index = 4
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")
				
			if event.key == pygame.K_KP6:
				# Enfocar Rock 2
				view_mode = "focused"
				current_model_index = 5
				info = models_info[current_model_index]
				rend.camera.target = info.camera_target
				rend.camera.radius = info.camera_radius
				print(f"Vista: {info.name}")

			# TAB para cambiar shader - funciona siempre
			if event.key == pygame.K_TAB:
				# Ciclar al siguiente shader
				current_shader_index = (current_shader_index + 1) % len(shader_options)
				vs, fs, name = shader_options[current_shader_index]
				rend.SetShaders(vs, fs)
				print(f"Shader cambiado a: {name}")

			# Ajustar intensidad de efectos
			if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
				rend.value = min(2.0, rend.value + 0.1)
				print(f"Intensidad: {rend.value:.1f}")
			if event.key == pygame.K_MINUS:
				rend.value = max(0.0, rend.value - 0.1)
				print(f"Intensidad: {rend.value:.1f}")

		elif event.type == pygame.MOUSEBUTTONDOWN:
			if event.button == 1:  # Boton izquierdo
				is_mouse_down = True
				mouse_last_pos = pygame.mouse.get_pos()
			# Rueda del raton para zoom
			if event.button == 4:  # Rueda hacia arriba
				rend.camera.radius = max(MIN_RADIUS, rend.camera.radius - 1)
			if event.button == 5:  # Rueda hacia abajo
				rend.camera.radius = min(MAX_RADIUS, rend.camera.radius + 1)

		elif event.type == pygame.MOUSEBUTTONUP:
			if event.button == 1:
				is_mouse_down = False

		elif event.type == pygame.MOUSEMOTION:
			if is_mouse_down:
				mouse_pos = pygame.mouse.get_pos()
				dx = mouse_pos[0] - mouse_last_pos[0]
				dy = mouse_pos[1] - mouse_last_pos[1]
				mouse_last_pos = mouse_pos

				rend.camera.angle -= dx * mouse_sensitivity * deltaTime * 10
				rend.camera.verticalAngle = max(MIN_VERTICAL_ANGLE, min(MAX_VERTICAL_ANGLE, rend.camera.verticalAngle + dy * mouse_sensitivity * deltaTime * 10))

		elif event.type == pygame.MOUSEWHEEL:
			rend.camera.radius = glm.clamp(rend.camera.radius - event.y * zoom_sensitivity, MIN_RADIUS, MAX_RADIUS)

	# Movimiento de camara con teclado
	if keys[pygame.K_LEFT]:
		rend.camera.angle -= 100 * deltaTime
	if keys[pygame.K_RIGHT]:
		rend.camera.angle += 100 * deltaTime
	if keys[pygame.K_UP]:
		rend.camera.verticalAngle = min(MAX_VERTICAL_ANGLE, rend.camera.verticalAngle + 50 * deltaTime)
	if keys[pygame.K_DOWN]:
		rend.camera.verticalAngle = max(MIN_VERTICAL_ANGLE, rend.camera.verticalAngle - 50 * deltaTime)
	if keys[pygame.K_z]:
		rend.camera.radius = max(MIN_RADIUS, rend.camera.radius - 5 * deltaTime)
	if keys[pygame.K_x]:
		rend.camera.radius = min(MAX_RADIUS, rend.camera.radius + 5 * deltaTime)

	# ============================================================
	# ANIMACIONES DE MODELOS
	# ============================================================
	
	# Manatee nadando suavemente (movimiento ondulante)
	manatee.position.y = manatee_base_y + glm.sin(animation_time * 0.8) * 0.3
	manatee.position.x = 3.5 + glm.sin(animation_time * 0.5) * 0.5
	manatee.rotation.y = -45 + glm.sin(animation_time * 0.6) * 15
	
	# Manatee 2 nadando en otra dirección
	manatee2.position.y = manatee2_base_y + glm.sin(animation_time * 1.0) * 0.4
	manatee2.position.x = -2 + glm.cos(animation_time * 0.6) * 0.6
	manatee2.rotation.y = 120 + glm.sin(animation_time * 0.7) * 20
	
	# Manatee 3 nadando en círculos
	manatee3.position.y = manatee3_base_y + glm.sin(animation_time * 0.9) * 0.35
	manatee3.position.z = 2 + glm.sin(animation_time * 0.4) * 0.7
	manatee3.rotation.y = 200 + glm.cos(animation_time * 0.5) * 25
	
	# Manatee 4 nadando arriba y abajo
	manatee4.position.y = manatee4_base_y + glm.cos(animation_time * 1.1) * 0.5
	manatee4.position.x = 0 + glm.sin(animation_time * 0.55) * 0.4
	manatee4.rotation.y = 90 + glm.sin(animation_time * 0.65) * 18
	
	# Ancla balanceándose ligeramente
	ancla.rotation.z = 15 + glm.sin(animation_time * 0.8) * 5
	
	# Coral reef con rotación muy lenta
	coralReef.rotation.y += 2 * deltaTime

	# Actualizar título de ventana con información
	if view_mode == "focused":
		pygame.display.set_caption(f"Underwater Diorama - Enfocado: {models_info[current_model_index].name} | FPS: {int(clock.get_fps())}")
	else:
		pygame.display.set_caption(f"Underwater Diorama - Vista General | FPS: {int(clock.get_fps())}")

	rend.Render()
	pygame.display.flip()

pygame.quit()
print("\n¡Gracias por explorar el diorama submarino! 🌊")