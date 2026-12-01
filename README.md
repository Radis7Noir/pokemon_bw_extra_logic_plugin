# Pokémon BW Extra Logic APworld Plugin
An optional APworld that adds new logic to the main BW APworld

The latest version of this plugin (v2.0.x) is comptabile with v0.4.x of the main BW APworld.

## Important Note
The host MUST have the plugin installed before generating to ensure the logic of the main APworld is properly updated.

## Features
### ROM Changes
- While most changes come directly from options, some of the QoL plugin ROM changes have been ported to ensure compatibility between the two plugins.
- Some of them include:
  - The tutorial skip
  - Roadblocks working from both sides
  - Softlock prevention changes
  - Elite 4 skip

### Options
Check out the [YAML Template](https://github.com/Radis7Noir/pokemon_bw_extra_logic_plugin/blob/main/Pokemon%20Black%20and%20White.yaml#L959) file to see the options and their descriptions.

## Installation
- Download the latest release of the plugin APworld
- Place it in the `custom_worlds` folder of the Archipelago folder
- Restart the AP launcher
- Add the following options to the Black and White YAML under `plugin_options` or use the provided template:
```
  plugin_options:
    extra_logic:
      hm_badge_requirement: 'false'
      hm_without_teaching: 'false'
      randomize_starting_town: 'false'
      starting_town_blacklist: []
      force_dowsing_mchn: 'false'
      cynthia_requirement: []
      requirement_counts:
        Cynthia Badges: 0
        Cynthia Gyms: 0
      dark_areas: ["Wellspring Cave B1F", "Mistralton Cave", "Challengers Cave"]
      add_cave_connection: 'false'
      add_pass: 'false'
      add_ss_ticket: 'false'
      dragonspiral_tower_extra_boulder: 'false'
      dreamyard_boulder: south
      dreamyard_basement_rocks: 'false'
      giant_chasm_cut_trees: 'false'
      pinwheel_forest_access: loot_sack_or_lenora
      route_13_roadblocks: wingulls
      victory_road_4f_boulder: vanilla
```
- Change the above options as seen fit and generate the seed as usual
  - When running the .apwhite/.apblack/.apbw patch, the produced .nds file should include the features that have been activated.

## Credits

### Contributors
- Slimey for creating the BW apworld, the plugin system and helping me with the code. They also wrote a lot of code templates that could be re-used through the file and fixed a lot of my broken code.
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