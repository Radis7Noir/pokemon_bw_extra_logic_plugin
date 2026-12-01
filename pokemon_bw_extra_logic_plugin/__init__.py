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
    version = "2.0.0"
    author = "RadisNoir"

    @classmethod
    def stage_init(cls):
        from worlds.pokemon_bw.data import RegionData, RegionConnectionData, StaticEncounterData
        from worlds.pokemon_bw.data.locations import regions, region_connections
        from worlds.pokemon_bw.data.locations.ingame_items import other
        from worlds.pokemon_bw.data.locations.encounters import static
        from worlds.pokemon_bw.data.locations.story_events import table as story_events_table
        from worlds.pokemon_bw.data.trainers.data import table as trainer_table
        from worlds.pokemon_bw.data import AndExtRules as AND
        from worlds.pokemon_bw.data.locations.rules import (can_use_cut, can_use_surf, can_use_strength,
                                                            can_use_waterfall, can_use_dive, dark_cave,
                                                            has_liberty_pass)
        from .utils import BADGES, GYMS, TOWN_LIST, ALL_DARK_AREAS

        # Always On
        other.table["Nuvema Town - Item #2 from Mom"] = other.table["Nuvema Town - Item #2 from Mom"]._replace(region="Player's House")


        # HM rules
        def can_use_rock_smash(state: CollectionState, world: "PokemonBWWorld") -> bool:
            return (state.has("TM94 Rock Smash", world.player)
                    and (state.has_any(world.rock_smash_species, world.player) or world.hm_without_teaching)
                    and (state.has("Basic Badge", world.player) or not world.hm_badge_requirement))

        def cut_with_trio_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
           return ((old_rule(state, world) or (state.has("HM01 Cut", world.player) and world.hm_without_teaching))
                    and (state.has("Trio Badge", world.player) or not world.hm_badge_requirement))
        cls.modify_rule(can_use_cut, cut_with_trio_badge)

        def surf_with_quake_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ((old_rule(state, world) or (state.has("HM03 Surf", world.player) and world.hm_without_teaching))
                    and (state.has("Quake Badge", world.player) or not world.hm_badge_requirement))
        cls.modify_rule(can_use_surf, surf_with_quake_badge)

        def strength_with_bolt_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ((old_rule(state, world) or (state.has("HM04 Strength", world.player) and world.hm_without_teaching))
                    and (state.has("Bolt Badge", world.player) or not world.hm_badge_requirement))
        cls.modify_rule(can_use_strength, strength_with_bolt_badge)

        def waterfall_with_freeze_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ((old_rule(state, world) or (state.has("HM05 Waterfall", world.player) and state.has("HM03 Surf", world.player) and world.hm_without_teaching))
                    and (state.has("Freeze Badge", world.player) or not world.hm_badge_requirement))
        cls.modify_rule(can_use_waterfall, waterfall_with_freeze_badge)

        def dive_with_legend_badge(old_rule: "ExtendedRule", state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ((old_rule(state, world) or (state.has("HM06 Dive", world.player) and state.has("HM03 Surf", world.player) and world.hm_without_teaching))
                    and (state.has("Legend Badge", world.player) or not world.hm_badge_requirement))
        cls.modify_rule(can_use_dive, dive_with_legend_badge)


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


        # Cynthia Requirement
        def can_defeat_cynthia(state: CollectionState, world: "PokemonBWWorld") -> bool:
            if not state.has_from_list_unique(BADGES, world.player, world.cynthia_badges):
                return False
            if not state.has_from_list_unique(GYMS, world.player, world.cynthia_gyms):
                return False
            if "Post-Ghetsis" in world.cynthia_requirement and not state.has("[Event] Defeating Ghetsis", world.player):
                return False
            return True

        for event in story_events_table:
            if event.name == "Defeating Cynthia":
                story_events_table.remove(event)
                story_events_table.append(event._replace(access_rule=can_defeat_cynthia))
                break


        # add_item Roadblocks
        def add_pass_enabled(world: "PokemonBWWorld") -> bool:
            return world.options.plugin_options.value.get("extra_logic", {}).get("add_pass", False)
        def add_ss_ticket_enabled(world: "PokemonBWWorld") -> bool:
            return world.options.plugin_options.value.get("extra_logic", {}).get("add_pass", False)
        def cave_connection_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            if not can_use_rock_smash(state, world):
                return False
            if any(area in world.dark_areas for area in ("Wellspring Cave 1F", "Challenger's Cave")):
                return dark_cave(state, world)
            return True

        region_connections.connections.append(RegionConnectionData(
            "Wellspring Cave Entrance", "Challenger's Cave B1F", "Virtual", (), "Cave to Cave Warp",
            rule=cave_connection_rule,
            inclusion_rule=add_cave_connection_enabled,
            one_way=False,
            fixed=True
        ))

        region_connections.connections.append(RegionConnectionData(
            "Mistralton City", "Village Bridge", "Virtual", (), "Flying with Maglev Pass",
            rule=lambda state, world: state.has("Maglev Pass", world.player),
            inclusion_rule=add_pass_enabled,
            one_way=False,
            fixed=True
        ))

        def has_liberty_pass_and_ss_ticket(state: CollectionState, world: "PokemonBWWorld") -> bool:
                return state.has("Liberty Pass", world.player) and state.has("S.S. Ticket", world.player)
        region_connections.connections.append(RegionConnectionData(
            "Liberty Garden", "P2 Laboratory Outside", "Virtual", (), "Sailing with Liberty Pass",
            rule=has_liberty_pass,
            inclusion_rule=add_ss_ticket_enabled,
            one_way=False,
            fixed=True
        ))

        def has_liberty_pass_and_ss_ticket(state: CollectionState, world: "PokemonBWWorld") -> bool:
                return state.has("Liberty Pass", world.player) and state.has("S.S. Ticket", world.player)
        def has_encountered_victini(state: CollectionState, world: "PokemonBWWorld") -> bool:
                return state.has("[Event] Encounter Victini", world.player)
        region_connections.connections.append(RegionConnectionData(
            "Liberty Garden", "Undella Town", "Virtual", (), "Sailing with Liberty Pass and S.S. Ticket",
            rule=AND(has_liberty_pass_and_ss_ticket, has_encountered_victini),
            rule_2=has_liberty_pass_and_ss_ticket,
            inclusion_rule=lambda world: world.add_ss_ticket,
            one_way=False,
            fixed=True
        ))


        # Pinwheel Forest Access
        def pinwheel_forest_grunts_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            if "loot_sack" in world.pinwheel_forest_access and "or" not in world.pinwheel_forest_access:
                return state.has("Loot Sack", world.player)
            if "lenora" in world.pinwheel_forest_access:
                return state.has("Loot Sack", world.player) or state.has("[Event] Defeating Lenora", world.player)
            if "cut" in world.pinwheel_forest_access:
                return True

        def pinwheel_forest_bridges_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ("loot_sack" in world.pinwheel_forest_access and "cut" not in world.pinwheel_forest_access) or can_use_cut(state, world)

        def pinwheel_forest_twins_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            return ("loot_sack" in world.pinwheel_forest_access and "cut" not in world.pinwheel_forest_access) or state.has("Loot Sack", world.player)

        regions.region_list["Pinwheel Forest Center South"] = RegionData(
            "Dungeon", 155, True, full_map=False, inclusion_rule=None
        )
        regions.region_list["Pinwheel Forest Center North"] = RegionData(
            "Dungeon", 155, True, full_map=False, inclusion_rule=None
        )
        for connection in region_connections.connections:
            if connection.entrance_name == "Pinwheel Forest [blocking grunts]":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Pinwheel Forest Center South", 
                                                                          rule=pinwheel_forest_grunts_rule))
                break
            if connection.entrance_name == "Pinwheel Forest [blocking shadow triad member]":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(region_1="Pinwheel Forest Center North"))
                break
            if connection.entrance_name == "Pinwheel Forest [blocking old man]":
                region_connections.connections.remove(connection)
                region_connections.connections.append(
                    connection._replace(region_1="Pinwheel Forest Center North"))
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
        trainer_replacements = []
        for trainer in trainer_table:
            if trainer.name == "Millie" and trainer.region == "Pinwheel Forest West":
                trainer_replacements.append((trainer, trainer._replace(region="Pinwheel Forest Center North")))
            if trainer.name == "Sammy" and trainer.region == "Pinwheel Forest West":
                trainer_replacements.append((trainer, trainer._replace(region="Pinwheel Forest Center South")))
            if trainer.name == "Eva" and trainer.region == "Pinwheel Forest West":
                trainer_replacements.append((trainer, trainer._replace(region="Pinwheel Forest Center South")))
        for trainer, replacement in trainer_replacements:
            trainer_table.remove(trainer)
            trainer_table.append(replacement)


        # Dragonspiral Tower Extra Boulder
        def dragonspiral_tower_2f_boulder_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            if world.options.plugin_options.value.get("extra_logic", {}).get("dragonspiral_tower_extra_boulder", False):
                return can_use_strength(state, world)
            return True

        def randomized_dark_area_dragonspiral_tower(state: CollectionState, world: "PokemonBWWorld") -> bool:
            return dark_cave(state, world) or "Dragonspiral Tower" not in world.dark_areas

        regions.region_list["Dragonspiral Tower 2F South Entrance"] = RegionData(
            "Dungeon", 208, True, full_map=False, inclusion_rule=None
        )

        for connection in region_connections.connections:
            if connection.entrance_name == "Dragonspiral Tower [1F-2F door]":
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
        def victory_road_4f_boulder_rule(state: CollectionState, world: "PokemonBWWorld") -> bool:
            if "strength_required" in world.options.plugin_options.value.get("extra_logic", {}).get("victory_road_4f_boulder", "vanilla"):
                return can_use_strength(state, world)
            return True

        def randomized_dark_area_victory_road(state: CollectionState, world: "PokemonBWWorld") -> bool:
            return dark_cave(state, world) or "Dragonspiral Tower" not in world.dark_areas

        regions.region_list["Victory Road 4F Left Cave Southwest Entrance"] = RegionData(
            "Dungeon", 224, True, full_map=False, inclusion_rule=None
        )
        regions.region_list["Victory Road 4F Left Cave Trainer"] = RegionData(
            "Dungeon", 224, True, full_map=False, inclusion_rule=None
        )

        for connection in region_connections.connections:
            if connection.entrance_name == "Victory Road [3F-4F left stairs]":
                region_connections.connections.remove(connection)
                region_connections.connections.append(connection._replace(region_2="Victory Road 4F Left Cave Southwest Entrance", 
                                                                          rule=randomized_dark_area_victory_road))
                break
            if connection.entrance_name == "Victory Road 4F Left Cave East [ledge]":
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

        trainer_replacements = []
        for trainer in trainer_table:
            if trainer.name == "Logan" and trainer.region == "Victory Road 4F Left Cave West":
                trainer_replacements.append((trainer, trainer._replace(region="Victory Road 4F Left Cave Trainer")))
        for trainer, replacement in trainer_replacements:
            trainer_table.remove(trainer)
            trainer_table.append(replacement)


        # Route 13 Boulder
        def route_13_boulder_enabled(world: "PokemonBWWorld") -> bool:
            if "boulder" not in world.options.plugin_options.value.get("extra_logic", {}).get("route_13_roadblocks", "wingulls"):
                return False
            return True
        if route_13_boulder_enabled:
            for connection in region_connections.connections:
                if connection.entrance_name == "Route 13 North East [blocking strength boulder or over water]":
                    region_connections.connections.remove(connection)
                    region_connections.connections.append(connection._replace(rule=can_use_surf or can_use_strength,
                                                                              rule_2=can_use_surf))
                    break


        # Dreamyard Boulder
        def dreamyard_boulder_enabled(world: "PokemonBWWorld") -> bool:
            if not world.options.plugin_options.value.get("extra_logic", {}).get("dreamyard_boulder", False):
                return False
            return True
        if dreamyard_boulder_enabled:
            for connection in region_connections.connections:
                if connection.entrance_name == "Dreamyard South [strength boulder]":
                    region_connections.connections.remove(connection)
                    region_connections.connections.append(connection._replace(rule=None,
                                                                              rule_2=can_use_strength)
                                                                            )
                    break


        # Giant Chasm Cut Trees
        def giant_chasm_trees_enabled(world: "PokemonBWWorld") -> bool:
            if not world.options.plugin_options.value.get("extra_logic", {}).get("giant_chasm_cut_trees", False):
                return False
            return True
        if giant_chasm_trees_enabled:
            for connection in region_connections.connections:
                if connection.entrance_name == "Giant Chasm Crater [center pond]":
                    region_connections.connections.remove(connection)
                    region_connections.connections.append(connection._replace(rule=can_use_cut))
                    break


        # Rock Smash Encounters
        def add_cave_connection_enabled(world: "PokemonBWWorld") -> bool:
            return world.options.plugin_options.value.get("extra_logic", {}).get("add_cave_connection", False)
        def dreamyard_basement_rocks_enabled(world: "PokemonBWWorld") -> bool:
            return world.options.plugin_options.value.get("extra_logic", {}).get("dreamyard_basement_rocks", False)
        def route_13_rocks_enabled(world: "PokemonBWWorld") -> bool:
            if "rocks" not in world.route_13_roadblocks:
                return False
            return True

        if route_13_rocks_enabled:
            for connection in region_connections.connections:
                if connection.region_1 == "Route 13 South" and connection.region_2 == "Undella Town Gate":
                    region_connections.connections.remove(connection)
                    region_connections.connections.append(connection._replace(
                        rule=can_use_rock_smash
                    ))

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



    def create_items_main_only(self, item_pool: list["PokemonBWItem"]):
        from BaseClasses import LocationProgressType

        def route_13_rocks_enabled(world: "PokemonBWWorld") -> bool:
            if "rocks" not in world.route_13_roadblocks:
                return False
            return True
        if self.get_option("add_cave_connection", False) or route_13_rocks_enabled or self.get_option("dreamyard_basement_rocks", False):
            for item in item_pool:
                if item.name == "TM94 Rock Smash":
                    item.classification = ItemClassification.progression

        # Add S.S. Ticket
        if self.get_option("add_ss_ticket", False):
            if item.name == "S.S. Ticket":
                item.classification = ItemClassification.progression
            else:
                item_pool.append(self.new_item("S.S. Ticket", ItemClassification.progression))
        
        # Add Pass
        if self.get_option("add_pass", False):
            if item.name == "Maglev Pass":
                item.classification = ItemClassification.progression
            else:
                item_pool.append(self.new_item("Maglev Pass", ItemClassification.progression))



    def generate_early(self):
        from worlds.pokemon_bw.data.pokemon.movesets_tm_hm import table as moveset_table
        from .utils import TOWN_LIST, DEFAULT_STARTING_TOWN, ALL_DARK_AREAS, DEFAULT_DARK_AREAS

        # HMs
        self.world.rock_smash_species = set(name for name, data in moveset_table.items() if "TM94" in data.tm_hm_moves)
        self.world.hm_badge_requirement = self.get_option("hm_badge_requirement", False)
        self.world.hm_without_teaching = self.get_option("hm_without_teaching", False)


        # Force Dowsing Machine
        self.world.force_dowsing_mchn = self.get_option("force_dowsing_mchn", False)


        # Randomize Starting Town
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


        # Cynthia Requirement
        cynthia_requirement: list[str] = self.get_option("cynthia_requirement", [], list, support_weighting=False)
        self.slot_data["cynthia_requirement"] = cynthia_requirement
        requirement_counts = self.get_option("requirement_counts", {}, dict, support_weighting=False)
        self.slot_data["requirement_counts"] = requirement_counts
        self.world.cynthia_gyms = requirement_counts.get("Cynthia Gyms", 0) if "Gyms" in cynthia_requirement else 0
        self.world.cynthia_badges = requirement_counts.get("Cynthia Badges", 0) if "Badges" in cynthia_requirement else 0
        self.world.cynthia_requirement = cynthia_requirement

        # Dark Areas
        dark_areas_list: list[str] = self.get_option("dark_areas", DEFAULT_DARK_AREAS, list, support_weighting=False).copy()
        
        if "_All" in dark_areas_list:
            dark_areas_list = ALL_DARK_AREAS
        elif "_Random" in dark_areas_list:
            for area in ALL_DARK_AREAS:
                if area not in dark_areas_list and self.random.random() < 0.5:
                    dark_areas_list.append(area)

        self.world.dark_areas = dark_areas_list
        self.slot_data["dark_areas"] = dark_areas_list


        # add_item
        self.world.add_ss_ticket = self.get_option("add_ss_ticket", False)
        self.world.add_pass = self.get_option("add_pass", False)


        # Roadblocks
        self.world.add_cave_connection = self.get_option("add_cave_connection", False)
        self.world.pinwheel_forest_access = self.get_option("pinwheel_forest_access", "loot_sack_or_lenora")
        self.world.route_13_roadblocks = self.get_option("route_13_roadblocks", "wingulls")



    def write_patch(self, opened_zipfile: ZipFile):
        import orjson

        if self.get_option("add_cave_connection", False):
            opened_zipfile.writestr("extra_logic.json", orjson.dumps({
                "Wellspring Cave 1F - Rock Smash Encounter": self.world.static_encounter["Wellspring Cave 1F - Rock Smash Encounter"].species_id[0],
                "Challenger's Cave B1F - Rock Smash Encounter": self.world.static_encounter["Challenger's Cave B1F - Rock Smash Encounter"].species_id[0],
            }))

        if "rocks" in self.get_option("route_13_roadblocks", "wingulls"):
            opened_zipfile.writestr("extra_logic.json", orjson.dumps({
                "Route 13 - Rock Smash Encounter": self.world.static_encounter["Route 13 - Rock Smash Encounter"].species_id[0],
            }))

        if self.get_option("dreamyard_basement_rocks", False):
            opened_zipfile.writestr("extra_logic.json", orjson.dumps({
                "Dreamyard Basement - Rock Smash Encounter": self.world.static_encounter["Dreamyard Basement - Rock Smash Encounter"].species_id[0],
            }))



    def patch(self):
        import orjson
        from worlds.pokemon_bw.patch.script_editing import disassemble, assemble, Line
        from .utils import DEFAULT_STARTING_TOWN, STARTING_HOUSES, EXTRA_EXITS, DARK_AREA_ZONES, set_warp_target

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


        # Force Dowsing MCHN
        loaded_file = pkgutil.get_data(__name__, f"files/a057/865")
        narc_file = self.get_from_narc("a/0/5/7", 865)
        self.otpp_patch_array(narc_file, loaded_file)
        if self.world.options.modify_logic.is_require_dowsing and self.get_option("force_dowsing_mchn", False):
            script_bytes_865 = self.get_from_narc("a/0/5/7", 865)
            script_file_865 = disassemble(script_bytes_865)
            script_0_address = script_file_865.find_label(script_file_865.script_links[0]) + 1
            while (line := script_file_865.lines[script_0_address].parts)[0] != "VMReturn":
                script_0_address += 1
                if line.parts[0] == "WorkCmpConst" and line.parts[1] == 0x8020 and line.parts[2] == 0:
                    line.parts[2] = 1
            script_bytes_865[:] = assemble(script_file_865)


        # Cynthia Requirement
        cynthia_requirement = self.slot_data.get("cynthia_requirement", [])
        requirement_counts = self.slot_data.get("requirement_counts", {})
        cynthia_gyms = requirement_counts.get("Cynthia Gyms", 0)
        cynthia_badges = requirement_counts.get("Cynthia Badges", 0)
        is_cynthia_post_ghetsis = "Post-Ghetsis" in cynthia_requirement

        if cynthia_requirement != []:
            script_bytes_834 = self.get_from_narc("a/0/5/7", 834)
            script_file_834 = disassemble(script_bytes_834)

            if "Badges" in cynthia_requirement:
                script_8_address = script_file_834.find_label(script_file_834.script_links[8]) + 1
                while (line := script_file_834.lines[script_8_address].parts)[0] != "VMHalt":
                    script_8_address += 1
                    if line.parts[0] == "WorkCmpConst" and line.parts[1] == 0x8020 and line.parts[2] == 0:
                        line.parts[2] = cynthia_badges

            if "Gyms" in cynthia_requirement:
                script_8_address = script_file_834.find_label(script_file_834.script_links[8]) + 1
                while (line := script_file_834.lines[script_8_address].parts)[0] != "VMHalt":
                    script_8_address += 1
                    if line.parts[0] == "WorkCmpConst" and line.parts[1] == 0x8021 and line.parts[2] == 0:
                        line.parts[2] = cynthia_gyms

            if is_cynthia_post_ghetsis:
                script_8_address = script_file_834.find_label(script_file_834.script_links[8]) + 1
                while (line := script_file_834.lines[script_8_address].parts)[0] != "VMHalt":
                    script_8_address += 1
                    if line.parts[0] == "WorkCmpConst" and line.parts[1] == 0x8023 and line.parts[2] == 0:
                        line.parts[2] = 1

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
        if self.get_option("add_cave_connection", False):
            for i in [70, 356, 363]:
                loaded_file = pkgutil.get_data(__name__, f"files/a008/add_rock_smash/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/8", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [324, 348, 353]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_rock_smash/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Add Pass
        if self.get_option("add_pass", False):
            for i in [188, 190, 191, 193]:
                loaded_file = pkgutil.get_data(__name__, f"files/a008/add_pass/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/8", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [107, 255]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_pass/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Add S.S. Ticket
        if self.get_option("add_ss_ticket", False):
            for i in [243, 246, 451]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/add_ss_ticket/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [476, 824]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/add_ss_ticket/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [235, 238, 412]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/add_ss_ticket/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)


        # Dragonspiral Tower Extra Boulder
        if self.get_option("dragonspiral_tower_extra_boulder", False):
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/208")
            narc_file = self.get_from_narc("a/1/2/5", 208)
            self.otpp_patch_array(narc_file, loaded_file)


        # Dreamyard Boulder
        dreamyard_boulder = self.get_option("dreamyard_boulder", "south")
        if "north" in dreamyard_boulder:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/152")
            narc_file = self.get_from_narc("a/1/2/5", 152)
            self.otpp_patch_array(narc_file, loaded_file)


        # Dreamyard Basement Rocks
        if self.get_option("dreamyard_basement_rocks", False):
            loaded_file = pkgutil.get_data(__name__, f"files/a125/add_rock_smash/153")
            narc_file = self.get_from_narc("a/1/2/5", 153)
            self.otpp_patch_array(narc_file, loaded_file)


        # Giant Chasm Cut Trees
        if self.get_option("giant_chasm_cut_trees", False):
            loaded_file = pkgutil.get_data(__name__, f"files/a125/giant_chasm/232_cut_trees")
            narc_file = self.get_from_narc("a/1/2/5", 232)
            self.otpp_patch_array(narc_file, loaded_file)


        # Route 13 Roadblocks
        route_13_roadblocks = self.get_option("route_13_roadblocks", "wingulls")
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
        victory_road_boulder = self.get_option("victory_road_4f_boulder", "vanilla")
        if "strength_required" in victory_road_boulder:
            loaded_file = pkgutil.get_data(__name__, f"files/a125/strength_boulders/224")
            narc_file = self.get_from_narc("a/1/2/5", 224)
            self.otpp_patch_array(narc_file, loaded_file)


        # Rock Smash Encounters
        loaded_file = pkgutil.get_data(__name__, f"files/a057/giant_chasm/873")
        narc_file = self.get_from_narc("a/0/5/7", 873)
        self.otpp_patch_array(narc_file, loaded_file)

        cave_connection = self.get_option("add_cave_connection", False)
        dreamyard_rocks = self.get_option("dreamyard_basement_rocks", False)
        route_13_rocks = "rocks" in self.get_option("route_13_roadblocks", "wingulls")

        if cave_connection or dreamyard_rocks or route_13_rocks:
            patch_data: dict[str, ...] = orjson.loads(self.patch_instance.files.get("extra_logic.json", b'{}'))
            script_bytes_873 = self.get_from_narc("a/0/5/7", 873)
            script_file_873 = disassemble(script_bytes_873)
            script_13_address = script_file_873.find_label(script_file_873.script_links[13]) + 1
            while (line := script_file_873.lines[script_13_address].parts)[0] != "VMReturn":
                script_13_address += 1

                if cave_connection:
                    if line.parts[0] == "WorkSetConst" and line.parts[1] == 0x8012 and line.parts[2] == 524:
                        line.parts[2] = patch_data["Wellspring Cave 1F - Rock Smash Encounter"]
                    if line.parts[0] == "WorkSetConst" and line.parts[1] == 0x8012 and line.parts[2] == 525:
                        line.parts[2] = patch_data["Challenger's Cave B1F - Rock Smash Encounter"]

                if dreamyard_rocks:
                    if line.parts[0] == "WorkSetConst" and line.parts[1] == 0x8012 and line.parts[2] == 557:
                        line.parts[2] = patch_data["Dreamyard Basement - Rock Smash Encounter"]

                if route_13_rocks:
                    if line.parts[0] == "WorkSetConst" and line.parts[1] == 0x8012 and line.parts[2] == 558:
                        line.parts[2] = patch_data["Route 13 - Rock Smash Encounter"]

            script_bytes_873[:] = assemble(script_file_873)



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
                Line("command", ["WorkSetConst", 0x40E7, 1]),
            ]
            script_bytes_866[:] = assemble(script_file_866)

            # Required
            for i in [21, 67, 112, 163, 271, 280, 283, 349, 353, 356, 385, 428, 429, 435]:
                loaded_file = pkgutil.get_data(__name__, f"files/a003/{i:03d}")
                narc_file = self.get_from_narc("a/0/0/3", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [12, 32, 124, 214, 310, 510, 634, 642, 648, 652, 706, 780, 792, 794, 824, 864, 866]:
                loaded_file = pkgutil.get_data(__name__, f"files/a057/{i:03d}")
                narc_file = self.get_from_narc("a/0/5/7", i)
                self.otpp_patch_array(narc_file, loaded_file)
            for i in [16, 62, 317, 321, 397]:
                loaded_file = pkgutil.get_data(__name__, f"files/a125/{i:03d}")
                narc_file = self.get_from_narc("a/1/2/5", i)
                self.otpp_patch_array(narc_file, loaded_file)

            # Options
            ov_21 = self.get_overlay(21)
            ov_21[0x036f8:0x036fa] = b'\xc0\x46'  # Makes the water interactable without a Pokémon that knows Surf
            badge_req = self.get_option("hm_badge_requirement", False)
            no_teaching = self.get_option("hm_without_teaching", False)
            if badge_req and no_teaching:
                a057_867 = "badge_no_teaching"
            elif badge_req:
                a057_867 = "badge"
            elif no_teaching:
                a057_867 = "vanilla_no_teaching"
            else:
                a057_867 = "vanilla"
            loaded_file = pkgutil.get_data(__name__, f"files/a057/867_{a057_867}")
            narc_file = self.get_from_narc("a/0/5/7", 867)
            self.otpp_patch_array(narc_file, loaded_file)

            pinwheel_access = self.get_option("pinwheel_forest_access", "loot_sack_or_lenora")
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

            if self.get_option("add_ss_ticket", False):
                loaded_file = pkgutil.get_data(__name__, f"files/a057/470_ss_ticket")
                narc_file = self.get_from_narc("a/0/5/7", 470)
                self.otpp_patch_array(narc_file, loaded_file)




# Just run this python script and it will pack this plugin into an apworld file for you.
# Note that any file or folder that contains "_temp" in its name will be ignored and the archipelago.json that's
# bundled will be overwritten.
if __name__ == '__main__':
    from data.build import build

    build(Plugin.name, Plugin.version, Plugin.author)
