import glm

class Camera(object):
	def __init__(self, width, height):

		self.screenWidth = width
		self.screenHeight = height
		
		self.position = glm.vec3(0,0,0)
		self.target = glm.vec3(0,0,0)

		self.radius = 5.0
		self.angle = 0.0
		self.verticalAngle = 0.0

		self.viewMatrix = None
		self.projectionMatrix = None

		self.CreateProjectionMatrix(60, 0.1, 1000)


	def Update(self):
		self.position.x = self.target.x + self.radius * glm.cos(self.verticalAngle) * glm.sin(self.angle)
		self.position.y = self.target.y + self.radius * glm.sin(self.verticalAngle)
		self.position.z = self.target.z + self.radius * glm.cos(self.verticalAngle) * glm.cos(self.angle)

		self.viewMatrix = glm.lookAt(self.position, self.target, glm.vec3(0,1,0))


	def CreateProjectionMatrix(self, fov, nearPlane, farPlane):
		self.projectionMatrix = glm.perspective( glm.radians(fov), self.screenWidth / self.screenHeight, nearPlane, farPlane)