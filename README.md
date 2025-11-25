# Diorama Submarino - OpenGL 2025

**Proyecto 3 de Gráficas por Computadora**  
**Autor:** June Herrera 
**Carnet:** 231038

![Demo](gifdemostracion.gif)

## Descripción

Diorama submarino interactivo con 17 modelos 3D, cámara orbital, skybox de 6 texturas y 14 shaders únicos. La escena incluye un arrecife de coral, ancla, 4 manatíes nadando con animaciones, 10 rocas esparcidas en el suelo oceánico, y un piso de arena de 50x50 unidades.

## Instalación

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python RendererOpenGL2025.py
```

## Controles

### Cámara
- **Mouse + Click Izquierdo**: Rotar cámara orbital
- **Rueda del Mouse / Z-X**: Zoom in/out
- **Flechas**: Rotar cámara (horizontal y vertical)

### Enfocar Modelos (Solo Cámara)
- **Numpad 0**: Vista general (radius 10)
- **Numpad 1**: Coral Reef (radius 10)
- **Numpad 2**: Ancla (radius 3)
- **Numpad 3**: Manatee 1 (radius 4)
- **Numpad 4**: Manatee 2 (radius 5)
- **Numpad 5**: Rock 1 (radius 2)
- **Numpad 6**: Rock 2 (radius 2)

### Shaders
- **TAB**: Cambiar shader del modelo enfocado (9 opciones)
  - Default, Twist, Explode, Water+Chromatic, Vortex+Glitch, Fat+Psychedelic, Toon, Wave+Underwater, Caustics

**Nota**: Numpad solo mueve la cámara, TAB solo cambia shaders. Funcionan independientemente.
  5. Vortex + Glitch
  6. Fat + Psychedelic
  7. Toon
  8. Wave + Underwater
  9. Caustics


## Modelos en Escena

### Principales (con enfoque de cámara)
1. **Coral Reef** - Base del diorama (1.8x escala)
2. **Ancla** - Anclada en el coral (0.04x escala, 15° rotación)
3. **Manatee 1** - Nadando medio nivel (0.005x escala)
4. **Manatee 2** - Nadando arriba (0.006x escala)
5. **Rock 1** - Roca mediana (0.8x escala)
6. **Rock 2** - Roca grande (1.0x escala)

### Adicionales
- **Manatee 3-4** - Dos manatíes más con animaciones
- **Rock 3-10** - Ocho rocas adicionales (0.55-0.9x escala)
- **Ocean Floor** - Piso de arena (50x50x50 escala)

## Características Técnicas

- **Shaders**: 14 (7 vertex + 7 fragment)
- **Texturas**: Power-of-two resizing automático
- **Skybox**: 6 texturas de ambiente submarino
- **Animaciones**: Manatíes flotando con movimiento ondulatorio
- **Parser OBJ**: Soporte para formatos v, v/vt, v/vt/vn, v//vn

## Puntuación (130+ puntos)

| Elemento | Puntos |
|----------|--------|
| Modelos (17) | 30 |
| Texturas (17) | 30 |
| Cámara orbital + controles | 20 |
| Skybox (6 texturas) | 15 |
| Shaders vertex (7) | 15 |
| Shaders fragment (7) | 15 |
| Animaciones (4 manatíes) | 5 |
| **TOTAL** | **130+** |

## Requisitos

- Python 3.13+
- PyOpenGL
- PyGLM
- Pygame 2.6+

---
