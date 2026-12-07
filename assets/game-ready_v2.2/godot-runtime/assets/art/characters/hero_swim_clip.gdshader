shader_type canvas_item;
render_mode unshaded;

uniform float water_surface_y;
varying float world_y;

void vertex() {
	world_y = (MODEL_MATRIX * vec4(VERTEX, 0.0, 1.0)).y;
}

void fragment() {
	if (world_y >= water_surface_y) {
		discard;
	}
}
