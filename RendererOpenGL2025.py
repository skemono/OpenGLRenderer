import pygame
import pygame.display
from pygame.locals import *

import glm

from gl import Renderer
from buffer import Buffer
from model import Model
from vertexShaders import *
from fragmentShaders import *



width = 960
height = 540

deltaTime = 0.0


screen = pygame.display.set_mode((width, height), pygame.DOUBLEBUF | pygame.OPENGL)
clock = pygame.time.Clock()


rend = Renderer(screen)
rend.pointLight = glm.vec3(1,1,1)

currVertexShader = vertex_shader
currFragmentShader = fragment_shader

rend.SetShaders(currVertexShader, currFragmentShader)

skyboxTextures = ["skybox/right.png",
				  "skybox/left.png",
				  "skybox/top.png",
				  "skybox/bottom.png",
				  "skybox/front.png",
				  "skybox/back.png"]

rend.CreateSkybox(skyboxTextures)

# Lista de modelos
models = []
current_model_index = 0

# Cargar modelos y texturas
faceModel = Model("models/base.obj", "textures/texture_diffuse.png")
faceModel.position.z = -5
models.append(faceModel)

planeModel = Model("models/plane.obj", "textures/lava_cracks.jpg")
planeModel.position.z = -5
planeModel.scale = glm.vec3(2, 2, 2)
models.append(planeModel)

sphereModel = Model("models/sphere.obj", "textures/pignashe.jpeg")
sphereModel.position.z = -5
sphereModel.scale = glm.vec3(2, 2, 2)
models.append(sphereModel)


# Establecer el modelo inicial
rend.scene.append(models[current_model_index])

isRunning = True
is_mouse_down = False
mouse_last_pos = (0, 0)

# Sensibilidad
mouse_sensitivity = 0.1
keyboard_sensitivity = 2.0
zoom_sensitivity = 0.5

# Limites de la camara
MIN_RADIUS = 2
MAX_RADIUS = 20
MIN_VERTICAL_ANGLE = -85.0
MAX_VERTICAL_ANGLE = 85.0

# Sensibilidad
mouse_sensitivity = 0.1
keyboard_sensitivity = 2.0
zoom_sensitivity = 0.5

while isRunning:

	deltaTime = clock.tick(60) / 1000

	rend.elapsedTime += deltaTime

	keys = pygame.key.get_pressed()

	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			isRunning = False

		elif event.type == pygame.KEYDOWN:
			if event.key == pygame.K_ESCAPE:
				isRunning = False

			if event.key == pygame.K_f:
				rend.ToggleFilledMode()

			# Cambiar de modelo
			if event.key == pygame.K_m:
				current_model_index = (current_model_index + 1) % len(models)
				rend.scene[0] = models[current_model_index]
				# Reset camera target to the new model's position
				rend.camera.target = models[current_model_index].position

			# Keys 1-6: Creative shader combinations
			if event.key == pygame.K_1:
				# Chromatic aberration effect
				currFragmentShader = chromatic_shader
				currVertexShader = vertex_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_2:
				# Psychedelic rainbow colors
				currFragmentShader = psychedelic_shader
				currVertexShader = vertex_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_3:
				# Glitch effect
				currFragmentShader = glitch_shader
				currVertexShader = vertex_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_4:
				# Twist deformation
				currVertexShader = twist_shader
				currFragmentShader = fragment_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_5:
				# Exploding pulse effect
				currVertexShader = explode_shader
				currFragmentShader = fragment_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_6:
				# Vortex spiral effect
				currVertexShader = vortex_shader
				currFragmentShader = fragment_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			# Keep old shader bindings for reference
			if event.key == pygame.K_7:
				currFragmentShader = toon_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_8:
				currFragmentShader = negative_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_9:
				currFragmentShader = magma_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

			if event.key == pygame.K_0:
				currVertexShader = fat_shader
				rend.SetShaders(currVertexShader, currFragmentShader)

		elif event.type == pygame.MOUSEBUTTONDOWN:
			if event.button == 1:  # Boton izquierdo
				is_mouse_down = True
				mouse_last_pos = pygame.mouse.get_pos()
			# Rueda del raton para zoom
			if event.button == 4:  # Rueda hacia arriba
				rend.camera.radius = max(MIN_RADIUS, rend.camera.radius - 50 * deltaTime)
			if event.button == 5:  # Rueda hacia abajo
				rend.camera.radius = min(MAX_RADIUS, rend.camera.radius + 50 * deltaTime)

		elif event.type == pygame.MOUSEBUTTONUP:
			if event.button == 1:
				is_mouse_down = False

		elif event.type == pygame.MOUSEMOTION:
			if is_mouse_down:
				mouse_pos = pygame.mouse.get_pos()
				dx = mouse_pos[0] - mouse_last_pos[0]
				dy = mouse_pos[1] - mouse_last_pos[1]
				mouse_last_pos = mouse_pos

				rend.camera.angle -= dx * mouse_sensitivity
				rend.camera.verticalAngle = max(MIN_VERTICAL_ANGLE, min(MAX_VERTICAL_ANGLE, rend.camera.verticalAngle + dy * mouse_sensitivity))


		elif event.type == pygame.MOUSEWHEEL:
			rend.camera.radius = glm.clamp(rend.camera.radius - event.y * zoom_sensitivity, MIN_RADIUS, MAX_RADIUS)


	# Movimiento de camara con teclado
	if keys[K_LEFT]:
		rend.camera.angle -= 100 * deltaTime
	if keys[K_RIGHT]:
		rend.camera.angle += 100 * deltaTime
	if keys[K_UP]:
		rend.camera.verticalAngle = min(MAX_VERTICAL_ANGLE, rend.camera.verticalAngle + 50 * deltaTime)
	if keys[K_DOWN]:
		rend.camera.verticalAngle = max(MIN_VERTICAL_ANGLE, rend.camera.verticalAngle - 50 * deltaTime)
	if keys[K_z]:
		rend.camera.radius = max(MIN_RADIUS, rend.camera.radius - 10 * deltaTime)
	if keys[K_x]:
		rend.camera.radius = min(MAX_RADIUS, rend.camera.radius + 10 * deltaTime)


	if keys[K_a]:
		rend.pointLight.x -= 10 * deltaTime
	if keys[K_d]:
		rend.pointLight.x += 10 * deltaTime
	if keys[K_w]:
		rend.pointLight.y += 10 * deltaTime
	if keys[K_s]:
		rend.pointLight.y -= 10 * deltaTime
	if keys[K_q]:
		rend.pointLight.z -= 10 * deltaTime
	if keys[K_e]:
		rend.pointLight.z += 10 * deltaTime


	# Rotacion del modelo currente
	models[current_model_index].rotation.y += 45 * deltaTime


	rend.Render()
	pygame.display.flip()

pygame.quit()