from worlds.pokemon_bw import PokemonBWWorld
from BaseClasses import CollectionState
from worlds.pokemon_bw.data import ExtendedRule
from worlds.pokemon_bw.data.locations.rules import (can_use_cut, can_use_surf, can_use_strength, dark_cave)
from .utils import BADGES, GYMS, HMS, TMS


def can_use_rock_smash(state, world):
    return (state.has("TM94 Rock Smash", world.player)
            and (world.hm_without_teaching or state.has_any(world.rock_smash_species, world.player))
            and (state.has("Basic Badge", world.player) or not world.hm_badge_requirement))

def cut_with_trio_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return (((old_rule(state, world) and not world.hm_without_teaching) or (state.has("HM01 Cut", world.player) and world.hm_without_teaching))
            and (state.has("Trio Badge", world.player) or not world.hm_badge_requirement))

def surf_with_quake_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return (((old_rule(state, world) and not world.hm_without_teaching) or (state.has("HM03 Surf", world.player) and world.hm_without_teaching))
            and (state.has("Quake Badge", world.player) or not world.hm_badge_requirement))

def strength_with_bolt_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return (((old_rule(state, world) and not world.hm_without_teaching) or (state.has("HM04 Strength", world.player) and world.hm_without_teaching))
            and (state.has("Bolt Badge", world.player) or not world.hm_badge_requirement))

def waterfall_with_freeze_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return (((old_rule(state, world) and not world.hm_without_teaching) or (state.has("HM05 Waterfall", world.player) and can_use_surf(state, world) and world.hm_without_teaching))
            and (state.has("Freeze Badge", world.player) or not world.hm_badge_requirement))

def dive_with_legend_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return (((old_rule(state, world) and not world.hm_without_teaching) or (state.has("HM06 Dive", world.player) and can_use_surf(state, world) and world.hm_without_teaching))
            and (state.has("Legend Badge", world.player) or not world.hm_badge_requirement))

def can_set_or_start_winter(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Winter" and state.has("Winter", world.player))

def can_set_or_start_autumn(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Autumn" and state.has("Autumn", world.player))

def can_set_or_start_summer(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Summer" and state.has("Summer", world.player))

def can_set_or_start_spring(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.starting_season == "Spring" and (world.options.season_control == "changeable" or (world.options.season_control == "randomized" and state.has("Spring", world.player))))

def can_set_or_start_other_than_winter(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.starting_season != "Winter" and (world.options.season_control == "changeable" or (world.options.season_control == "randomized" and state.has(world.starting_season, world.player))))

def encounter_can_set_or_start_spring(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.starting_season == "Spring" and (world.options.season_control == "changeable" or (world.options.season_control == "randomized" and state.has("Spring", world.player))))

def encounter_can_set_or_start_summer(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Summer" and state.has("Summer", world.player))

def encounter_can_set_or_start_autumn(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Autumn" and state.has("Autumn", world.player))

def encounter_can_set_or_start_winter(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.options.season_control == "randomized" and world.starting_season == "Winter" and state.has("Winter", world.player))

def route_8_with_starting_season(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
    return old_rule(state, world) or (world.starting_season != "Winter" and (world.options.season_control == "changeable" or
                                                                             (world.options.season_control == "randomized" and state.has(world.starting_season, world.player))))


def tm_requirement_enabled(world: "PokemonBWWorld") -> bool:
    if "TMs" in world.badge_gates_requirement:
        return True
    if "TMs" in world.pokemon_league_requirement:
        return True
    if "TMs" in world.cynthia_requirement:
        return True
    return False

def can_defeat_cynthia(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.cynthia_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.cynthia_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.cynthia_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.cynthia_tms):
        return False
    if "Ghetsis" in world.cynthia_requirement and not state.has("[Event] Defeating Ghetsis", world.player):
        return False
    return True

def badge_gate_1_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Trio Badge", world.player):
        return False
    return True

def badge_gate_2_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Basic Badge", world.player):
        return False
    return True

def badge_gate_3_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Insect Badge", world.player):
        return False
    return True

def badge_gate_4_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Bolt Badge", world.player):
        return False
    return True

def badge_gate_5_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Quake Badge", world.player):
        return False
    return True

def badge_gate_6_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Jet Badge", world.player):
        return False
    return True

def badge_gate_7_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Freeze Badge", world.player):
        return False
    return True

def badge_gate_8_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.badge_gates_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.badge_gates_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.badge_gates_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.badge_gates_tms):    
        return False
    if not world.badge_gates_requirement and not state.has("Legend Badge", world.player):
        return False
    return True

def pokemon_league_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not state.has_from_list_unique(BADGES, world.player, world.pokemon_league_badges):
        return False
    if not state.has_from_list_unique(GYMS, world.player, world.pokemon_league_gyms):
        return False
    if not state.has_from_list_unique(HMS, world.player, world.pokemon_league_hms):
        return False
    if not state.has_from_list_unique(TMS, world.player, world.pokemon_league_tms):    
        return False
    return True

def has_liberty_pass_and_ss_ticket(state: CollectionState, world: "PokemonBWWorld") -> bool:
        return state.has("Liberty Pass", world.player) and state.has("S.S. Ticket", world.player)

def has_encountered_victini(state: CollectionState, world: "PokemonBWWorld") -> bool:
        return state.has("[Event] Encounter Victini", world.player)

def pinwheel_forest_grunts_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "loot_sack" in world.pinwheel_forest_access and "or" not in world.pinwheel_forest_access:
        return state.has("Loot Sack", world.player)
    if "lenora" in world.pinwheel_forest_access:
        return state.has("Loot Sack", world.player) or state.has("[Event] Defeating leader Lenora", world.player)
    if "cut" in world.pinwheel_forest_access:
        return True

def pinwheel_forest_east_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "cut" in world.pinwheel_forest_access:
        return state.has("Loot Sack", world.player)
    return True

def pinwheel_forest_bridges_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return ("loot_sack" in world.pinwheel_forest_access and "cut" not in world.pinwheel_forest_access) or can_use_cut(state, world)

def pinwheel_forest_twins_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return ("loot_sack" in world.pinwheel_forest_access and "cut" not in world.pinwheel_forest_access) or state.has("Loot Sack", world.player)

def giant_chasm_trees_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if world.giant_chasm_cut_trees:
        return can_use_cut(state, world)
    return True

def add_cave_connection_enabled(world: "PokemonBWWorld") -> bool:
    if not world.add_cave_connection:
        return False
    return True

def dreamyard_basement_rocks_enabled(world: "PokemonBWWorld") -> bool:
    if not world.dreamyard_basement_rocks:
        return False
    return True

def cave_connection_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if not can_use_rock_smash(state, world):
        return False
    if any(area in world.dark_areas for area in ("Wellspring Cave 1F", "Challengers Cave")):
        return dark_cave(state, world)
    return True

def cave_connection_item_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if world.add_cave_connection:
        return can_use_rock_smash(state, world)
    return True

def add_pass_enabled(world: "PokemonBWWorld") -> bool:
    if not world.add_pass:
        return False
    return True

def add_ss_ticket_enabled(world: "PokemonBWWorld") -> bool:
    if not world.add_ss_ticket:
        return False
    return True

def dragonspiral_tower_2f_boulder_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if world.dragonspiral_tower_extra_boulder:
        return can_use_strength(state, world)
    return True

def dreamyard_boulder_north_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "north" in world.dreamyard_boulder:
        return can_use_strength(state, world)
    return False

def dreamyard_boulder_south_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "north" not in world.dreamyard_boulder:
        return can_use_strength(state, world)
    return False

def dreamyard_basement_rocks_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if world.dreamyard_basement_rocks:
        return can_use_rock_smash(state, world)
    return True

def route_13_boulder_east_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "boulder" not in world.route_13_roadblocks:
        return can_use_strength(state, world)
    return False

def route_13_boulder_west_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "boulder" in world.route_13_roadblocks:
        return can_use_strength(state, world)
    return False

def route_13_rocks_enabled(world: "PokemonBWWorld") -> bool:
    if "rocks" not in world.route_13_roadblocks:
        return False
    return True

def route_13_rocks_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "rocks" in world.route_13_roadblocks:
        return can_use_rock_smash(state, world)
    return True

def route_13_wingulls_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "wingulls" in world.route_13_roadblocks:
        return can_use_surf(state, world)
    return True

def victory_road_4f_boulder_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
    if "strength_required" in world.victory_road_4f_boulder:
        return can_use_strength(state, world)
    return True

def randomized_dark_area_dragonspiral_tower(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Dragonspiral Tower" not in world.dark_areas

def randomized_dark_area_victory_road(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Victory Road" not in world.dark_areas

def randomized_dark_area_wellspring_cave_1f(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Wellspring Cave 1F" not in world.dark_areas