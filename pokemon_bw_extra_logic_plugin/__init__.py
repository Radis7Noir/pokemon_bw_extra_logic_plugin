# Do not change anything about these imports unless you know what you do
import pkgutil
from typing import TYPE_CHECKING
from zipfile import ZipFile
if __name__ == '__main__':
    from data.api import PluginProtocol
else:
    from .data.api import PluginProtocol
try:
    from BaseClasses import ItemClassification, CollectionState
    if TYPE_CHECKING:
        from worlds.pokemon_bw.ndspy.rom import NintendoDSRom
        from worlds.pokemon_bw.rom import PokemonBWPatch
        from worlds.pokemon_bw.items import PokemonBWItem
        from worlds.pokemon_bw.locations import PokemonBWLocation
        from worlds.pokemon_bw.data import SpeciesData, ExtendedRule
        from worlds.pokemon_bw import PokemonBWWorld
    from worlds.pokemon_bw.plugins._dev import DEV
except ImportError:
    DEV = False


class Plugin(PluginProtocol):

    name = "Pokemon BW Extra Logic Plugin"
    domain = "extra_logic"
    version = "2.0.2"
    author = "RadisNoir"

    @classmethod
    def stage_init(cls):
        from worlds.pokemon_bw.data.locations.encounters.region_connections import connections as enc_connections
        from worlds.pokemon_bw.data import RegionData, RegionConnectionData, StaticEncounterData
        from worlds.pokemon_bw.data.locations import regions, region_connections
        from worlds.pokemon_bw.data.locations.ingame_items import other, overworld_items, hidden_items
        from worlds.pokemon_bw.data.locations.encounters import static
        from worlds.pokemon_bw.data.locations.story_events import table as story_events_table
        from worlds.pokemon_bw.data.trainers.data import table as trainer_table
        from worlds.pokemon_bw.data import AndExtRules as AND, OrExtRules as OR
        from worlds.pokemon_bw.data.locations.rules import (can_use_cut, can_use_surf, can_use_strength,
                                                            can_use_waterfall, can_use_dive, has_liberty_pass,
                                                            can_set_winter, can_set_autumn, can_set_summer,
                                                            can_set_spring, can_set_other_than_winter,
                                                            encounter_can_set_spring, encounter_can_set_summer,
                                                            encounter_can_set_autumn, encounter_can_set_winter,
                                                            has_helped_man_nimbasa, route_8_logic,
                                                            has_defeated_striaton_gym, has_defeated_nacrene_gym,
                                                            has_defeated_castelia_gym, has_defeated_nimbasa_gym,
                                                            has_defeated_driftveil_gym, has_defeated_mistralton_gym,
                                                            has_defeated_opelucid_gym)
        from .dark_areas_logic import stage_init as dark_areas_stage_init
        from .utils import TOWN_LIST, HOUSES_CONNECTIONS, STARTING_HOUSES
        from .rules import (can_use_rock_smash, cut_with_trio_badge, surf_with_quake_badge, strength_with_bolt_badge,
                            waterfall_with_freeze_badge, dive_with_legend_badge, can_defeat_cynthia,
                            has_liberty_pass_and_ss_ticket, has_encountered_victini, pinwheel_forest_grunts_rule,
                            pinwheel_forest_bridges_rule, pinwheel_forest_twins_rule, giant_chasm_trees_rule,
                            add_cave_connection_enabled, cave_connection_rule, cave_connection_item_rule, add_pass_enabled,
                            add_ss_ticket_enabled, dragonspiral_tower_2f_boulder_rule, dreamyard_boulder_north_rule,
                            dreamyard_boulder_south_rule, dreamyard_basement_rocks_rule, dreamyard_basement_rocks_enabled,
                            route_13_rocks_rule, route_13_boulder_west_rule, route_13_boulder_east_rule, route_13_rocks_enabled,
                            route_13_wingulls_rule, victory_road_4f_boulder_rule, randomized_dark_area_dragonspiral_tower,
                            randomized_dark_area_victory_road, randomized_dark_area_wellspring_cave_1f, can_set_or_start_winter,
                            can_set_or_start_autumn, can_set_or_start_summer, can_set_or_start_spring, can_set_or_start_other_than_winter,
                            encounter_can_set_or_start_spring, encounter_can_set_or_start_summer, encounter_can_set_or_start_autumn,
                            encounter_can_set_or_start_winter, route_8_with_starting_season, pinwheel_forest_east_rule,
                            badge_gate_1_rule, badge_gate_2_rule, badge_gate_3_rule, badge_gate_4_rule, badge_gate_5_rule,
                            badge_gate_6_rule, badge_gate_7_rule, badge_gate_8_rule, pokemon_league_rule)

        # Always On
        other.table["Nuvema Town - Item #2 from Mom"] = other.table["Nuvema Town - Item #2 from Mom"]._replace(region="Player's House")
        other.table["Route 3 - Item from girl after Wellspring Cave #1"] = other.table["Route 3 - Item from girl after Wellspring Cave #1"]._replace(rule=randomized_dark_area_wellspring_cave_1f)
        other.table["Route 3 - Item from girl after Wellspring Cave #2"] = other.table["Route 3 - Item from girl after Wellspring Cave #2"]._replace(rule=randomized_dark_area_wellspring_cave_1f)
        other.table["Route 3 - Item from girl after Wellspring Cave #3"] = other.table["Route 3 - Item from girl after Wellspring Cave #3"]._replace(rule=randomized_dark_area_wellspring_cave_1f)

        # Rule Edits
        cls.modify_rule(can_use_cut, cut_with_trio_badge)
        cls.modify_rule(can_use_surf, surf_with_quake_badge)
        cls.modify_rule(can_use_strength, strength_with_bolt_badge)
        cls.modify_rule(can_use_waterfall, waterfall_with_freeze_badge)
        cls.modify_rule(can_use_dive, dive_with_legend_badge)
        cls.modify_rule(can_set_winter, can_set_or_start_winter)
        cls.modify_rule(can_set_autumn, can_set_or_start_autumn)
        cls.modify_rule(can_set_summer, can_set_or_start_summer)
        cls.modify_rule(can_set_spring, can_set_or_start_spring)
        cls.modify_rule(can_set_other_than_winter, can_set_or_start_other_than_winter)
        cls.modify_rule(encounter_can_set_spring, encounter_can_set_or_start_spring)
        cls.modify_rule(encounter_can_set_summer, encounter_can_set_or_start_summer)
        cls.modify_rule(encounter_can_set_autumn, encounter_can_set_or_start_autumn)
        cls.modify_rule(encounter_can_set_winter, encounter_can_set_or_start_winter)
        cls.modify_rule(route_8_logic, route_8_with_starting_season)


        # Randomize Starting Town
        def get_starting_town_inclusion_rule(t: str) -> "Callable[[PokemonBWWorld], bool]":
            return lambda world: world.starting_town == t

        for connection in region_connections.connections:
            if connection.region_1 == "Player's House":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(
                    inclusion_rule=get_starting_town_inclusion_rule("Nuvema Town")
                ))
                break

        for town, warp_id in TOWN_LIST.items():
            if town == "Nuvema Town":
                continue
            region_connections.connections.append(RegionConnectionData(
                "Player's House", town, "Door",
                (0, warp_id),
                town + " [starting town entrance]",
                fixed=True,
                inclusion_rule=get_starting_town_inclusion_rule(town)
            ))

        def get_relocated_house_town_inclusion_rule(t: str) -> "Callable[[PokemonBWWorld], bool]":
            return lambda world: world.starting_town != t

        for town, house in HOUSES_CONNECTIONS.items():
            if town == "Nuvema Town":
                continue
            for connection in region_connections.connections:
                if connection.region_1 == town and connection.region_2 == house:
                    region_connections.connections.remove(connection)
                    region_connections.connections.append(connection._replace(
                        inclusion_rule=get_relocated_house_town_inclusion_rule(town)
                    ))
                    break

        for town, house in HOUSES_CONNECTIONS.items():
            if town == "Nuvema Town":
                continue
            region_connections.connections.append(RegionConnectionData(
                "Nuvema Town", house, "Door",
                (0, (1, 0, 2) if town == "Mistralton City" else STARTING_HOUSES[town][3]),
                house + " [re-located house entrance]",
                fixed=True,
                inclusion_rule=get_starting_town_inclusion_rule(town)
            ))


        # Badge Gates Requirement
        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 1" and connection.region_2 == "Behind Badge Gate 1":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_1_rule,
                                        rule_2=badge_gate_1_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 2" and connection.region_2 == "Behind Badge Gate 2":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_2_rule,
                                        rule_2=badge_gate_2_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 3" and connection.region_2 == "Behind Badge Gate 3":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_3_rule,
                                        rule_2=badge_gate_3_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 4" and connection.region_2 == "Behind Badge Gate 4":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_4_rule,
                                        rule_2=badge_gate_4_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 5" and connection.region_2 == "Behind Badge Gate 5":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_5_rule,
                                        rule_2=badge_gate_5_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 6" and connection.region_2 == "Behind Badge Gate 6":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_6_rule,
                                        rule_2=badge_gate_6_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 7" and connection.region_2 == "Behind Badge Gate 7":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_7_rule,
                                        rule_2=badge_gate_7_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Badge Gate 8" and connection.region_2 == "Behind Badge Gate 8":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=badge_gate_8_rule,
                                        rule_2=badge_gate_8_rule))
                break

        # Pokémon League Requirement
        for connection in region_connections.connections:
            if connection.region_1 == "Pokémon League Outside" and connection.region_2 == "Pokémon League Main Hall":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=pokemon_league_rule))
                break

        # Cynthia Requirement
        for event in story_events_table:
            if event.name == "Defeating Cynthia":
                story_events_table.remove(event)
                story_events_table.append(event._replace(access_rule=can_defeat_cynthia))
                break

        # add_item Roadblocks
        region_connections.connections.append(RegionConnectionData(
            "Wellspring Cave Entrance", "Challenger's Cave B1F", "Virtual", (), "Cave to Cave Warp",
            rule=cave_connection_rule,
            inclusion_rule=add_cave_connection_enabled,
            one_way=False,
            fixed=True
        ))

        overworld_items.table["Wellspring Cave - 1F north east item"] = overworld_items.table["Wellspring Cave - 1F north east item"]._replace(rule=cave_connection_item_rule)
        hidden_items.table["Wellspring Cave - 1F hidden item #1"] = hidden_items.table["Wellspring Cave - 1F hidden item #1"]._replace(rule=cave_connection_item_rule)
        overworld_items.table["Challenger's Cave - B1F south item"] = overworld_items.table["Challenger's Cave - B1F south item"]._replace(rule=cave_connection_item_rule)


        region_connections.connections.append(RegionConnectionData(
            "Mistralton City", "Village Bridge", "Virtual", (), "Flying with Maglev Pass",
            rule=lambda state, world: state.has("Maglev Pass", world.player),
            inclusion_rule=add_pass_enabled,
            one_way=False,
            fixed=True
        ))

        region_connections.connections.append(RegionConnectionData(
            "Liberty Garden", "P2 Laboratory Outside", "Virtual", (), "Sailing with Liberty Pass",
            rule=has_liberty_pass,
            inclusion_rule=add_ss_ticket_enabled,
            one_way=False,
            fixed=True
        ))

        region_connections.connections.append(RegionConnectionData(
            "Liberty Garden", "Undella Town", "Virtual", (), "Sailing with Liberty Pass and S.S. Ticket",
            rule=AND(has_liberty_pass_and_ss_ticket, has_encountered_victini),
            rule_2=has_liberty_pass_and_ss_ticket,
            inclusion_rule=lambda world: world.add_ss_ticket,
            one_way=False,
            fixed=True
        ))


        # Post-Gym Locations for Dark Areas

        # Striaton Gym
        for connection in region_connections.connections:
            if connection.region_1 == "Striaton City East Upper House 1F" and connection.region_2 == "Striaton City East Upper House 2F":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(rule=has_defeated_striaton_gym))
                break
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Grunt" and t_data.region == "Dreamyard North West":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_striaton_gym)

        # Nacrene Gym
        other.table["Nacrene City - Item from Bianca"] = other.table["Nacrene City - Item from Bianca"]._replace(rule=has_defeated_nacrene_gym)

        # Castelia Gym
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Bianca" and t_data.region == "Castelia Gate":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_castelia_gym)
            if t_data.name == "Cheren" and t_data.region == "Route 4 South":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_castelia_gym)

        # Nimbasa Gym
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Cheren" and t_data.region == "Route 5":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_nimbasa_gym)

        # Driftveil Gym
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Bianca" and t_data.region == "Driftveil City":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_driftveil_gym)

        # Mistralton Gym
        overworld_items.table["Mistralton City - Appearing item at south end of runway"] = overworld_items.table["Mistralton City - Appearing item at south end of runway"]._replace(rule=has_defeated_mistralton_gym)
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Cheren" and t_data.region == "Twist Mountain Entrance":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_mistralton_gym)

        # Opelucid Gym
        other.table["Opelucid City - Item from Professor Juniper"] = other.table["Opelucid City - Item from Professor Juniper"]._replace(rule=has_defeated_opelucid_gym)
        other.table["Route 10 - Item from Bianca #1"] = other.table["Route 10 - Item from Bianca #1"]._replace(rule=has_defeated_opelucid_gym)
        other.table["Route 10 - Item from Bianca #2"] = other.table["Route 10 - Item from Bianca #2"]._replace(rule=has_defeated_opelucid_gym)
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Cheren" and t_data.region == "Route 10":
                trainer_table[trainer_id] = t_data._replace(access_rule=has_defeated_opelucid_gym)
        for event in story_events_table:
            if event.name == "Heard weather warning route 10 gate":
                story_events_table.remove(event)
                story_events_table.append(event._replace(access_rule=has_defeated_opelucid_gym))
                break


        # Pinwheel Forest Access
        regions.region_list["Pinwheel Forest Center South"] = RegionData(
            "Dungeon", 155, True, full_map=False, inclusion_rule=None
        )
        regions.region_list["Pinwheel Forest Center North"] = RegionData(
            "Dungeon", 155, True, full_map=False, inclusion_rule=None
        )

        for connection in region_connections.connections:
            if connection.region_1 == "Pinwheel Forest South" and connection.region_2 == "Pinwheel Forest West":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Pinwheel Forest Center South", 
                                                                          rule=pinwheel_forest_grunts_rule))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Pinwheel Forest West" and connection.region_2 == "Pinwheel Forest North":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(region_1="Pinwheel Forest Center North"))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Pinwheel Forest West" and connection.region_2 == "Pinwheel Forest East":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(region_1="Pinwheel Forest Center North",
                                        rule=AND(has_helped_man_nimbasa, pinwheel_forest_east_rule),
                                        rule_2=AND(has_helped_man_nimbasa, pinwheel_forest_east_rule)))
                break

        region_connections.connections.append(RegionConnectionData(
            "Pinwheel Forest Center South", "Pinwheel Forest Center North", "Virtual", (),
            "Pinwheel Forest [bridge]",
            rule=pinwheel_forest_bridges_rule,
            inclusion_rule=None,
            fixed=True
        ))
        region_connections.connections.append(RegionConnectionData(
            "Pinwheel Forest Center South", "Pinwheel Forest West", "Virtual", (),
            "Pinwheel Forest [double battle twins]",
            rule=pinwheel_forest_twins_rule,
            inclusion_rule=None,
            fixed=True
        ))
        region_connections.connections.append(RegionConnectionData(
            "Pinwheel Forest West", "Pinwheel Forest Center North", "Virtual", (),
            "Pinwheel Forest [north ledge]",
            rule=None,
            inclusion_rule=None,
            one_way=True,
            fixed=True
        ))
        region_connections.connections.append(RegionConnectionData(
            "Pinwheel Forest East", "Pinwheel Forest West", "Virtual", (),
            "Pinwheel Forest [pond ledge]",
            rule=can_use_surf,
            inclusion_rule=None,
            one_way=True,
            fixed=True
        ))
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Millie" and t_data.region == "Pinwheel Forest West":
                trainer_table[trainer_id] = t_data._replace(region="Pinwheel Forest Center North")
            if t_data.name == "Sammy" and t_data.region == "Pinwheel Forest West":
                trainer_table[trainer_id] = t_data._replace(region="Pinwheel Forest Center South")
            if t_data.name == "Eva" and t_data.region == "Pinwheel Forest West":
                trainer_table[trainer_id] = t_data._replace(region="Pinwheel Forest Center South")


        # Dragonspiral Tower Extra Boulder
        regions.region_list["Dragonspiral Tower 2F South Entrance"] = RegionData(
            "Dungeon", 208, True, full_map=False, inclusion_rule=None
        )

        for connection in region_connections.connections:
            if connection.region_1 == "Dragonspiral Tower 1F" and connection.region_2 == "Dragonspiral Tower 2F":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Dragonspiral Tower 2F South Entrance", 
                                                                          rule=randomized_dark_area_dragonspiral_tower))
                break

        region_connections.connections.append(RegionConnectionData(
            "Dragonspiral Tower 2F South Entrance", "Dragonspiral Tower 2F", "Virtual", (),
            "Dragonspiral Tower 2F [strength boulder]",
            rule=dragonspiral_tower_2f_boulder_rule,
            inclusion_rule=None,
            one_way=False,
            fixed=True
        ))


        # Victory Road Boulder
        regions.region_list["Victory Road 4F Left Cave Southwest Entrance"] = RegionData(
            "Dungeon", 224, True, full_map=False, inclusion_rule=None
        )
        regions.region_list["Victory Road 4F Left Cave Trainer"] = RegionData(
            "Dungeon", 224, True, full_map=False, inclusion_rule=None
        )

        for connection in region_connections.connections:
            if connection.region_1 == "Victory Road 3F Left Cave South" and connection.region_2 == "Victory Road 4F Left Cave West":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Victory Road 4F Left Cave Southwest Entrance", 
                                                                          rule=randomized_dark_area_victory_road))
                break

        for connection in region_connections.connections:
            if connection.region_1 == "Victory Road 4F Left Cave East" and connection.region_2 == "Victory Road 4F Left Cave West":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Victory Road 4F Left Cave Southwest Entrance", 
                                                                          rule=randomized_dark_area_victory_road))
                break


        region_connections.connections.append(RegionConnectionData(
            "Victory Road 4F Left Cave Southwest Entrance", "Victory Road 4F Left Cave West", "Virtual", (),
            "Victory Road 4F Left Cave [strength boulder]",
            rule=victory_road_4f_boulder_rule,
            inclusion_rule=None,
            one_way=False,
            fixed=True
        ))

        region_connections.connections.append(RegionConnectionData(
            "Victory Road 4F Left Cave Southwest Entrance", "Victory Road 4F Left Cave Trainer", "Virtual", (),
            "Victory Road 4F Left Cave [trainer from below]",
            rule=None,
            inclusion_rule=None,
            one_way=True,
            fixed=True
        ))
        region_connections.connections.append(RegionConnectionData(
            "Victory Road 4F Left Cave West", "Victory Road 4F Left Cave Trainer", "Virtual", (),
            "Victory Road 4F Left Cave [trainer from above]",
            rule=None,
            inclusion_rule=None,
            one_way=True,
            fixed=True
        ))
        for trainer_id in range(len(trainer_table)):
            t_data = trainer_table[trainer_id]
            if t_data.name == "Logan" and t_data.region == "Victory Road 4F Left Cave West":
                trainer_table[trainer_id] = t_data._replace(region="Victory Road 4F Left Cave Trainer")

        for index in range(len(enc_connections)):
            enc_con = enc_connections[index]
            if enc_con.entering_region == ("ViRoad (4F LC)", "", "G"):
                exiting_regions = enc_con.exiting_regions
                enc_connections[index] = enc_con._replace(exiting_regions=(*exiting_regions, "Victory Road 4F Left Cave Southwest Entrance"))
            if enc_con.entering_region == ("ViRoad (4F LC)", "", "RG"):
                exiting_regions = enc_con.exiting_regions
                enc_connections[index] = enc_con._replace(exiting_regions=(*exiting_regions, "Victory Road 4F Left Cave Southwest Entrance"))
            if enc_con.entering_region == ("DrTower (2F)", "", "G"):
                exiting_regions = enc_con.exiting_regions
                enc_connections[index] = enc_con._replace(exiting_regions=(*exiting_regions, "Dragonspiral Tower 2F South Entrance"))


        # Route 13 Boulder
        for connection in region_connections.connections:
            if connection.region_1 == "Route 13 North" and connection.region_2 == "Route 13 North East":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(rule=OR(can_use_surf, route_13_boulder_west_rule),
                                                                            rule_2=OR(can_use_surf, route_13_boulder_east_rule)))
                break


        # Route 13 Wingulls
        for connection in region_connections.connections:
            if connection.region_1 == "Route 13 North" and connection.region_2 == "Route 13 South":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(rule=route_13_wingulls_rule))
                break


        # Dreamyard Boulder
        for connection in region_connections.connections:
            if connection.region_1 == "Dreamyard South" and connection.region_2 == "Dreamyard Entrance":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(rule=dreamyard_boulder_south_rule,
                                                                            rule_2=dreamyard_boulder_north_rule,
                                                                            one_way=False))
                break

        # Giant Chasm Cut Trees
        for connection in region_connections.connections:
            if connection.region_1 == "Giant Chasm Crater" and connection.region_2 == "Giant Chasm Crater Snow":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(rule=giant_chasm_trees_rule))
                break


        # Rock Smash Encounters
        for connection in region_connections.connections:
            if connection.region_1 == "Route 13 South" and connection.region_2 == "Undella Town Gate":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(
                    rule=route_13_rocks_rule))
                break


        for connection in region_connections.connections:
            if connection.region_1 == "Dreamyard South" and connection.region_2 == "Dreamyard Basement North West":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(
                    rule=dreamyard_basement_rocks_rule))
                break


        # Rock Smash Encounters
        static.static["Wellspring Cave 1F - Rock Smash Encounter"] = StaticEncounterData(
            -1, (524, 0), (524, 0), "Wellspring Cave Entrance",
            add_cave_connection_enabled,
            can_use_rock_smash,
            fixed=False
        )
        static.static["Challenger's Cave B1F - Rock Smash Encounter"] = StaticEncounterData(
            -1, (525, 0), (525, 0), "Challenger's Cave B1F",
            add_cave_connection_enabled,
            can_use_rock_smash,
            fixed=False
        )
        static.static["Route 13 - Rock Smash Encounter"] = StaticEncounterData(
            -1, (558, 0), (558, 0), "Route 13 South",
            route_13_rocks_enabled,
            can_use_rock_smash,
            fixed=False
        )

        static.static["Dreamyard Basement - Rock Smash Encounter"] = StaticEncounterData(
            -1, (557, 0), (557, 0), "Dreamyard Basement North West",
            dreamyard_basement_rocks_enabled,
            can_use_rock_smash,
            fixed=False
        )

        dark_areas_stage_init(cls)



    def create_items_main_only(self, item_pool: list["PokemonBWItem"]):
        from BaseClasses import LocationProgressType
        from .rules import (route_13_rocks_enabled, tm_requirement_enabled)
        from .utils import TMS

        # TM94 Rock Smash
        if self.get_option("add_cave_connection", False) or route_13_rocks_enabled(self.world) or self.get_option("dreamyard_basement_rocks", False):
            for item in item_pool:
                if item.name == "TM94 Rock Smash":
                    item.classification = ItemClassification.progression

        # Add S.S. Ticket
        if self.get_option("add_ss_ticket", False):
            for item in item_pool:
                if item.name == "S.S. Ticket":
                    item.classification = ItemClassification.progression
                    break
            else:
                item_pool.append(self.new_item("S.S. Ticket", ItemClassification.progression))

        # Add Pass
        if self.get_option("add_pass", False):
            for item in item_pool:
                if item.name == "Maglev Pass":
                    item.classification = ItemClassification.progression
                    break
            else:
                item_pool.append(self.new_item("Maglev Pass", ItemClassification.progression))

        if tm_requirement_enabled(self.world):
            for item in item_pool:
                if item.name in TMS:
                    item.classification = ItemClassification.progression
                    break

    def generate_early(self):
        from worlds.pokemon_bw.data.pokemon.movesets_tm_hm import table as moveset_table
        from .utils import TOWN_LIST, DEFAULT_STARTING_TOWN, ALL_DARK_AREAS, DEFAULT_DARK_AREAS
        from worlds.pokemon_bw.data.version import version


        # Version Check
        if not (0, 4, 10) <= version < (0, 5, 0):
            raise Exception("Version mismatch detected. The installed Extra Logic plugin is only compatible with v0.4.x of the main BW apworld, starting with v0.4.10. Please update or delete the plugin apworld in the custom_worlds folder.")


        self.world.rock_smash_species = set(name for name, data in moveset_table.items() if "TM94" in data.tm_hm_moves)

        self.world.hm_badge_requirement = self.get_option("hm_badge_requirement", False)
        self.slot_data["hm_badge_requirement"] = self.world.hm_badge_requirement

        self.world.hm_without_teaching = self.get_option("hm_without_teaching", False)
        self.slot_data["hm_without_teaching"] = self.world.hm_without_teaching

        self.world.force_dowsing_mchn = self.get_option("force_dowsing_mchn", False)
        self.slot_data["force_dowsing_mchn"] = self.world.force_dowsing_mchn

        blacklist: list[str] = self.get_option("starting_town_blacklist", [], list, support_weighting=False)
        if self.get_option("randomize_starting_town", False):
            pool = [t for t in TOWN_LIST if t not in blacklist]
            # Starting in Undella or Lacunosa potentially puts Cynthia in sphere one so we exclude these two if goal = cynthia
            if self.world.options.goal.current_key == "cynthia":
                pool = [t for t in pool if t not in ("Undella Town", "Lacunosa Town")]
            # Fall back to Nuvema if no choice left in pool
            starting_town = self.random.choice(pool) if pool else DEFAULT_STARTING_TOWN
        else:
            starting_town = DEFAULT_STARTING_TOWN

        self.world.starting_town = starting_town
        self.slot_data["starting_town"] = starting_town

        requirement_counts = self.get_option("requirement_counts", {}, dict, support_weighting=False)
        self.slot_data["requirement_counts"] = requirement_counts

        badge_gates_requirement: list[str] = self.get_option("badge_gates_requirement", [], list, support_weighting=False)
        self.slot_data["badge_gates_requirement"] = badge_gates_requirement
        self.world.badge_gates_gyms = requirement_counts.get("Badge Gates Gyms", 0) if "Gyms" in badge_gates_requirement else 0
        self.world.badge_gates_badges = requirement_counts.get("Badge Gates Badges", 0) if "Badges" in badge_gates_requirement else 0
        self.world.badge_gates_hms = requirement_counts.get("Badge Gates HMs", 0) if "HMs" in badge_gates_requirement else 0
        self.world.badge_gates_tms = requirement_counts.get("Badge Gates TMs", 0) if "TMs" in badge_gates_requirement else 0
        self.world.badge_gates_requirement = badge_gates_requirement

        pokemon_league_requirement: list[str] = self.get_option("pokemon_league_requirement", ["Badges"], list, support_weighting=False)
        self.slot_data["pokemon_league_requirement"] = pokemon_league_requirement
        self.world.pokemon_league_gyms = requirement_counts.get("Pokemon League Gyms", 0) if "Gyms" in pokemon_league_requirement else 0
        self.world.pokemon_league_badges = requirement_counts.get("Pokemon League Badges", 8) if "Badges" in pokemon_league_requirement else 0
        self.world.pokemon_league_hms = requirement_counts.get("Pokemon League HMs", 0) if "HMs" in pokemon_league_requirement else 0
        self.world.pokemon_league_tms = requirement_counts.get("Pokemon League TMs", 0) if "TMs" in pokemon_league_requirement else 0
        self.world.pokemon_league_requirement = pokemon_league_requirement

        cynthia_requirement: list[str] = self.get_option("cynthia_requirement", [], list, support_weighting=False)
        self.slot_data["cynthia_requirement"] = cynthia_requirement
        self.world.cynthia_gyms = requirement_counts.get("Cynthia Gyms", 0) if "Gyms" in cynthia_requirement else 0
        self.world.cynthia_badges = requirement_counts.get("Cynthia Badges", 0) if "Badges" in cynthia_requirement else 0
        self.world.cynthia_hms = requirement_counts.get("Cynthia HMs", 0) if "HMs" in cynthia_requirement else 0
        self.world.cynthia_tms = requirement_counts.get("Cynthia TMs", 0) if "TMs" in cynthia_requirement else 0
        self.world.cynthia_requirement = cynthia_requirement

        dark_areas_list: list[str] = self.get_option("dark_areas", DEFAULT_DARK_AREAS, list, support_weighting=False).copy()        
        if "_All" in dark_areas_list:
            dark_areas_list = ALL_DARK_AREAS
        elif "_Random" in dark_areas_list:
            for area in ALL_DARK_AREAS:
                if area not in dark_areas_list and self.random.random() < 0.5:
                    dark_areas_list.append(area)
        self.world.dark_areas = dark_areas_list
        self.slot_data["dark_areas"] = dark_areas_list

        self.world.add_ss_ticket = self.get_option("add_ss_ticket", False)
        self.slot_data["add_ss_ticket"] = self.world.add_ss_ticket

        self.world.add_pass = self.get_option("add_pass", False)
        self.slot_data["add_pass"] = self.world.add_pass

        self.world.add_cave_connection = self.get_option("add_cave_connection", False)
        self.slot_data["add_cave_connection"] = self.world.add_cave_connection

        self.world.dragonspiral_tower_extra_boulder = self.get_option("dragonspiral_tower_extra_boulder", False)
        self.slot_data["dragonspiral_tower_extra_boulder"] = self.world.dragonspiral_tower_extra_boulder

        self.world.dreamyard_boulder = self.get_option("dreamyard_boulder", "south")
        self.slot_data["dreamyard_boulder"] = self.world.dreamyard_boulder

        self.world.dreamyard_basement_rocks = self.get_option("dreamyard_basement_rocks", False)
        self.slot_data["dreamyard_basement_rocks"] = self.world.dreamyard_basement_rocks

        self.world.giant_chasm_cut_trees = self.get_option("giant_chasm_cut_trees", False)
        self.slot_data["giant_chasm_cut_trees"] = self.world.giant_chasm_cut_trees

        self.world.pinwheel_forest_access = self.get_option("pinwheel_forest_access", "loot_sack_or_lenora")
        self.slot_data["pinwheel_forest_access"] = self.world.pinwheel_forest_access

        self.world.route_13_roadblocks = self.get_option("route_13_roadblocks", "wingulls")
        self.slot_data["route_13_roadblocks"] = self.world.route_13_roadblocks

        self.world.victory_road_4f_boulder = self.get_option("victory_road_4f_boulder", "vanilla")
        self.slot_data["victory_road_4f_boulder"] = self.world.victory_road_4f_boulder



    def write_patch(self, opened_zipfile: ZipFile):
        import orjson

        rock_smash_cave = {}
        rock_smash_r13 = {}
        rock_smash_dreamyard = {}
        if self.get_option("add_cave_connection", False):
            rock_smash_cave = {
                "Wellspring Cave 1F - Rock Smash Encounter": self.world.static_encounter["Wellspring Cave 1F - Rock Smash Encounter"].species_id[0], 
                "Challenger's Cave B1F - Rock Smash Encounter": self.world.static_encounter["Challenger's Cave B1F - Rock Smash Encounter"].species_id[0],
            }
        if "rocks" in self.get_option("route_13_roadblocks", "wingulls"):
            rock_smash_r13 = {
                "Route 13 - Rock Smash Encounter": self.world.static_encounter["Route 13 - Rock Smash Encounter"].species_id[0],
            }
        if self.get_option("dreamyard_basement_rocks", False):
            rock_smash_dreamyard = {
                "Dreamyard Basement - Rock Smash Encounter": self.world.static_encounter["Dreamyard Basement - Rock Smash Encounter"].species_id[0],
            }
        opened_zipfile.writestr("extra_logic.json", orjson.dumps(
            rock_smash_cave | rock_smash_r13 | rock_smash_dreamyard
        ))



    def patch(self):
        import orjson
        from worlds.pokemon_bw.data.version import version
        from worlds.pokemon_bw.patch.script_editing import disassemble, assemble, Line
        from .utils import DEFAULT_STARTING_TOWN, STARTING_HOUSES, EXTRA_EXITS, DARK_AREA_ZONES, set_warp_target
        from .script_edits import patch as requirement_scripts_patch


        # Version Check
        if not (0, 4, 10) <= version < (0, 5, 0):
            raise Exception("Version mismatch detected. The installed Extra Logic plugin is only compatible with v0.4.x of the main BW apworld, starting with v0.4.10. Please update or delete the plugin apworld in the custom_worlds folder.")


        # QoL Plugin Compatibility
        if not any(p.name == "Pokemon BW QoL Plugin" for p in self.all_plugins):

            script_bytes_866 = self.get_from_narc("a/0/5/7", 866)
            script_file_866 = disassemble(script_bytes_866)

            script_0_label = script_file_866.script_links[0]
            script_0_address = script_file_866.find_label(script_0_label)
            flags_routine_label = script_file_866.lines[script_0_address + 1].parts[1]
            flags_routine_address = script_file_866.find_label(flags_routine_label)
            insert_address = flags_routine_address
            while script_file_866.lines[insert_address].parts[0] != "VMReturn":
                insert_address += 1
            script_file_866.lines[insert_address:insert_address] = [
                Line("command", ["FlagSet", 2402]),
                Line("command", ["WorkSetConst", 0x407B, 3]),
                Line("command", ["WorkSetConst", 0x407A, 2]),
                Line("command", ["FlagSet", 508]),
                Line("command", ["FlagSet", 511]),
                Line("command", ["FlagSet", 514]),
                Line("command", ["FlagSet", 515]),
                Line("command", ["FlagSet", 521]),
                Line("command", ["FlagSet", 520]),
                Line("command", ["FlagSet", 522]),
                Line("command", ["FlagSet", 638]),
                Line("command", ["FlagSet", 898]),
                Line("command", ["FlagReset", 523]),
                Line("command", ["FlagReset", 524]),
                Line("command", ["FlagReset", 525]),
                Line("command", ["FlagReset", 528]),
                Line("command", ["FlagReset", 2436]),
                Line("command", ["FlagSet", 574]),
                Line("command", ["FlagSet", 635]),
                Line("command", ["FlagReset", 675]),
                Line("command", ["FlagSet", 561]),
                Line("command", ["FlagSet", 563]),
                Line("command", ["WorkSetConst", 0x40E7, 1]),
                Line("command", ["FlagSet", 136]),
                Line("command", ["FlagSet", 137]),
                Line("command", ["FlagSet", 138]),
                Line("command", ["FlagSet", 139]),
                Line("command", ["FlagSet", 140]),
                Line("command", ["FlagSet", 141]),
                Line("command", ["FlagSet", 142]),
                Line("command", ["FlagSet", 143]),
            ]
            script_bytes_866[:] = assemble(script_file_866)

            # Required
            for i in [21, 163, 271, 280, 283, 349, 353, 356, 385, 428, 429, 435]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)

            suffix = ""
            if self.general_options.get("funny_dialog", False) == "true":
                suffix = "_funny"
            for i in [67, 112]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}{suffix}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)


            for i in [12, 32, 124, 214, 292, 310, 510, 634, 642, 648, 652, 706, 780, 792, 794, 864]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [146]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)

            # Options
            ov_21 = self.get_overlay(21)
            ov_21[0x036f8:0x036fa] = b'\xc0\x46'  # Makes the water interactable without a Pokémon that knows Surf
            badge_req = self.slot_data.get("hm_badge_requirement", False)
            no_teaching = self.slot_data.get("hm_without_teaching", False)
            if badge_req and no_teaching:
                a057_867 = "_badge_no_teaching"
            elif badge_req:
                a057_867 = "_badge"
            elif no_teaching:
                a057_867 = "_no_teaching"
            else:
                a057_867 = ""
            loaded_file = pkgutil.get_data(__name__, f"files/a057/867_vanilla{a057_867}")
            narc_file = self.get_from_narc("a/0/5/7", 867)
            self.otpp_patch_array(narc_file, loaded_file)

            if self.slot_data.get("add_ss_ticket", False):
                loaded_file = pkgutil.get_data(__name__, "files/a057/470_ss_ticket")
                narc_file = self.get_from_narc("a/0/5/7", 470)
                self.otpp_patch_array(narc_file, loaded_file)

            pinwheel_access = self.slot_data.get("pinwheel_forest_access", "loot_sack_or_lenora")
            if "cut" in pinwheel_access or "lenora" not in pinwheel_access:
                a057_38 = "loot_sack"
            else:
                a057_38 = "lenora"
            loaded_file = pkgutil.get_data(__name__, f"files/a057/038_{a057_38}")
            narc_file = self.get_from_narc("a/0/5/7", 38)
            self.otpp_patch_array(narc_file, loaded_file)
            if "cut" in pinwheel_access:
                a125_155 = "cut_trees"
            else:
                a125_155 = "vanilla"
            loaded_file = pkgutil.get_data(__name__, f"files/a125/pinwheel_forest/155_{a125_155}")
            narc_file = self.get_from_narc("a/1/2/5", 155)
            self.otpp_patch_array(narc_file, loaded_file)


         # Always On
        for i in [674]:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
            narc_file = self.get_from_narc("a/0/5/7", i)
            self.otpp_patch_array(narc_file, loaded_file)
        for i in [16, 28, 62, 317, 321, 337, 389, 397]:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
            narc_file = self.get_from_narc("a/1/2/5", i)
            self.otpp_patch_array(narc_file, loaded_file)


        # Force Dowsing MCHN
        loaded_file = pkgutil.get_data(__name__, f"files/a057/865")
        narc_file = self.get_from_narc("a/0/5/7", 865)
        self.otpp_patch_array(narc_file, loaded_file)
        force_dowsing_mchn = self.slot_data.get("force_dowsing_mchn", False)
        if "require dowsing machine" in self.general_options["modify_logic"] and force_dowsing_mchn:
            script_bytes_865 = self.get_from_narc("a/0/5/7", 865)
            script_file_865 = disassemble(script_bytes_865)
            script_0_address = script_file_865.find_label(script_file_865.script_links[0]) + 1
            while (line := script_file_865.lines[script_0_address].parts)[0] != "VMNop":
                script_0_address += 1
                if line[0] == "WorkCmpConst" and line[1] == 0x8020 and line[2] == 0:
                    line[2] = 1
            script_bytes_865[:] = assemble(script_file_865)


        # Badge Gates Requirement
        for i in [388, 389, 390, 391, 392, 393, 394, 395]:
            loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
            narc_file = self.get_from_narc("a/0/0/3", i)
            self.otpp_patch_array(narc_file, loaded_file)
        for i in [712, 714, 716, 718, 720, 722, 724, 726]:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
            narc_file = self.get_from_narc("a/0/5/7", i)
            self.otpp_patch_array(narc_file, loaded_file)
        for i in [356, 357, 358, 359, 360, 361, 362, 363]:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
            narc_file = self.get_from_narc("a/1/2/5", i)
            self.otpp_patch_array(narc_file, loaded_file)
        badge_gates_requirement = self.slot_data.get("badge_gates_requirement", [])
        requirement_counts = self.slot_data.get("requirement_counts", {})
        badge_gates_badges = requirement_counts.get("Badge Gates Badges", 0)
        badge_gates_gyms = requirement_counts.get("Badge Gates Gyms", 0)
        badge_gates_hms = requirement_counts.get("Badge Gates HMs", 0)
        badge_gates_tms = requirement_counts.get("Badge Gates TMs", 0)

        if badge_gates_requirement != []:
            for i in [712, 714, 716, 718, 720, 722, 724, 726]:
                script_bytes_i = self.get_from_narc("a/0/5/7", i)
                script_file_i = disassemble(script_bytes_i)
                script_0_address = script_file_i.find_label(script_file_i.script_links[0]) + 1
                while (line := script_file_i.lines[script_0_address].parts)[0] != "VMReturn":
                    script_0_address += 1

                    if line[0] == "WorkCmpConst" and line[1] == 0x8020 and line[2] == 1:
                        line[2] = 0

                    if "Badges" in badge_gates_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8021 and line[2] == 0:
                            line[2] = badge_gates_badges

                    if "Gyms" in badge_gates_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8022 and line[2] == 0:
                            line[2] = badge_gates_gyms

                    if "HMs" in badge_gates_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8024 and line[2] == 0:
                            line[2] = badge_gates_hms

                    if "TMs" in badge_gates_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8026 and line[2] == 0:
                            line[2] = badge_gates_tms

                script_bytes_i[:] = assemble(script_file_i)


        # Pokemon League Requirement
        for i in [141]:
            loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
            narc_file = self.get_from_narc("a/0/0/3", i)
            self.otpp_patch_array(narc_file, loaded_file)
        for i in [272, 292]:
            loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
            narc_file = self.get_from_narc("a/0/5/7", i)
            self.otpp_patch_array(narc_file, loaded_file)
        pokemon_league_requirement = self.slot_data.get("pokemon_league_requirement", ["Badges"])
        requirement_counts = self.slot_data.get("requirement_counts", {})
        pokemon_league_badges = requirement_counts.get("Pokemon League Badges", 8)
        pokemon_league_gyms = requirement_counts.get("Pokemon League Gyms", 0)
        pokemon_league_hms = requirement_counts.get("Pokemon League HMs", 0)
        pokemon_league_tms = requirement_counts.get("Pokemon League TMs", 0)

        if badge_gates_requirement != []:
            for i in [272, 292]:
                script_bytes_i = self.get_from_narc("a/0/5/7", i)
                script_file_i = disassemble(script_bytes_i)
                script_8_address = script_file_i.find_label(script_file_i.script_links[8]) + 1
                while (line := script_file_i.lines[script_8_address].parts)[0] != "VMReturn":
                    script_8_address += 1

                    if "Badges" in pokemon_league_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8021 and line[2] == 8:
                            line[2] = pokemon_league_badges

                    if "Gyms" in pokemon_league_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8022 and line[2] == 0:
                            line[2] = pokemon_league_gyms

                    if "HMs" in pokemon_league_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8024 and line[2] == 0:
                            line[2] = pokemon_league_hms

                    if "TMs" in badge_gates_requirement:
                        if line[0] == "WorkCmpConst" and line[1] == 0x8026 and line[2] == 0:
                            line[2] = pokemon_league_tms

                script_bytes_i[:] = assemble(script_file_i)


        # Cynthia Requirement
        loaded_file = pkgutil.get_data(__name__, f"files/a057/834")
        narc_file = self.get_from_narc("a/0/5/7", 834)
        self.otpp_patch_array(narc_file, loaded_file)
        loaded_file = pkgutil.get_data(__name__, f"files/a125/417")
        narc_file = self.get_from_narc("a/1/2/5", 417)
        self.otpp_patch_array(narc_file, loaded_file)
        cynthia_requirement = self.slot_data.get("cynthia_requirement", [])
        requirement_counts = self.slot_data.get("requirement_counts", {})
        cynthia_gyms = requirement_counts.get("Cynthia Gyms", 0)
        cynthia_badges = requirement_counts.get("Cynthia Badges", 0)
        cynthia_hms = requirement_counts.get("Cynthia HMs", 0)
        cynthia_tms = requirement_counts.get("Cynthia TMs", 0)
        is_cynthia_post_ghetsis = "Ghetsis" in cynthia_requirement

        if cynthia_requirement != []:
            script_bytes_834 = self.get_from_narc("a/0/5/7", 834)
            script_file_834 = disassemble(script_bytes_834)
            script_8_address = script_file_834.find_label(script_file_834.script_links[8]) + 1
            while (line := script_file_834.lines[script_8_address].parts)[0] != "VMHalt":
                script_8_address += 1

                if is_cynthia_post_ghetsis:
                    if line[0] == "WorkCmpConst" and line[1] == 0x8020 and line[2] == 0:
                        line[2] = 1

                if "Badges" in cynthia_requirement:
                    if line[0] == "WorkCmpConst" and line[1] == 0x8021 and line[2] == 0:
                        line[2] = cynthia_badges

                if "Gyms" in cynthia_requirement:
                    if line[0] == "WorkCmpConst" and line[1] == 0x8022 and line[2] == 0:
                        line[2] = cynthia_gyms

                if "HMs" in cynthia_requirement:
                    if line[0] == "WorkCmpConst" and line[1] == 0x8024 and line[2] == 0:
                        line[2] = cynthia_hms

                if "TMs" in cynthia_requirement:
                    if line[0] == "WorkCmpConst" and line[1] == 0x8026 and line[2] == 0:
                        line[2] = cynthia_tms

            script_bytes_834[:] = assemble(script_file_834)


        # Dark Areas
        dark_areas_narc = self.get_from_narc("a/1/4/9", 0)
        dark_areas_narc.clear()
        dark_areas_list = self.slot_data.get("dark_areas", ())

        for name, map_ids in DARK_AREA_ZONES.items():
            if isinstance(map_ids, int):
                dark_areas_narc += map_ids.to_bytes(2, "little")
                dark_areas_narc += b'\1\0' if name in dark_areas_list else b'\0\0'
            else:
                for single_id in map_ids:
                    dark_areas_narc += single_id.to_bytes(2, "little")
                    dark_areas_narc += b'\1\0' if name in dark_areas_list else b'\0\0'


        # Add Cave Connection
        add_cave_connection = self.slot_data.get("add_cave_connection", False)
        if add_cave_connection:
            for i in [70, 356, 363]:
                loaded_file = pkgutil.get_data(__name__, f"files/a008/add_rock_smash/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/8", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [324, 348, 353]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_rock_smash/{i:03d}_rock_smash")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Add Pass
        add_pass = self.slot_data.get("add_pass", False)
        if add_pass:
            for i in [188, 190, 191, 193]:
                loaded_file = pkgutil.get_data(__name__, f"files/a008/add_pass/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/8", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [107, 255]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_pass/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Add S.S. Ticket
        add_ss_ticket = self.slot_data.get("add_ss_ticket", False)
        if add_ss_ticket:
            for i in [243, 246, 451]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/add_ss_ticket/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [476, 824]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}_ss_ticket")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [235, 238, 412]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_ss_ticket/{i:03d}_ss_ticket")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Dragonspiral Tower Extra Boulder
        dragonspiral_tower_extra_boulder = self.slot_data.get("dragonspiral_tower_extra_boulder", False)
        if dragonspiral_tower_extra_boulder:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/208")
            narc_file = self.get_from_narc("a/1/2/5", 208)
            self.otpp_patch_array(narc_file, loaded_file)


        # Dreamyard Boulder
        dreamyard_boulder = self.slot_data.get("dreamyard_boulder", "south")
        if "north" in dreamyard_boulder:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/152")
            narc_file = self.get_from_narc("a/1/2/5", 152)
            self.otpp_patch_array(narc_file, loaded_file)


        # Dreamyard Basement Rocks
        dreamyard_basement_rocks = self.slot_data.get("dreamyard_basement_rocks", False)
        if dreamyard_basement_rocks:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/add_rock_smash/153_rock_smash")
            narc_file = self.get_from_narc("a/1/2/5", 153)
            self.otpp_patch_array(narc_file, loaded_file)


        # Giant Chasm Cut Trees
        giant_chasm_cut_trees = self.slot_data.get("giant_chasm_cut_trees", False)
        if giant_chasm_cut_trees:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/giant_chasm/232_cut_trees")
            narc_file = self.get_from_narc("a/1/2/5", 232)
            self.otpp_patch_array(narc_file, loaded_file)


        # Route 13 Roadblocks
        route_13_roadblocks = self.slot_data.get("route_13_roadblocks", "wingulls")
        roadblock_1 = ""
        roadblock_2 = ""
        roadblock_3 = ""
        if "wingulls" in route_13_roadblocks:
            roadblock_1 = "_wingulls"
        if "boulder" in route_13_roadblocks:
            roadblock_2 = "_boulder"
        if "rocks" in route_13_roadblocks:
            roadblock_3 = "_rocks"
        loaded_file = pkgutil.get_data(__name__, f"files/a125/370{roadblock_1}{roadblock_2}{roadblock_3}")
        narc_file = self.get_from_narc("a/1/2/5", 370)
        self.otpp_patch_array(narc_file, loaded_file)


        # Victory Road 4F Boulder
        victory_road_boulder = self.slot_data.get("victory_road_4f_boulder", "vanilla")
        if "strength_required" in victory_road_boulder:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/224")
            narc_file = self.get_from_narc("a/1/2/5", 224)
            self.otpp_patch_array(narc_file, loaded_file)


        # Rock Smash Encounters
        cave_connection = self.slot_data.get("add_cave_connection", False)
        dreamyard_rocks = self.slot_data.get("dreamyard_basement_rocks", False)
        route_13_rocks = "rocks" in self.slot_data.get("route_13_roadblocks", "wingulls")
        well_rocks = 524
        chall_rocks = 525
        dyard_rocks = 557
        r13_rocks = 558
        patch_data: dict[str, ...] = orjson.loads(self.patch_instance.files.get("extra_logic.json", b'{}'))
        if cave_connection:
            well_rocks = patch_data["Wellspring Cave 1F - Rock Smash Encounter"]
            chall_rocks = patch_data["Challenger's Cave B1F - Rock Smash Encounter"]
        if dreamyard_rocks:
            dyard_rocks = patch_data["Dreamyard Basement - Rock Smash Encounter"]
        if route_13_rocks:
            r13_rocks = patch_data["Route 13 - Rock Smash Encounter"]

        script_bytes_873 = self.get_from_narc("a/0/5/7", 873)
        script_file_873 = disassemble(script_bytes_873)
        new_lines = [
            Line("label", ["scr13"]),
            Line("command", ["WorkCmpConst", 0x8000, 1]),
            Line("command", ["VMJumpIf", 1, "lbl_r13_rocks"]),
            Line("command", ["WorkCmpConst", 0x8000, 2]),
            Line("command", ["VMJumpIf", 1, "lbl_well_rocks"]),
            Line("command", ["WorkCmpConst", 0x8000, 3]),
            Line("command", ["VMJumpIf", 1, "lbl_chall_rocks"]),
            Line("command", ["WorkSetConst", 0x8012, well_rocks]),
            Line("command", ["WorkSetConst", 0x8013, 15]),
            Line("command", ["VMJump", "lbl_no_rocks"]),
            Line("label", ["lbl_r13_rocks"]),
            Line("command", ["WorkSetConst", 0x8012, r13_rocks]),
            Line("command", ["WorkSetConst", 0x8013, 15]),
            Line("command", ["VMJump", "lbl_no_rocks"]),
            Line("label", ["lbl_well_rocks"]),
            Line("command", ["WorkSetConst", 0x8012, dyard_rocks]),
            Line("command", ["WorkSetConst", 0x8013, 15]),
            Line("command", ["VMJump", "lbl_no_rocks"]),
            Line("label", ["lbl_chall_rocks"]),
            Line("command", ["WorkSetConst", 0x8012, chall_rocks]),
            Line("command", ["WorkSetConst", 0x8013, 15]),
            Line("label", ["lbl_no_rocks"]),
            Line("command", ["VMReturn", ]),
        ]
        script_file_873.script_links[13] = "scr13"
        script_file_873.lines.extend(new_lines)
        script_bytes_873[:] = assemble(script_file_873)


        # Starting Town
        starting_town = self.slot_data.get("starting_town", DEFAULT_STARTING_TOWN)

        if starting_town != DEFAULT_STARTING_TOWN:
            nuvema_house = STARTING_HOUSES[DEFAULT_STARTING_TOWN]  # n
            target_house = STARTING_HOUSES[starting_town]          # t

            n_out_zone, n_out_warp, n_in_zone, n_in_warp = nuvema_house
            t_out_zone, t_out_warp, t_in_zone, t_in_warp = target_house

            zones = {}
            for z in (n_out_zone, n_in_zone, t_out_zone, t_in_zone):
                zones[z] = self.get_from_narc("a/1/2/5", z)

            # Nuvema house front door
            set_warp_target(zones[n_out_zone], n_out_warp, t_in_zone, t_in_warp)

            # Player's house exit
            set_warp_target(zones[n_in_zone], n_in_warp, t_out_zone, t_out_warp)

            # Target house front door
            set_warp_target(zones[t_out_zone], t_out_warp, n_in_zone, n_in_warp)

            # Target house exit(s)
            for warps in (t_in_warp,) + EXTRA_EXITS.get(starting_town, ()):
                set_warp_target(zones[t_in_zone], warps, n_out_zone, n_out_warp)


        requirement_scripts_patch(self)



# Just run this python script and it will pack this plugin into an apworld file for you.
# Note that any file or folder that contains "_temp" in its name will be ignored and the archipelago.json that's
# bundled will be overwritten.
if __name__ == '__main__':
    from data.build import build

    build(Plugin.name, Plugin.version, Plugin.author)
