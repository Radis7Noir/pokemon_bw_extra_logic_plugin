# Pokémon BW Extra Logic APworld Plugin
An optional APworld that adds new logic to the main BW APworld

The latest version of this plugin (v2.1.x) is comptabile with v0.4.10+ of the main BW APworld.

## Important Note
The host MUST have the plugin installed before generating to ensure the logic of the main APworld is properly updated.

## Features
### ROM Changes
- Check out the [ROM Changes](https://github.com/Radis7Noir/pokemon_bw_extra_logic_plugin/blob/main/ROM%20Changes.md) page to see the list of changes.

### Options
- Check out the [YAML Template](https://github.com/Radis7Noir/pokemon_bw_extra_logic_plugin/blob/main/Pokemon%20Black%20and%20White.yaml#L959) file to see the options and their descriptions.

## Installation
- Download the latest release of the plugin APworld
- Place it in the `custom_worlds` folder of the Archipelago folder
- Restart the AP launcher
- Add the following options to the Black and White YAML under `plugin_options` or use the provided template:
```
  plugin_options:
    extra_logic:
      hm_badge_requirement: false
      hm_without_teaching: false
      randomize_starting_town: false
      starting_town_blacklist: []
      force_dowsing_mchn: false
      badge_gates_requirement:
        []
      pokemon_league_requirement:
        ['Badges']
      cynthia_requirement:
        []
      requirement_counts:
        Badge Gates Badges: 0
        Badge Gates Gyms: 0
        Badge Gates HMs: 0
        Badge Gates TMs: 0
        Pokemon League Badges: 8
        Pokemon League Gyms: 0
        Pokemon League HMs: 0
        Pokemon League TMs: 0
        Cynthia Badges: 0
        Cynthia Gyms: 0
        Cynthia HMs: 0
        Cynthia TMs: 0
      dark_areas: ["Wellspring Cave B1F", "Mistralton Cave", "Challengers Cave"]
      add_cave_connection: false
      add_pass: false
      add_ss_ticket: false
      dragonspiral_tower_extra_boulder: false
      dreamyard_boulder: south
      dreamyard_basement_rocks: false
      giant_chasm_cut_trees: false
      pinwheel_forest_access: loot_sack_or_lenora
      route_13_roadblocks: wingulls
      victory_road_4f_boulder: vanilla
```
- Change the above options as seen fit and generate the seed as usual
  - When running the .apwhite/.apblack/.apbw patch, the produced .nds file should include the features that have been activated.

## Credits

### Contributors
- Slimey for creating the BW apworld, the plugin system and helping me with the code. They also wrote a lot of templates that I used to update the logic and fixed a lot of my broken code.
- The PokéTracker Pals team for testing and giving suggestions
  - Pain_Seer
  - palex00
  - Seafo
### Tools and Resources
- The Kingdom of DS Hacking Discord server for various tutorials and offsets
- Multiple AR codes from unknwon contibutors
- FrostsGen5Editor (FrostFalcon)
- CTRMap & CTRMapV (HelloOO7)

## AI Usage Disclosure
This project does not contain AI generated art or assets. Claude (an LLM) was used at the start of the project to:
 - Explain code
 - Debug code
 - Fix code

This should not represent more than 5% of the work done for the entire project and it is no longer used since v2.0.0. Very few of the fixes are still in the code. Everything was reviewed and tested manually.
