shader_type canvas_item;
render_mode unshaded;

varying vec4 actor_tint;

void vertex() {
	actor_tint = COLOR;
}

void fragment() {
	vec4 art = texture(TEXTURE, UV);
	vec2 pixel = TEXTURE_PIXEL_SIZE * 1.25;
	float neighbor = max(
		max(texture(TEXTURE, UV + vec2(pixel.x, 0.0)).a,
			texture(TEXTURE, UV - vec2(pixel.x, 0.0)).a),
		max(texture(TEXTURE, UV + vec2(0.0, pixel.y)).a,
			texture(TEXTURE, UV - vec2(0.0, pixel.y)).a)
	);
	float rim = smoothstep(0.40, 0.85, neighbor) * (1.0 - art.a) * 0.30;
	float opacity = art.a + rim;
	vec3 edge = vec3(0.53, 0.70, 0.66);
	vec3 ink = (art.rgb * art.a + edge * rim) / max(opacity, 0.001);
	COLOR = vec4(ink, opacity) * actor_tint;
}
