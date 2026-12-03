BADGES = ["Trio Badge", "Basic Badge", "Insect Badge", "Bolt Badge",
            "Quake Badge", "Jet Badge", "Freeze Badge", "Legend Badge"]

GYMS = ["[Event] Defeating leader Cilan/Chili/Cress", "[Event] Defeating leader Lenora",
        "[Event] Defeating leader Burgh", "[Event] Defeating leader Elesa",
        "[Event] Defeating leader Clay", "[Event] Defeating leader Skyla",
        "[Event] Defeating leader Brycen", "[Event] Defeating leader Iris/Drayden"]

TOWN_LIST = {
    "Nuvema Town": 0,
    "Accumula Town": 4,
    "Striaton City": 3,
    "Nacrene City": 1,
    "Castelia City": 12,
    "Nimbasa City": 11,
    "Driftveil City": 3,
    "Mistralton City": 1,
    "Icirrus City": 2,
    "Opelucid City": 5,
    "Lacunosa Town": 1,
    "Undella Town": 3,
}

DEFAULT_STARTING_TOWN = "Nuvema Town"

STARTING_HOUSES = {
    #            out_zone, out_warp, in_zone, in_warp
    "Nuvema Town":        (389,   0,   390,   0),
    "Accumula Town":      (397,   4,   405,   0),
    "Striaton City":      (  6,   3,    13,   0),
    "Nacrene City":       ( 16,   1,    21,   0),
    "Castelia City":      ( 28,  12,    42,   0),
    "Nimbasa City":       ( 62,  11,    93,   0),
    "Driftveil City":     ( 96,   3,   102,   0),
    "Mistralton City":    (107,   1,   112,   1),
    "Icirrus City":       (113,   2,   116,   0),
    "Opelucid City":      (120,   5,   127,   0),
    "Lacunosa Town":      (406,   1,   408,   0),
    "Undella Town":       (412,   3,   416,   0),
}

HOUSES_CONNECTIONS = {
    "Nuvema Town": "Player's House",
    "Accumula Town": "Accumula Town North East House",
    "Striaton City": "Striaton City South West House 1F",
    "Nacrene City": "Nacrene City South East Right House",
    "Castelia City": "Passerby Analytics HQ",
    "Nimbasa City": "Battle Institute",
    "Driftveil City": "Driftveil City Lower Left House East of Market",
    "Mistralton City": "Mistralton City East House",
    "Icirrus City": "Icirrus City House North of Pokemon Center",
    "Opelucid City": "Opelucid City West House 1F",
    "Lacunosa Town": "Lacunosa Town South West House",
    "Undella Town": "Undella Town Middle Small Villa",
}

EXTRA_EXITS = {
    "Mistralton City": (0, 2),  # The Mistralton City house has three 1-tile warps for some reason
}

ALL_DARK_AREAS = [
    "Striaton Gym", "Nacrene Gym", "Castelia Gym", "Nimbasa Gym",
    "Driftveil Gym", "Mistralton Gym", "Icirrus Gym", "Opelucid Gym",
    "Dreamyard Basement", "Wellspring Cave 1F", "Wellspring Cave B1F",
    "Pinwheel Forest", "Relic Castle Pre-Sand Room", "Relic Castle Post-Sand Room",
    "Cold Storage", "Mistralton Cave", "Guidance Chamber", "Chargestone Cave",
    "Celestial Tower", "Twist Mountain", "Dragonspiral Tower",
    "Challengers Cave", "Victory Road", "Giant Chasm"
]

DEFAULT_DARK_AREAS = [
    "Wellspring Cave B1F",
    "Mistralton Cave",
    "Challengers Cave"
]

DARK_AREA_ZONES = {
    "Striaton Gym": (7),
    "Nacrene Gym": (18, 19),
    "Castelia Gym": (29),
    "Nimbasa Gym": (63),
    "Driftveil Gym": (97, 98),
    "Mistralton Gym": (108),
    "Icirrus Gym": (114),
    "Opelucid Gym": (121),
    "Dreamyard Basement": (153),
    "Wellspring Cave 1F": (324),
    "Wellspring Cave B1F": (325),
    "Pinwheel Forest": (155),
    "Relic Castle Pre-Sand Room": (160, 161, 162, 163, 164, 190),
    "Relic Castle Post-Sand Room": (range(166, 190)),
    "Cold Storage": (192, 193),
    "Mistralton Cave": (333, 334),
    "Guidance Chamber": (335),
    "Chargestone Cave": (range(195, 198)),
    "Celestial Tower": (range(339, 342)),
    "Twist Mountain": (range(200, 204)),
    "Dragonspiral Tower": (range(207, 213)),
    "Challengers Cave": (range(352, 355)),
    "Victory Road": (range(215, 230)),
    "Giant Chasm": (231, 234),
}

#  Warp helpers
def warp_offset(zone_file: bytearray, warp_id: int) -> int:
    # get warp offset in zone file
    return 8 + 20 * zone_file[4] + 36 * zone_file[5] + 20 * warp_id


def set_warp_target(zone_file: bytearray, warp_id: int, dest_zone: int, dest_warp: int) -> None:
    offset = warp_offset(zone_file, warp_id)
    # write new zone ID + warp ID
    zone_file[offset:offset + 4] = (dest_zone.to_bytes(2, "little") + dest_warp.to_bytes(2, "little"))