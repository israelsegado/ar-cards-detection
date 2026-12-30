import moderngl
import numpy as np
from PIL import Image

VERTEX = """
#version 330
uniform mat4 mvp;
in vec3 in_pos;
in vec2 in_uv;
out vec2 uv;
void main() { gl_Position = mvp * vec4(in_pos, 1.0); uv = in_uv; }
"""

FRAGMENT = """
#version 330
uniform sampler2D tex;
in vec2 uv;
out vec4 color;
void main() { color = vec4(texture(tex, uv).rgb, 1.0); }
"""

class Renderer:
    def __init__(self, size):
        self.size = size  # (ancho, alto)
        self.ctx = moderngl.create_standalone_context()
        self.program = self.ctx.program(vertex_shader=VERTEX,
                                        fragment_shader=FRAGMENT)
        self.msaa = self.ctx.framebuffer(
            [self.ctx.renderbuffer(size, 4, samples=4)],
            self.ctx.depth_renderbuffer(size, samples=4))
        self.fbo = self.ctx.framebuffer([self.ctx.renderbuffer(size, 4)])

    def upload(self, parts):
        """Sube el modelo a la tarjeta gráfica (una sola vez)."""
        items = []
        for part in parts:
            data = np.concatenate([part.vertices, part.uvs], axis=2)
            vbo = self.ctx.buffer(data.astype("f4").tobytes())
            vao = self.ctx.vertex_array(
                self.program, [(vbo, "3f 2f", "in_pos", "in_uv")])
            image = part.texture.convert("RGB").transpose(
                Image.Transpose.FLIP_TOP_BOTTOM)
            texture = self.ctx.texture(image.size, 3, image.tobytes(),
                                       alignment=1)
            texture.build_mipmaps()
            texture.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
            texture.anisotropy = 8.0
            items.append((vao, texture))
        return items

    def render(self, draws):
        """draws: lista de (modelo_subido, matriz 4x4). Devuelve BGRA."""
        self.msaa.use()
        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.clear(0, 0, 0, 0)
        for items, mvp in draws:
            self.program["mvp"].write(mvp.T.astype("f4").tobytes())
            for vao, texture in items:
                texture.use()
                vao.render()
        self.ctx.copy_framebuffer(self.fbo, self.msaa)
        raw = self.fbo.read(components=4)
        image = np.frombuffer(raw, np.uint8).reshape(
            self.size[1], self.size[0], 4)
        return np.flipud(image)[..., [2, 1, 0, 3]].copy()