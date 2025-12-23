

import ursina
#import ursina.shaders.unlit_shader


# Modified based on ursina.shaders.unlit_shader
background_shader = ursina.Shader(name = 'background_shader', language = ursina.Shader.GLSL,
vertex = '''
#version 130

uniform vec2 texture_scale;
uniform vec2 texture_offset;
uniform mat4 p3d_ModelViewProjectionMatrix;

in vec4 p3d_Color;
in vec4 p3d_Vertex;
in vec2 p3d_MultiTexCoord0;

out vec3 ndc_pos;
out vec2 texcoords;
out vec4 vertex_color;

void main()
{
    gl_Position = p3d_ModelViewProjectionMatrix * p3d_Vertex;
    texcoords = (p3d_MultiTexCoord0 * texture_scale) + texture_offset;
    ndc_pos = gl_Position.xyz / gl_Position.w;
    vertex_color = p3d_Color;
}
''',

fragment = '''
#version 140

uniform vec4 p3d_ColorScale;
uniform sampler2D p3d_Texture0;

in vec3 ndc_pos;
in vec2 texcoords;
in vec4 vertex_color;

out vec4 fragColor;

void main()
{
	float color0 = 46 / 255.0f;
	float color1 = 71 / 255.0f;
	float blend_factor = pow((1.0f + ndc_pos.y) * 0.5f, 2.2f);
    fragColor.rgb = vec3(mix(color0, color1, blend_factor));
    fragColor.w = 1.0f;
}
''',

 default_input = {
	 'texture_scale': ursina.Vec2(1, 1),
	 'texture_offset': ursina.Vec2(0, 0),
 }
 )



def BackgroundEntity(scale = 9900, **args):
	return ursina.Entity(model = 'sky_dome', scale = scale, shader = background_shader, **args)



if __name__ == "__main__":
	app = ursina.Ursina()
	BackgroundEntity()
	app.run()