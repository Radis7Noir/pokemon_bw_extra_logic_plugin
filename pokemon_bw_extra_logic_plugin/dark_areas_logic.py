from worlds.pokemon_bw import PokemonBWWorld
from BaseClasses import CollectionState
from worlds.pokemon_bw.data.locations import region_connections
from worlds.pokemon_bw.data import AndExtRules as AND
from worlds.pokemon_bw.data.locations.rules import dark_cave, has_defeated_icirrus_gym


def randomized_dark_area_striaton_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Striaton Gym" not in world.dark_areas
def randomized_dark_area_nacrene_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Nacrene Gym" not in world.dark_areas
def randomized_dark_area_castelia_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Castelia Gym" not in world.dark_areas
def randomized_dark_area_nimbasa_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Nimbasa Gym" not in world.dark_areas
def randomized_dark_area_driftveil_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Driftveil Gym" not in world.dark_areas
def randomized_dark_area_mistralton_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Mistralton Gym" not in world.dark_areas
def randomized_dark_area_icirrus_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Icirrus Gym" not in world.dark_areas
def randomized_dark_area_opelucid_gym(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Opelucid Gym" not in world.dark_areas
def randomized_dark_area_dreamyard_basement(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Dreamyard Basement" not in world.dark_areas
def randomized_dark_area_wellspring_cave_1f(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Wellspring Cave 1F" not in world.dark_areas
def randomized_dark_area_wellspring_cave_b1f(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Wellspring Cave B1F" not in world.dark_areas
def randomized_dark_area_pinwheel_forest(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Pinwheel Forest" not in world.dark_areas
def randomized_dark_area_relic_castle_pre_sand(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Relic Castle Pre-Sand Room" not in world.dark_areas
def randomized_dark_area_relic_castle_post_sand(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Relic Castle Post-Sand Room" not in world.dark_areas
def randomized_dark_area_mistralton_cave(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Mistralton Cave" not in world.dark_areas
def randomized_dark_area_guidance_chamber(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Guidance Chamber" not in world.dark_areas
def randomized_dark_area_chargestone_cave(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Chargestone Cave" not in world.dark_areas
def randomized_dark_area_celestial_tower(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Celestial Tower" not in world.dark_areas
def randomized_dark_area_twist_mountain(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Twist Mountain" not in world.dark_areas
def randomized_dark_area_dragonspiral_tower(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Dragonspiral Tower" not in world.dark_areas
def randomized_dark_area_challengers_cave(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Challengers Cave" not in world.dark_areas
def randomized_dark_area_victory_road(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Victory Road" not in world.dark_areas
def randomized_dark_area_giant_chasm(state: CollectionState, world: "PokemonBWWorld") -> bool:
    return dark_cave(state, world) or "Giant Chasm" not in world.dark_areas


def stage_init(cls):
    # Gyms
    for connection in region_connections.connections:
        if connection.region_1 == "Striaton City Near Gym" and connection.region_2 == "Striaton Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_striaton_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Nacrene Museum" and connection.region_2 == "Nacrene Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_nacrene_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Castelia Gym Entrance" and connection.region_2 == "Castelia Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_castelia_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Nimbasa City Park" and connection.region_2 == "Nimbasa Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_nimbasa_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Driftveil City Near Gym" and connection.region_2 == "Driftveil Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_driftveil_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton City Near Gym" and connection.region_2 == "Mistralton Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_mistralton_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Icirrus City" and connection.region_2 == "Icirrus Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_icirrus_gym, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Opelucid City Near Gym" and connection.region_2 == "Opelucid Gym":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_opelucid_gym, connection.rule)
            ))
            break


    # Dreamyard Basement
    for connection in region_connections.connections:
        if connection.region_1 == "Dreamyard North East" and connection.region_2 == "Dreamyard Basement":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_dreamyard_basement, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Dreamyard Basement" and connection.region_2 == "Dreamyard South":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_dreamyard_basement, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Dreamyard South" and connection.region_2 == "Dreamyard Basement North West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_dreamyard_basement, connection.rule)
            ))
            break


    # Wellspring Cave
    for connection in region_connections.connections:
        if connection.region_1 == "Route 3 North" and connection.region_2 == "Wellspring Cave Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_wellspring_cave_1f, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Wellspring Cave Inner" and connection.region_2 == "Wellspring Cave B1F Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_wellspring_cave_1f, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Wellspring Cave B1F Entrance" and connection.region_2 == "Wellspring Cave B1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_wellspring_cave_b1f
            ))
            break


    # Pinwheel Forest
    for connection in region_connections.connections:
        if connection.region_1 == "Pinwheel Forest Outside" and connection.region_2 == "Pinwheel Forest South":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_pinwheel_forest, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Pinwheel Forest North East" and connection.region_2 == "Rumination Field":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_pinwheel_forest, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Pinwheel Forest North" and connection.region_2 == "Skyarrow Bridge Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_pinwheel_forest, connection.rule)
            ))
            break


    # Relic Castle
    for connection in region_connections.connections:
        if connection.region_1 == "Desert Resort" and connection.region_2 == "Relic Castle Towerside 1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B1F" and connection.region_2 == "Relic Castle Towerside 1F East":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule),
                rule_2=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Desert Resort" and connection.region_2 == "Relic Castle Castleside 1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside 1F" and connection.region_2 == "Relic Castle Castleside B1F North":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside 1F South West" and connection.region_2 == "Relic Castle Castleside B1F South":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B1F North" and connection.region_2 == "Relic Castle Castleside 1F North":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B1F South" and connection.region_2 == "Relic Castle Castleside B2F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B2F" and connection.region_2 == "Relic Castle Castleside B1F North West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B2F" and connection.region_2 == "Relic Castle Castleside B3F South":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B2F" and connection.region_2 == "Relic Castle Castleside B3F North East":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B3F South" and connection.region_2 == "Relic Castle Castleside B4F East":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B3F South" and connection.region_2 == "Relic Castle Castleside B4F South West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B3F North East" and connection.region_2 == "Relic Castle Castleside B2F North West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B4F East" and connection.region_2 == "Relic Castle Castleside B3F North West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside B4F South West" and connection.region_2 == "Relic Castle Castleside Sand Filled Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside Sand Filled Room" and connection.region_2 == "Relic Castle Castleside B4F North West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=None,
                rule_2=AND(randomized_dark_area_relic_castle_pre_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside Sand Filled Room" and connection.region_2 == "Relic Castle Castleside Back Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=None,
                rule_2=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Castleside Back Room" and connection.region_2 == "Relic Castle Basement Top Right Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Right Room" and connection.region_2 == "Relic Castle Basement Below Top Right Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Right Room" and connection.region_2 == "Relic Castle Basement Right of Top Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Center Room" and connection.region_2 == "Relic Castle Basement Right of Top Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Center Room" and connection.region_2 == "Relic Castle Basement Left of Top Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Left Room" and connection.region_2 == "Relic Castle Basement Left of Top Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Left Room" and connection.region_2 == "Relic Castle Basement Front Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Top Left Room" and connection.region_2 == "Relic Castle Basement Below Top Left Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Right of Center Room" and connection.region_2 == "Relic Castle Basement Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Right of Center Room" and connection.region_2 == "Relic Castle Basement Below Top Right Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Right of Center Room" and connection.region_2 == "Relic Castle Basement Bottom Right Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Left of Center Room" and connection.region_2 == "Relic Castle Basement Below Top Left Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Left of Center Room" and connection.region_2 == "Relic Castle Basement Bottom Left Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Left of Center Room" and connection.region_2 == "Relic Castle Basement Center Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Volcarona Entrance" and connection.region_2 == "Relic Castle Basement Volcarona Room":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Volcarona Entrance" and connection.region_2 == "Relic Castle Basement Left of Volcarona Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Volcarona Entrance" and connection.region_2 == "Relic Castle Basement Right of Volcarona Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Bottom Right Room" and connection.region_2 == "Relic Castle Basement Right of Volcarona Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Basement Bottom Left Room" and connection.region_2 == "Relic Castle Basement Left of Volcarona Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside Front Room" and connection.region_2 == "Relic Castle Towerside B6F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B6F" and connection.region_2 == "Relic Castle Towerside B5F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B5F" and connection.region_2 == "Relic Castle Towerside B4F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B4F" and connection.region_2 == "Relic Castle Towerside B3F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B3F" and connection.region_2 == "Relic Castle Towerside B2F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Relic Castle Towerside B2F" and connection.region_2 == "Relic Castle Towerside B1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(randomized_dark_area_relic_castle_post_sand, connection.rule)
            ))
            break


    # Mistralton Cave
    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton Cave Very Close Entrance" and connection.region_2 == "Mistralton Cave Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_mistralton_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton Cave 1F" and connection.region_2 == "Mistralton Cave 1F Center":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=None,
                rule_2=randomized_dark_area_mistralton_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton Cave 2F West Near Stairs" and connection.region_2 == "Mistralton Cave 2F West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_mistralton_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton Cave 2F Center" and connection.region_2 == "Mistralton Cave 2F Center Near Stairs":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_mistralton_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Mistralton Cave 2F Center" and connection.region_2 == "Guidance Chamber Near Stairs":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_mistralton_cave,
                rule_2=randomized_dark_area_guidance_chamber
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Guidance Chamber Near Stairs" and connection.region_2 == "Guidance Chamber":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_guidance_chamber
            ))
            break

    # Lazy logic from here, needs to be completed later
    for connection in region_connections.connections:
        if connection.region_1 == "Chargestone Cave Entrance North" and connection.region_2 == "Chargestone Cave 1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_chargestone_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Chargestone Cave 1F North East" and connection.region_2 == "Mistralton City":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_chargestone_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Celestial Tower 1F" and connection.region_2 == "Celestial Tower 2F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_celestial_tower
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Twist Mountain Entrance Near Cave" and connection.region_2 == "Twist Mountain 3F South West":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_twist_mountain
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Twist Mountain 1F North East" and connection.region_2 == "Icirrus City":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_twist_mountain
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Dragonspiral Tower Outside West" and connection.region_2 == "Dragonspiral Tower 1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=AND(has_defeated_icirrus_gym, randomized_dark_area_dragonspiral_tower)
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Challenger's Cave 1F Near Entrance" and connection.region_2 == "Challenger's Cave 1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_challengers_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Challenger's Cave 1F" and connection.region_2 == "Challenger's Cave 1F Near Stairs":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule_2=randomized_dark_area_challengers_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Challenger's Cave B1F Near South Stairs" and connection.region_2 == "Challenger's Cave B1F":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_challengers_cave
            ))
            break


    for connection in region_connections.connections:
        if connection.region_1 == "Challenger's Cave B1F" and connection.region_2 == "Challenger's Cave B1F Near North Stairs":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule_2=randomized_dark_area_challengers_cave
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Behind Badge Gate 8" and connection.region_2 == "Victory Road Entrance":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_victory_road
            ))
            break

    for connection in region_connections.connections:
        if connection.region_1 == "Giant Chasm Outer" and connection.region_2 == "Giant Chasm Entrance Cave":
            region_connections.connections.remove(connection)
            region_connections.connections.append(connection._replace(
                rule=randomized_dark_area_giant_chasm
            ))
            break
