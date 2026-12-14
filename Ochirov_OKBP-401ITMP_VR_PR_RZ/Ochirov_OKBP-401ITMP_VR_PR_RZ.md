![Робот WX-78](images/robot_1.png)

```python
import bpy
import math

# вспомогательные функции
def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.materials):
        for b in list(coll):
            coll.remove(b)

def make_material(name, color, metallic=0.0, roughness=0.6, emission=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links

    bsdf = None
    for node in nodes:
        if node.type == 'BSDF_PRINCIPLED':
            bsdf = node
            break

    if bsdf is None:
        nodes.clear()
        bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
        output = nodes.new(type='ShaderNodeOutputMaterial')
        output.location = (300, 0)
        bsdf.location = (0, 0)
        links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])

    if 'Base Color' in bsdf.inputs:
        bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    elif 'base_color' in bsdf.inputs:
        bsdf.inputs['base_color'].default_value = (*color, 1.0)

    if 'Metallic' in bsdf.inputs:
        bsdf.inputs['Metallic'].default_value = metallic
    elif 'metallic' in bsdf.inputs:
        bsdf.inputs['metallic'].default_value = metallic

    if 'Roughness' in bsdf.inputs:
        bsdf.inputs['Roughness'].default_value = roughness
    elif 'roughness' in bsdf.inputs:
        bsdf.inputs['roughness'].default_value = roughness

    if emission is not None:
        if 'Emission Color' in bsdf.inputs:
            bsdf.inputs['Emission Color'].default_value = (*emission, 1.0)
        elif 'emission_color' in bsdf.inputs:
            bsdf.inputs['emission_color'].default_value = (*emission, 1.0)

        if 'Emission Strength' in bsdf.inputs:
            bsdf.inputs['Emission Strength'].default_value = 5.0
        elif 'emission_strength' in bsdf.inputs:
            bsdf.inputs['emission_strength'].default_value = 5.0

    return mat

def add_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cube(name, location, scale, material, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    m = obj.modifiers.new("Bevel", 'BEVEL'); m.width = bevel; m.segments = 3
    obj.modifiers.new("Subdiv", 'SUBSURF').levels = 1
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cylinder(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cone(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def setup_scene(bg_color=(0.75, 0.85, 0.95), cam_location=(0, -7.5, 2.3), cam_pitch_deg=83):
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.02))
    bpy.context.active_object.data.materials.append(make_material("Ground", (0.8, 0.84, 0.8), roughness=0.9))
    bpy.ops.object.light_add(type='AREA', location=(4, -4, 6))
    bpy.context.active_object.data.energy = 900; bpy.context.active_object.data.size = 6
    bpy.ops.object.light_add(type='AREA', location=(-5, -3, 3))
    bpy.context.active_object.data.energy = 300; bpy.context.active_object.data.size = 8
    bpy.ops.object.camera_add(location=cam_location)
    cam = bpy.context.active_object
    cam.rotation_euler = (math.radians(cam_pitch_deg), 0, 0)
    cam.data.lens = 52
    bpy.context.scene.camera = cam
    world = bpy.data.worlds[0]
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (*bg_color, 1.0)

def render(filepath):
    scene = bpy.context.scene
    try:
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)

clear_scene()

# материалы
METAL_DARK = make_material("Metal_Dark", (0.18, 0.18, 0.22), metallic=0.95, roughness=0.25)
METAL_LIGHT = make_material("Metal_Light", (0.55, 0.57, 0.6), metallic=0.9, roughness=0.3)
GLOW_CYAN = make_material("Glow_Cyan", (0.0, 0.85, 0.95), metallic=0.4, roughness=0.3, emission=(0.0, 0.95, 1.0))
BLACK_MAT = make_material("Black_Joints", (0.08, 0.08, 0.08), metallic=0.6, roughness=0.5)
RUST_MAT = make_material("Rust_Details", (0.45, 0.25, 0.15), metallic=0.7, roughness=0.6)

# робот

add_cube("WX_Torso_Center", (0, 0, 1.6), (0.7, 0.65, 1.0), METAL_DARK, bevel=0.07)

add_cube("WX_Chest_Upper", (0, 0, 2.35), (0.75, 0.7, 0.5), METAL_LIGHT, bevel=0.06)

add_cube("WX_Hip", (0, 0, 0.75), (0.72, 0.68, 0.45), METAL_DARK, bevel=0.06)

add_cube("WX_Head", (0, 0, 3.15), (0.68, 0.62, 0.58), METAL_LIGHT, bevel=0.06)

add_cylinder("WX_Neck", (0, 0, 2.75), 0.28, 0.35, METAL_DARK)

add_cylinder("WX_Antenna_Base", (0, 0, 3.65), 0.06, 0.25, METAL_DARK)
add_cylinder("WX_Antenna_Top", (0, 0, 3.95), 0.04, 0.2, METAL_LIGHT)
add_sphere("WX_Antenna_Tip", (0, 0, 4.15), (0.09, 0.09, 0.09), GLOW_CYAN)

add_sphere("WX_Eye_L", (-0.17, -0.32, 3.18), (0.09, 0.09, 0.04), GLOW_CYAN)
add_sphere("WX_Eye_R", (0.17, -0.32, 3.18), (0.09, 0.09, 0.04), GLOW_CYAN)

add_cube("WX_Visor", (0, -0.32, 3.18), (0.45, 0.03, 0.2), BLACK_MAT, bevel=0.02)

add_sphere("WX_Shoulder_L", (-0.52, 0, 2.3), (0.18, 0.18, 0.18), METAL_DARK)

add_cylinder("WX_Arm_L_Upper", (-0.68, 0, 1.95), 0.13, 0.55, METAL_LIGHT, rotation=(0, 0, math.radians(-12)))

add_sphere("WX_Elbow_L", (-0.78, 0, 1.55), (0.14, 0.14, 0.14), BLACK_MAT)

add_cylinder("WX_Arm_L_Lower", (-0.85, 0, 1.15), 0.11, 0.5, METAL_LIGHT, rotation=(0, 0, math.radians(-8)))

add_cube("WX_Hand_L", (-0.9, 0, 0.75), (0.16, 0.14, 0.18), BLACK_MAT, bevel=0.03)

add_sphere("WX_Shoulder_R", (0.52, 0, 2.3), (0.18, 0.18, 0.18), METAL_DARK)

add_cylinder("WX_Arm_R_Upper", (0.68, 0, 1.95), 0.13, 0.55, METAL_LIGHT, rotation=(0, 0, math.radians(12)))

add_sphere("WX_Elbow_R", (0.78, 0, 1.55), (0.14, 0.14, 0.14), BLACK_MAT)

add_cylinder("WX_Arm_R_Lower", (0.85, 0, 1.15), 0.11, 0.5, METAL_LIGHT, rotation=(0, 0, math.radians(8)))

add_cube("WX_Hand_R", (0.9, 0, 0.75), (0.16, 0.14, 0.18), BLACK_MAT, bevel=0.03)

add_sphere("WX_Hip_Joint_L", (-0.28, 0, 0.65), (0.17, 0.17, 0.17), METAL_DARK)

add_cylinder("WX_Leg_L_Upper", (-0.28, 0, 0.35), 0.16, 0.55, METAL_DARK)

add_sphere("WX_Knee_L", (-0.28, 0, -0.05), (0.15, 0.15, 0.15), BLACK_MAT)

add_cylinder("WX_Leg_L_Lower", (-0.28, 0, -0.4), 0.14, 0.5, METAL_LIGHT)

add_cube("WX_Foot_L", (-0.28, -0.08, -0.72), (0.24, 0.32, 0.14), BLACK_MAT, bevel=0.03)

add_sphere("WX_Hip_Joint_R", (0.28, 0, 0.65), (0.17, 0.17, 0.17), METAL_DARK)

add_cylinder("WX_Leg_R_Upper", (0.28, 0, 0.35), 0.16, 0.55, METAL_DARK)

add_sphere("WX_Knee_R", (0.28, 0, -0.05), (0.15, 0.15, 0.15), BLACK_MAT)

add_cylinder("WX_Leg_R_Lower", (0.28, 0, -0.4), 0.14, 0.5, METAL_LIGHT)

add_cube("WX_Foot_R", (0.28, -0.08, -0.72), (0.24, 0.32, 0.14), BLACK_MAT, bevel=0.03)

add_cylinder("WX_Chest_Core", (0, -0.36, 2.4), 0.22, 0.06, GLOW_CYAN, rotation=(math.radians(90), 0, 0))

add_cube("WX_Side_Panel_L", (-0.38, 0, 1.6), (0.08, 0.15, 0.6), RUST_MAT, bevel=0.02)
add_cube("WX_Side_Panel_R", (0.38, 0, 1.6), (0.08, 0.15, 0.6), RUST_MAT, bevel=0.02)

bolt_positions = [
    (-0.25, -0.34, 2.35), (0.25, -0.34, 2.35),
    (-0.25, -0.34, 1.9), (0.25, -0.34, 1.9),
    (-0.25, -0.34, 1.3), (0.25, -0.34, 1.3),
    (-0.25, -0.34, 0.75), (0.25, -0.34, 0.75),
]

for i, pos in enumerate(bolt_positions):
    add_sphere(f"WX_Bolt_{i+1}", pos, (0.045, 0.045, 0.045), METAL_LIGHT)

add_cube("WX_Vent_Upper", (0, 0.34, 2.0), (0.3, 0.05, 0.25), BLACK_MAT, bevel=0.02)
add_cube("WX_Vent_Lower", (0, 0.34, 1.3), (0.3, 0.05, 0.25), BLACK_MAT, bevel=0.02)

setup_scene(bg_color=(0.12, 0.15, 0.2))
render("/tmp/wx78_robot_final.png")
print("Объектов в сцене:", len(bpy.data.objects))
```

![Кот](images/robot_2.png)

```python
import bpy
import math

# вспомогательные функции
def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.materials):
        for b in list(coll):
            coll.remove(b)

def make_material(name, color, metallic=0.0, roughness=0.6, emission=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links

    bsdf = None
    for node in nodes:
        if node.type == 'BSDF_PRINCIPLED':
            bsdf = node
            break

    if bsdf is None:
        nodes.clear()
        bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
        output = nodes.new(type='ShaderNodeOutputMaterial')
        output.location = (300, 0)
        bsdf.location = (0, 0)
        links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])

    if 'Base Color' in bsdf.inputs:
        bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    elif 'base_color' in bsdf.inputs:
        bsdf.inputs['base_color'].default_value = (*color, 1.0)

    if 'Metallic' in bsdf.inputs:
        bsdf.inputs['Metallic'].default_value = metallic
    elif 'metallic' in bsdf.inputs:
        bsdf.inputs['metallic'].default_value = metallic

    if 'Roughness' in bsdf.inputs:
        bsdf.inputs['Roughness'].default_value = roughness
    elif 'roughness' in bsdf.inputs:
        bsdf.inputs['roughness'].default_value = roughness

    if emission is not None:
        if 'Emission Color' in bsdf.inputs:
            bsdf.inputs['Emission Color'].default_value = (*emission, 1.0)
        elif 'emission_color' in bsdf.inputs:
            bsdf.inputs['emission_color'].default_value = (*emission, 1.0)

        if 'Emission Strength' in bsdf.inputs:
            bsdf.inputs['Emission Strength'].default_value = 5.0
        elif 'emission_strength' in bsdf.inputs:
            bsdf.inputs['emission_strength'].default_value = 5.0

    return mat

def add_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cube(name, location, scale, material, bevel=0.08):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    m = obj.modifiers.new("Bevel", 'BEVEL'); m.width = bevel; m.segments = 4
    obj.modifiers.new("Subdiv", 'SUBSURF').levels = 2
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cylinder(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cone(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def setup_scene(bg_color=(0.75, 0.85, 0.95), cam_location=(0, -8, 3), cam_pitch_deg=75):
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.02))
    bpy.context.active_object.data.materials.append(make_material("Ground", (0.8, 0.84, 0.8), roughness=0.9))
    bpy.ops.object.light_add(type='AREA', location=(4, -4, 6))
    bpy.context.active_object.data.energy = 900; bpy.context.active_object.data.size = 6
    bpy.ops.object.light_add(type='AREA', location=(-5, -3, 3))
    bpy.context.active_object.data.energy = 300; bpy.context.active_object.data.size = 8
    bpy.ops.object.camera_add(location=cam_location)
    cam = bpy.context.active_object
    cam.rotation_euler = (math.radians(cam_pitch_deg), 0, 0)
    cam.data.lens = 50
    bpy.context.scene.camera = cam
    world = bpy.data.worlds[0]
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (*bg_color, 1.0)

def render(filepath):
    scene = bpy.context.scene
    try:
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)

clear_scene()

# материалы
ORANGE_FUR = make_material("Orange_Fur", (0.92, 0.62, 0.32), roughness=0.75)
WHITE_FUR = make_material("White_Fur", (0.96, 0.96, 0.98), roughness=0.75)
PINK_INNER = make_material("Pink_Inner", (0.97, 0.68, 0.78), roughness=0.65)
GREEN_EYES = make_material("Green_Eyes", (0.2, 0.7, 0.3), roughness=0.2, emission=(0.15, 0.6, 0.25))
BLACK_MAT = make_material("Black_Details", (0.03, 0.03, 0.03), roughness=0.3)

# котик

add_cube("Cat_Body_Main", (0, 0, 0.6), (1.4, 0.7, 0.9), ORANGE_FUR, bevel=0.1)

add_cube("Cat_Belly", (0, -0.38, 0.65), (0.9, 0.15, 0.5), WHITE_FUR, bevel=0.06)

add_cube("Cat_Rump", (0.9, 0, 0.65), (0.6, 0.65, 0.85), ORANGE_FUR, bevel=0.08)

add_cube("Cat_Head", (-1.1, 0, 0.85), (0.65, 0.6, 0.65), ORANGE_FUR, bevel=0.08)

add_cube("Cat_Muzzle", (-1.1, -0.32, 0.78), (0.45, 0.12, 0.35), WHITE_FUR, bevel=0.05)

add_cube("Cat_Ear_L", (-1.25, 0.25, 1.35), (0.15, 0.08, 0.25), ORANGE_FUR, bevel=0.04)
add_cube("Cat_Ear_L_Inner", (-1.25, 0.22, 1.32), (0.1, 0.06, 0.2), PINK_INNER, bevel=0.03)

add_cube("Cat_Ear_R", (-0.95, 0.25, 1.35), (0.15, 0.08, 0.25), ORANGE_FUR, bevel=0.04)
add_cube("Cat_Ear_R_Inner", (-0.95, 0.22, 1.32), (0.1, 0.06, 0.2), PINK_INNER, bevel=0.03)

add_cube("Cat_Eye_L", (-1.22, -0.28, 1.0), (0.12, 0.08, 0.12), GREEN_EYES, bevel=0.03)
add_cube("Cat_Pupil_L", (-1.22, -0.31, 1.02), (0.06, 0.06, 0.06), BLACK_MAT, bevel=0.02)

add_cube("Cat_Eye_R", (-0.98, -0.28, 1.0), (0.12, 0.08, 0.12), GREEN_EYES, bevel=0.03)
add_cube("Cat_Pupil_R", (-0.98, -0.31, 1.02), (0.06, 0.06, 0.06), BLACK_MAT, bevel=0.02)

add_cube("Cat_Highlight_L", (-1.24, -0.3, 1.04), (0.04, 0.04, 0.04), WHITE_FUR, bevel=0.01)
add_cube("Cat_Highlight_R", (-1.0, -0.3, 1.04), (0.04, 0.04, 0.04), WHITE_FUR, bevel=0.01)

add_cube("Cat_Nose", (-1.1, -0.38, 0.92), (0.08, 0.06, 0.06), PINK_INNER, bevel=0.02)

add_cube("Cat_Mouth", (-1.1, -0.42, 0.88), (0.06, 0.04, 0.04), BLACK_MAT, bevel=0.015)

add_cylinder("Cat_Whisker_L1", (-1.25, -0.42, 0.9), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(10), math.radians(-45)))
add_cylinder("Cat_Whisker_L2", (-1.26, -0.45, 0.87), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(0), math.radians(-40)))
add_cylinder("Cat_Whisker_L3", (-1.25, -0.48, 0.84), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(-10), math.radians(-35)))

add_cylinder("Cat_Whisker_R1", (-0.95, -0.42, 0.9), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(-10), math.radians(45)))
add_cylinder("Cat_Whisker_R2", (-0.94, -0.45, 0.87), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(0), math.radians(40)))
add_cylinder("Cat_Whisker_R3", (-0.95, -0.48, 0.84), 0.012, 0.35, WHITE_FUR,
             rotation=(0, math.radians(10), math.radians(35)))

add_cube("Cat_Paw_L", (-0.5, -0.35, 0.35), (0.25, 0.18, 0.22), ORANGE_FUR, bevel=0.05)
add_cube("Cat_PawTip_L", (-0.5, -0.42, 0.28), (0.18, 0.12, 0.16), WHITE_FUR, bevel=0.04)

add_cube("Cat_Paw_R", (-0.5, 0.35, 0.35), (0.25, 0.18, 0.22), ORANGE_FUR, bevel=0.05)
add_cube("Cat_PawTip_R", (-0.5, 0.42, 0.28), (0.18, 0.12, 0.16), WHITE_FUR, bevel=0.04)

add_cube("Cat_Foot_L", (0.7, -0.32, 0.3), (0.22, 0.16, 0.25), ORANGE_FUR, bevel=0.05)
add_cube("Cat_FootTip_L", (0.7, -0.38, 0.22), (0.15, 0.11, 0.18), WHITE_FUR, bevel=0.04)

add_cube("Cat_Foot_R", (0.7, 0.32, 0.3), (0.22, 0.16, 0.25), ORANGE_FUR, bevel=0.05)
add_cube("Cat_FootTip_R", (0.7, 0.38, 0.22), (0.15, 0.11, 0.18), WHITE_FUR, bevel=0.04)

add_cube("Cat_Tail_Base", (1.3, 0.3, 0.7), (0.18, 0.18, 0.35), ORANGE_FUR, bevel=0.05)
add_cube("Cat_Tail_Middle", (1.5, 0.6, 0.85), (0.15, 0.15, 0.4), ORANGE_FUR, bevel=0.05,
         )
tail_mid = bpy.data.objects["Cat_Tail_Middle"]
tail_mid.rotation_euler = (0, 0, math.radians(30))

add_cube("Cat_Tail_Tip", (1.65, 0.95, 1.0), (0.13, 0.13, 0.3), ORANGE_FUR, bevel=0.04)
tail_tip = bpy.data.objects["Cat_Tail_Tip"]
tail_tip.rotation_euler = (0, 0, math.radians(45))

add_cube("Cat_TailStripe_1", (1.38, 0.42, 0.78), (0.19, 0.19, 0.08), BLACK_MAT, bevel=0.02)
add_cube("Cat_TailStripe_2", (1.55, 0.68, 0.92), (0.16, 0.16, 0.08), BLACK_MAT, bevel=0.02)
tail_s2 = bpy.data.objects["Cat_TailStripe_2"]
tail_s2.rotation_euler = (0, 0, math.radians(30))

add_cube("Cat_Stripe_1", (-0.3, 0.38, 1.15), (0.3, 0.08, 0.15), BLACK_MAT, bevel=0.03)
add_cube("Cat_Stripe_2", (0.2, 0.38, 1.15), (0.3, 0.08, 0.15), BLACK_MAT, bevel=0.03)
add_cube("Cat_Stripe_3", (0.7, 0.38, 1.15), (0.3, 0.08, 0.15), BLACK_MAT, bevel=0.03)

add_cube("Cat_HeadStripe_1", (-1.1, 0.28, 1.25), (0.08, 0.08, 0.12), BLACK_MAT, bevel=0.02)
add_cube("Cat_HeadStripe_2", (-1.1, 0.15, 1.28), (0.08, 0.08, 0.12), BLACK_MAT, bevel=0.02)
add_cube("Cat_HeadStripe_3", (-1.1, 0.02, 1.25), (0.08, 0.08, 0.12), BLACK_MAT, bevel=0.02)

setup_scene(bg_color=(0.88, 0.92, 0.96))
render("/tmp/cat_lying_down.png")
print("Объектов в сцене:", len(bpy.data.objects))
```

![Зайчик](images/zaich_1.png)

```python
import bpy
import math

# вспомогательные функции
def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.materials):
        for b in list(coll):
            coll.remove(b)

def make_material(name, color, metallic=0.0, roughness=0.6, emission=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True

    bsdf = None
    for node in mat.node_tree.nodes:
        if node.type == 'BSDF_PRINCIPLED':
            bsdf = node
            break

    if bsdf is None:
        bsdf = mat.node_tree.nodes.new('ShaderNodeBsdfPrincipled')

    if "Base Color" in bsdf.inputs:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    if "Metallic" in bsdf.inputs:
        bsdf.inputs["Metallic"].default_value = metallic
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = roughness

    if emission is not None:
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = 5.0

    return mat

def add_sphere(name, location, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cube(name, location, scale, material, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    m = obj.modifiers.new("Bevel", 'BEVEL'); m.width = bevel; m.segments = 3
    obj.modifiers.new("Subdiv", 'SUBSURF').levels = 1
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cylinder(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def add_cone(name, location, radius, depth, material, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = rotation
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(material)
    return obj

def setup_scene(bg_color=(0.75, 0.85, 0.95), cam_location=(0, -7.5, 2.3), cam_pitch_deg=83):
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.02))
    bpy.context.active_object.data.materials.append(make_material("Ground", (0.8, 0.84, 0.8), roughness=0.9))

    bpy.ops.object.light_add(type='AREA', location=(4, -4, 6))
    bpy.context.active_object.data.energy = 900
    bpy.context.active_object.data.size = 6

    bpy.ops.object.light_add(type='AREA', location=(-5, -3, 3))
    bpy.context.active_object.data.energy = 300
    bpy.context.active_object.data.size = 8

    bpy.ops.object.camera_add(location=cam_location)
    cam = bpy.context.active_object
    cam.rotation_euler = (math.radians(cam_pitch_deg), 0, 0)
    cam.data.lens = 52
    bpy.context.scene.camera = cam

    world = bpy.data.worlds[0]
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (*bg_color, 1.0)

def render(filepath):
    scene = bpy.context.scene
    try:
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)

clear_scene()

# материалы
WHITE = make_material("White_Fur", (0.95, 0.95, 0.97), roughness=0.8)
PINK = make_material("Pink_Details", (1.0, 0.75, 0.85), roughness=0.7)
BLACK = make_material("Black_Eyes", (0.05, 0.05, 0.05), roughness=0.2)

# зайчик

body = add_sphere("Body", (0, 0, 0.8), (1.0, 1.0, 1.1), WHITE)
body.modifiers.new("Subdiv", 'SUBSURF').levels = 2

head = add_sphere("Head", (0, 0, 2.0), (0.85, 0.85, 0.8), WHITE)
head.modifiers.new("Subdiv", 'SUBSURF').levels = 2

ear_l = add_sphere("Ear_L_Outer", (0.35, -0.1, 2.5), (0.35, 0.35, 0.9), WHITE)
ear_l.rotation_euler = (math.radians(-15), 0, math.radians(-10))

ear_r = add_sphere("Ear_R_Outer", (-0.35, -0.1, 2.5), (0.35, 0.35, 0.9), WHITE)
ear_r.rotation_euler = (math.radians(-15), 0, math.radians(10))

add_cone("Ear_L_Inner", (0.35, -0.15, 2.55), 0.15, 0.6, PINK, rotation=(math.radians(-15), 0, math.radians(-10)))

add_cone("Ear_R_Inner", (-0.35, -0.15, 2.55), 0.15, 0.6, PINK, rotation=(math.radians(-15), 0, math.radians(10)))

add_sphere("Eye_L", (0.3, -0.85, 2.15), (0.15, 0.15, 0.15), BLACK)

add_sphere("Eye_R", (-0.3, -0.85, 2.15), (0.15, 0.15, 0.15), BLACK)

add_sphere("Nose", (0, -0.95, 1.95), (0.12, 0.1, 0.1), PINK)

add_sphere("Tail", (0, 0.95, 0.5), (0.35, 0.35, 0.35), WHITE)

add_sphere("Paw_L", (0.4, -0.6, 0.1), (0.25, 0.35, 0.2), WHITE)

add_sphere("Paw_R", (-0.4, -0.6, 0.1), (0.25, 0.35, 0.2), WHITE)

setup_scene(bg_color=(0.78, 0.88, 0.96))
render_path = "./bunny_character.png"
render(render_path)

print("Объектов в сцене:", len(bpy.data.objects))
print("Рендер сохранён в:", render_path)
```
