
class Obj(object):
	def __init__(self, filename):
		# Asumiendo que el archivo es un formato .obj
		with open(filename, "r") as file:
			lines = file.read().splitlines()
			
		self.vertices = []
		self.texCoords = []
		self.normals = []
		self.faces = []
		
		for line in lines:
			# Si la linea no cuenta con un prefijo y un valor,
			# seguimos a la siguiente la linea

			line = line.strip()

			try:
				prefix, value = line.split(" ", 1)
			except:
				continue
			
			# Dependiendo del prefijo, parseamos y guardamos
			# la informacion en el contenedor correcto
			
			if prefix == "v": # Vertices
				# Limpiar espacios múltiples
				vert = list(map(float, value.split()))
				self.vertices.append(vert)
				
			elif prefix == "vt": # Coordenadas de textura
				vts = list(map(float, value.split()))
				# Asegurar que tengamos al menos 2 coordenadas
				if len(vts) >= 2:
					self.texCoords.append([vts[0], vts[1]])
				else:
					self.texCoords.append([0.0, 0.0])
				
			elif prefix == "vn": # Normales
				norm = list(map(float, value.split()))
				self.normals.append(norm)
				
			elif prefix == "f": # Caras
				face = []
				verts = value.split()
				for vert in verts:
					try:
						# Parsear indices de cara, manejando diferentes formatos:
						# v, v/vt, v/vt/vn, v//vn
						parts = vert.split("/")
						
						# Vertex index (siempre presente)
						v_idx = int(parts[0]) if parts[0] else 1
						
						# Texture coordinate index (opcional)
						vt_idx = int(parts[1]) if len(parts) > 1 and parts[1] else 1
						
						# Normal index (opcional)
						vn_idx = int(parts[2]) if len(parts) > 2 and parts[2] else 1
						
						face.append([v_idx, vt_idx, vn_idx])
					except (ValueError, IndexError) as e:
						# Si falla el parsing, usar valores por defecto
						print(f"Warning: Could not parse face vertex '{vert}', using defaults")
						face.append([1, 1, 1])
				
				if len(face) >= 3:  # Solo agregar caras válidas (mínimo 3 vértices)
					self.faces.append(face)
		
		# Asegurar que tengamos al menos coordenadas de textura y normales por defecto
		if len(self.texCoords) == 0:
			self.texCoords.append([0.0, 0.0])
		
		if len(self.normals) == 0:
			self.normals.append([0.0, 1.0, 0.0])                                                                                                                                                                                                                                                                                                                                                                                           