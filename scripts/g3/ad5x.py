"""Perfil salvo no 3MF: AD5X, bico 0,4, 0,16 mm. Valores do repositório público do OrcaSlicer (resources/profiles/Flashforge,
versão 02.04.00.17, lidos em 25/12/2026), com a herança já resolvida, mais as trocas pedidas para o G3 em OURS."""

PROCESS = {
    'print_settings_id': '0.16mm Standard @FF AD5X', 'layer_height': '0.16', 'initial_layer_print_height': '0.2', 'line_width': '0.42',
    'initial_layer_line_width': '0.50', 'outer_wall_line_width': '0.42', 'inner_wall_line_width': '0.45', 'sparse_infill_line_width': '0.45',
    'internal_solid_infill_line_width': '0.42', 'top_surface_line_width': '0.42', 'support_line_width': '0.42', 'wall_generator': 'classic',
    'wall_infill_order': 'inner wall/outer wall/infill', 'only_one_wall_top': '1', 'detect_thin_wall': '0', 'detect_overhang_wall': '1',
    'overhang_1_4_speed': '0', 'overhang_2_4_speed': '40', 'overhang_3_4_speed': '20', 'overhang_4_4_speed': '10', 'seam_position': 'aligned',
    'top_shell_layers': '5', 'top_shell_thickness': '1', 'bottom_shell_layers': '3', 'bottom_shell_thickness': '0', 'top_surface_pattern': 'monotonicline',
    'bottom_surface_pattern': 'monotonic', 'infill_direction': '45', 'infill_wall_overlap': '50%', 'infill_combination': '0', 'minimum_sparse_infill_area': '15',
    'reduce_infill_retraction': '1', 'gap_fill_target': 'topbottom', 'filter_out_gap_fill': '0.1', 'bridge_flow': '1', 'bridge_speed': '25',
    'internal_bridge_speed': '50', 'initial_layer_speed': '50', 'initial_layer_infill_speed': '80', 'outer_wall_speed': '200', 'inner_wall_speed': '300',
    'small_perimeter_speed': '50%', 'sparse_infill_speed': '330', 'internal_solid_infill_speed': '300', 'top_surface_speed': '200', 'gap_infill_speed': '200',
    'support_speed': '150', 'support_interface_speed': '80', 'travel_speed': '500', 'wipe_speed': '200', 'slow_down_layers': '1',
    'default_acceleration': '10000', 'outer_wall_acceleration': '5000', 'inner_wall_acceleration': '5000', 'top_surface_acceleration': '2000',
    'initial_layer_acceleration': '500', 'travel_acceleration': '10000', 'internal_solid_infill_acceleration': '7000', 'accel_to_decel_enable': '0',
    'support_top_z_distance': '0.14', 'support_bottom_z_distance': '0.14', 'support_interface_spacing': '0.2', 'support_interface_top_layers': '2',
    'support_interface_bottom_layers': '2', 'support_interface_pattern': 'auto', 'support_base_pattern': 'rectilinear', 'support_base_pattern_spacing': '2.5',
    'support_style': 'default', 'support_threshold_angle': '30', 'support_object_xy_distance': '0.3', 'support_on_build_plate_only': '0',
    'support_filament': '0', 'support_interface_filament': '0', 'tree_support_branch_angle': '45', 'tree_support_wall_count': '0',
    'brim_type': 'auto_brim', 'brim_width': '5', 'brim_object_gap': '0.1', 'skirt_loops': '0', 'skirt_height': '1', 'skirt_distance': '2', 'raft_layers': '0',
    'elefant_foot_compensation': '0.1', 'xy_hole_compensation': '0', 'xy_contour_compensation': '0', 'resolution': '0.012', 'enable_arc_fitting': '0',
    'exclude_object': '1', 'gcode_label_objects': '0', 'enable_prime_tower': '1', 'prime_tower_width': '45', 'wipe_tower_no_sparse_layers': '0',
    'print_sequence': 'by layer', 'spiral_mode': '0', 'ironing_type': 'no ironing', 'interface_shells': '0', 'reduce_crossing_wall': '0',
    'filename_format': '{input_filename_base}_{filament_type[0]}_{print_time}.gcode',
}
OURS = {'wall_loops': '2', 'sparse_infill_density': '15%', 'sparse_infill_pattern': 'gyroid', 'enable_support': '1', 'support_type': 'tree(auto)',
        'flush_into_support': '1', 'flush_into_infill': '0', 'flush_into_objects': '0'}
CHANGED = ['enable_support', 'sparse_infill_pattern']        # as trocas que o perfil de fábrica não traz (o resto já é o padrão)

twice = lambda v: [v, v]
MACHINE = {
    'printer_settings_id': 'Flashforge AD5X 0.4 nozzle', 'printer_model': 'Flashforge AD5X', 'printer_variant': '0.4', 'printer_technology': 'FFF',
    'gcode_flavor': 'klipper', 'printable_area': ['0x0', '220x0', '220x220', '0x220'], 'printable_height': '220', 'nozzle_diameter': ['0.4'],
    'nozzle_type': 'hardened_steel', 'nozzle_height': '4', 'min_layer_height': ['0.08'], 'max_layer_height': ['0.28'], 'single_extruder_multi_material': '1',
    'purge_in_prime_tower': '0', 'enable_filament_ramming': '0', 'extruder_clearance_height_to_lid': '130', 'extruder_clearance_height_to_rod': '26',
    'extruder_clearance_radius': '58', 'auxiliary_fan': '1', 'support_air_filtration': '1', 'support_chamber_temp_control': '1', 'support_multi_bed_types': '1',
    'retraction_length': ['2'], 'retraction_speed': ['45'], 'deretraction_speed': ['45'], 'retraction_minimum_travel': ['1'], 'retract_before_wipe': ['100%'],
    'retract_length_toolchange': ['5'], 'retract_restart_extra': ['0'], 'retract_restart_extra_toolchange': ['-3'], 'retract_when_changing_layer': ['1'],
    'retract_lift_above': ['0'], 'retract_lift_below': ['0'], 'retract_lift_enforce': ['All Surfaces'], 'travel_slope': ['3'], 'wipe': ['1'], 'wipe_distance': ['2'],
    'z_hop': ['0.4'], 'z_hop_types': ['Auto Lift'], 'z_offset': '0', 'use_relative_e_distances': '1', 'use_firmware_retraction': '0',
    'emit_machine_limits_to_gcode': '1', 'machine_max_acceleration_e': twice('5000'), 'machine_max_acceleration_extruding': twice('20000'),
    'machine_max_acceleration_retracting': twice('5000'), 'machine_max_acceleration_travel': twice('20000'), 'machine_max_acceleration_x': twice('20000'),
    'machine_max_acceleration_y': twice('20000'), 'machine_max_acceleration_z': twice('500'), 'machine_max_jerk_e': twice('2.5'), 'machine_max_jerk_x': twice('9'),
    'machine_max_jerk_y': twice('9'), 'machine_max_jerk_z': twice('3'), 'machine_max_speed_e': twice('30'), 'machine_max_speed_x': twice('600'),
    'machine_max_speed_y': twice('600'), 'machine_max_speed_z': twice('20'), 'machine_min_extruding_rate': twice('0'), 'machine_min_travel_rate': twice('0'),
    'machine_load_filament_time': '39', 'machine_unload_filament_time': '39', 'machine_tool_change_time': '0', 'machine_pause_gcode': 'M25',
    'machine_start_gcode': 'M190 S[bed_temperature_initial_layer_single]\nM109 S[nozzle_temperature_initial_layer]\nG90\nM83\nG1 Z2 F6000\n'
                           'G1 X50 Y220 Z0.25 F4800\nG1 X70 E3 F900\nG1 X200 E10 F1800\nG0 Y219.6\nG1 X130 E5 F1800\nG92 E0',
    'machine_end_gcode': 'G1 E-3 F3600\nG0 X50 Y50 F30000\nM104 S0 ; turn off temperature', 'change_filament_gcode': '',
    'before_layer_change_gcode': ';BEFORE_LAYER_CHANGE\n;[layer_z]', 'layer_change_gcode': ';AFTER_LAYER_CHANGE\n;[layer_z]',
    'default_print_profile': '0.20mm Standard @FF AD5X', 'default_filament_profile': ['Generic PLA @Flashforge'], 'thumbnails': '140x110/PNG', 'host_type': 'octoprint',
}

FILAMENT = {                                               # um valor por filamento; project.py repete para cada cor
    'filament_settings_id': 'Flashforge PLA Basic @FF AD5X', 'filament_type': 'PLA', 'filament_vendor': 'Flashforge', 'filament_ids': 'OFJ3F2jm',
    'filament_density': '1.24', 'filament_diameter': '1.75', 'filament_cost': '20', 'filament_flow_ratio': '0.98', 'filament_max_volumetric_speed': '21',
    'filament_minimal_purge_on_wipe_tower': '15', 'filament_soluble': '0', 'filament_is_support': '0', 'enable_pressure_advance': '1', 'pressure_advance': '0.0325',
    'nozzle_temperature': '210', 'nozzle_temperature_initial_layer': '215', 'nozzle_temperature_range_low': '190', 'nozzle_temperature_range_high': '230',
    'hot_plate_temp': '60', 'hot_plate_temp_initial_layer': '60', 'textured_plate_temp': '60', 'textured_plate_temp_initial_layer': '60',
    'cool_plate_temp': '45', 'cool_plate_temp_initial_layer': '45', 'eng_plate_temp': '60', 'eng_plate_temp_initial_layer': '60',
    'textured_cool_plate_temp': '45', 'textured_cool_plate_temp_initial_layer': '45', 'temperature_vitrification': '60', 'fan_min_speed': '100', 'fan_max_speed': '100',
    'fan_cooling_layer_time': '100', 'overhang_fan_speed': '100', 'overhang_fan_threshold': '50%', 'additional_cooling_fan_speed': '100',
    'support_material_interface_fan_speed': '100', 'close_fan_the_first_x_layers': '1', 'full_fan_speed_layer': '0', 'reduce_fan_stop_start_freq': '1',
    'slow_down_for_layer_cooling': '1', 'slow_down_layer_time': '8', 'slow_down_min_speed': '20',
    'filament_start_gcode': '; filament start gcode\n;right_extruder_material: PLA\n', 'filament_end_gcode': '; filament end gcode\n',
}


def settings(colors):
    """O project_settings.config inteiro para a lista de cores (#RRGGBB)."""
    n = len(colors)
    out = {'from': 'project', 'name': 'project_settings', 'version': '01.09.05.51', **PROCESS, **OURS, **MACHINE,
           **{k: [v]*n for k, v in FILAMENT.items()}, 'filament_colour': list(colors), 'curr_bed_type': 'Textured PEI Plate',
           # 280 mm³ por troca é o padrão do Orca; o cubo de purga define o multiplicador
           'flush_multiplier': '1', 'flush_volumes_vector': ['140']*2*n, 'flush_volumes_matrix': ['0' if i == j else '280' for i in range(n) for j in range(n)],
           'different_settings_to_system': [';'.join(CHANGED)]+['']*(n+1), 'inherits_group': ['']*(n+2)}
    return out
