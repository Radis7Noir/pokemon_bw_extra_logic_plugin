BADGES = ["Trio Badge", "Basic Badge", "Insect Badge", "Bolt Badge",
            "Quake Badge", "Jet Badge", "Freeze Badge", "Legend Badge"]

GYMS = ["[Event] Defeating leader Cilan/Chili/Cress", "[Event] Defeating leader Lenora",
        "[Event] Defeating leader Burgh", "[Event] Defeating leader Elesa",
        "[Event] Defeating leader Clay", "[Event] Defeating leader Skyla",
        "[Event] Defeating leader Brycen", "[Event] Defeating leader Iris/Drayden"]

HMS = ["HM01 Cut", "HM02 Fly", "HM03 Surf",
            "HM04 Strength", "HM05 Waterfall", "HM06 Dive"]

TMS = ["TM01 Hone Claws", "TM02 Dragon Claw", "TM03 Psyshock", "TM04 Calm Mind", "TM05 Roar",
        "TM06 Toxic", "TM07 Hail", "TM08 Bulk Up", "TM09 Venoshock", "TM10 Hidden Power",
        "TM11 Sunny Day", "TM12 Taunt", "TM13 Ice Beam", "TM14 Blizzard", "TM15 Hyper Beam",
        "TM16 Light Screen", "TM17 Protect", "TM18 Rain Dance", "TM19 Telekinesis", "TM20 Safeguard",
        "TM21 Frustration", "TM22 SolarBeam", "TM23 Smack Down", "TM24 Thunderbolt", "TM25 Thunder",
        "TM26 Earthquake", "TM27 Return", "TM28 Dig", "TM29 Psychic", "TM30 Shadow Ball",
        "TM31 Brick Break", "TM32 Double Team", "TM33 Reflect", "TM34 Sludge Wave", "TM35 Flamethrower",
        "TM36 Sludge Bomb", "TM37 Sandstorm", "TM38 Fire Blast", "TM39 Rock Tomb", "TM40 Aerial Ace",
        "TM41 Torment", "TM42 Facade", "TM43 Flame Charge", "TM44 Rest", "TM45 Attract",
        "TM46 Thief", "TM47 Low Sweep", "TM48 Round", "TM49 Echoed Voice", "TM50 Overheat",
        "TM51 Ally Switch", "TM52 Focus Blast", "TM53 Energy Ball", "TM54 False Swipe", "TM55 Scald",
        "TM56 Fling", "TM57 Charge Beam", "TM58 Sky Drop", "TM59 Incinerate", "TM60 Quash",
        "TM61 Will-o-wisp", "TM62 Acrobatics", "TM63 Embargo", "TM64 Explosion", "TM65 Shadow Claw",
        "TM66 Payback", "TM67 Retaliate", "TM68 Giga Impact", "TM69 Rock Polish", "TM70 Flash",
        "TM71 Stone Edge", "TM72 Volt Switch", "TM73 Thunder Wave", "TM74 Gyro Ball", "TM75 Swords Dance",
        "TM76 Struggle Bug", "TM77 Psych Up", "TM78 Bulldoze", "TM79 Frost Breath", "TM80 Rock Slide",
        "TM81 X-scissor", "TM82 Dragon Tail", "TM83 Work Up", "TM84 Poison Jab", "TM85 Dream Eater",
        "TM86 Grass Knot", "TM87 Swagger", "TM88 Pluck", "TM89 U-Turn", "TM90 Substitute",
        "TM91 Flash Cannon", "TM92 Trick Room", "TM93 Wild Charge", "TM94 Rock Smash", "TM95 Snarl"]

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