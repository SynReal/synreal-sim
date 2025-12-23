
import ursina
#import ursina.shaders.basic_lighting_shader


# Modified based on ursina.shaders.basic_lighting_shader
cloth_shader = ursina.Shader(name = 'cloth_shader', language = ursina.Shader.GLSL,
vertex = '''
#version 140

uniform mat4 p3d_ViewMatrix;
uniform mat4 p3d_ModelMatrix;
uniform mat4 p3d_ModelViewProjectionMatrix;

in vec4 p3d_Vertex;
in vec3 p3d_Normal;
in vec2 p3d_MultiTexCoord0;

out vec2 texcoord;
out vec3 world_pos;
out vec3 camera_pos;
out vec3 world_normal;

void main()
{
    gl_Position = p3d_ModelViewProjectionMatrix * p3d_Vertex;
    world_normal = normalize(mat3(p3d_ModelMatrix) * p3d_Normal);
    camera_pos = vec3(inverse(p3d_ViewMatrix) * vec4(0, 0, 0, 1));
    world_pos = vec3(p3d_ModelMatrix * p3d_Vertex);
    texcoord = p3d_MultiTexCoord0;
}
''',


fragment = '''
#version 140

uniform vec4 p3d_ColorScale;
uniform sampler2D p3d_Texture0;

in vec2 texcoord;
in vec3 world_pos;
in vec3 camera_pos;
in vec3 world_normal;

out vec4 fragColor;

void main()
{
	vec3 N = world_normal;
	vec3 V = normalize(camera_pos - world_pos);
	vec3 L = V;										//	camera light
	vec3 H = normalize(V + L);						//	half-way
	float diff = abs(dot(N, H));					//	Blinn-Phong
	
	float gamma = 2.2f;
	float ambient = 0.1f;
	vec3 base_color = vec3(0.365f, 0.729f, 0.753f) * 0.8f;

	if (dot(N, V) < 0.0f)
	{
		base_color.x *= 1.2586f;
		base_color.y *= 0.8526f;
		base_color.z *= 1.7486f;
	}

	fragColor = vec4(ambient + base_color * diff, 1);
	fragColor.rgb = pow(fragColor.rgb, vec3(1.0f / gamma));
}
'''
)



if __name__ == "__main__":
	app = ursina.Ursina()
	ursina.EditorCamera()
	sphere = ursina.Entity(model = 'sphere', shader = cloth_shader)
	app.run()