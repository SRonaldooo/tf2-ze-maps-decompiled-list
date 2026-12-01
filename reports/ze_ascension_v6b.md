# Map analysis: ze_ascension_v6b

Source VMF: ze_ascension_v6b.vmf  
Entities: **1455** total; **169** selected for gameplay analysis  
Entity I/O connections: **214**

## Compatibility signals

| System | Detected |
|---|---:|
| Map round timers (team_round_timer / logic_timer) | 1 |
| Team filters | 5 |
| Teleport entities | 38 |
| Push triggers | 0 |
| Hurt triggers | 17 |
| Stage / round logic entities | 17 |
| Server-command outputs | 41 |
| Client-command outputs | 0 |
| Unclassified Command outputs | 0 |
| Timer-related commands | 9 |

## Spawn entities

- info_player_teamspawn TeamNum=2: 8
- info_player_teamspawn TeamNum=3: 32

## Map-owned server commands

- Relay_Level1 / OnTrigger (+12s): ze_map_say {collectors} **Chapter I: Streets**
- Relay_Level1 / OnTrigger (+0s): ze_map_timer 20
- Relay_Level2 / OnTrigger (+12s): ze_map_say {collectors} **Chapter II: Rooftops**
- Relay_Level2 / OnTrigger (+0s): ze_map_timer 20
- logic_auto / OnMultiNewRound (+5s): ze_map_say {gold} **This map is made by T-Revvington.**
- logic_auto / OnMultiNewRound (+2s): ze_map_say {gold} **Welcome to ze_ascension_v6.**
- Relay_Perm_Branch / OnTrigger (+0s): ze_map_say {collectors} ** This gets executed every round now**
- trigger_teleport_activator_08 / OnStartTouch (+1s): ze_map_say {collectors} **The finale will begin when you press the button. Prepare!**
- trigger_wincon1 / OnStartTouch (+2s): ze_map_say {collectors} **Humans win.**
- trigger_nuke / OnStartTouch (+38s): ze_map_say {collectors} **Final Door is now closing.**
- trigger_nuke / OnStartTouch (+0s): ze_map_say {collectors} **Nuke Button has been pressed.**
- trigger_nuke / OnStartTouch (+8s): ze_map_timer 30
- gate_final / OnFullyClosed (+1s): ze_map_say {collectors} **The nuke has dropped. Brace for impact.**
- trigger_lvl2_bridge_expansion / OnStartTouch (+30s): ze_map_say {collectors} **Bridge has now been fully extended.**
- trigger_lvl2_bridge_expansion / OnStartTouch (+0s): ze_map_say {collectors} **Bridge will be fully extended in 30 seconds.**
- trigger_lvl2_bridge_expansion / OnStartTouch (+0s): ze_map_timer 30
- trigger_helicopter / OnStartTouch (+0s): ze_map_say {collectors} **Helicopter will take off in 60 seconds.**
- trigger_helicopter / OnStartTouch (+60s): ze_map_say {collectors} **Helicopter is now taking off.**
- trigger_helicopter / OnStartTouch (+0s): ze_map_timer 60
- trigger_lvl5_gate_01 / OnStartTouch (+0s): ze_map_say {collectors} **SOMETHING IS HORRIBLY WRONG**
- trigger_lvl1_gate_01 / OnStartTouch (+30s): ze_map_say {collectors} **Explosives will detonate in 30 seconds.**
- trigger_lvl1_gate_01 / OnStartTouch (+55s): ze_map_say {collectors} **Explosives will detonate in 5 seconds.**
- trigger_lvl1_gate_01 / OnStartTouch (+60s): ze_map_say {collectors} **Barricade destroyed! Get to the Tower!**
- trigger_lvl1_gate_01 / OnStartTouch (+0s): ze_map_say {collectors} **Explosives have been placed. They will explode in 60 seconds.**
- trigger_lvl1_gate_01 / OnStartTouch (+0s): ze_map_timer 90
- trigger_lvl1_intro / OnStartTouch (+0s): ze_map_say {collectors} **We need to reach the tower with the bright red lights.**
- trigger_lvl1_intro / OnStartTouch (+3s): ze_map_say {collectors} **We need to destroy the barricade at the end of the road. Place your explosives.**
- trigger_lvl1_gate_02 / OnStartTouch (+90s): ze_map_say {collectors} **Tower Gate now opening. Get inside!**
- trigger_lvl1_gate_02 / OnStartTouch (+85s): ze_map_say {collectors} **Tower Gate opens in 5 seconds.**
- trigger_lvl1_gate_02 / OnStartTouch (+0s): ze_map_say {collectors} **Tower Gate opens in 90 seconds.**
- trigger_lvl1_gate_02 / OnStartTouch (+60s): ze_map_say {collectors} **Tower Gate opens in 30 seconds.**
- trigger_lvl1_gate_02 / OnStartTouch (+30s): ze_map_say {collectors} **Tower Gate opens in 60 seconds.**
- trigger_lvl1_gate_02 / OnStartTouch (+10s): ze_map_say {collectors} **Zombies can move between tunnels!**
- trigger_lvl1_gate_02 / OnStartTouch (+0s): ze_map_timer 90
- trigger_lvl1_gate_03 / OnStartTouch (+0s): ze_map_say {collectors} **The finale will begin when you press the button. Prepare!**
- trigger_lvl2_gate_02 / OnStartTouch (+30s): ze_map_say {collectors} **Gate 2 has opened.**
- trigger_lvl2_gate_02 / OnStartTouch (+0s): ze_map_timer 30
- trigger_woodenplanks_01 / OnStartTouch (+0s): ze_map_say {collectors} **Planks acquired. Planks being placed in 15 seconds.**
- trigger_woodenplanks_01 / OnStartTouch (+15s): ze_map_say {collectors} **Planks placed.**
- trigger_lvl2_gate_01 / OnStartTouch (+30s): ze_map_say {collectors} **Gate 1 has opened.**
- trigger_lvl2_gate_01 / OnStartTouch (+0s): ze_map_timer 30

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Timer-related commands

- ze_map_timer 20
- ze_map_timer 20
- ze_map_timer 30
- ze_map_timer 30
- ze_map_timer 60
- ze_map_timer 90
- ze_map_timer 90
- ze_map_timer 30
- ze_map_timer 30

## Stage logic

Stage/round-control entities or stage-labelled commands are present. Inspect the structured JSON for full properties and I/O links.

## Team filters

- filter_humansonly: TeamNum=3, Negated=0
- filter_zombiesonly: TeamNum=2, Negated=0
- filter_secretTeleport: TeamNum=?, Negated=0
- filter_isSpy: TeamNum=?, Negated=0
- filter_isTaunting: TeamNum=?, Negated=0

## Teleport / push / damage systems

**Teleports** (38)
- trigger_teleport_chapter1intro — target=destination_teleport_chapter1intro, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_05 — target=randomizedlocations, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_07 — target=destination_teleport_lvl2_7, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_07 — target=destination_teleport_lvl2_7, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_07 — target=destination_teleport_lvl2_7, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_08 — target=destination_teleport_lvl2_8, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_final — target=destination_teleport_lvl2_final, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter5intro_zombie — target=destination_teleport_chapter5intro_zombie, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter4intro_zombie — target=destination_teleport_chapter4intro_zombie, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter3intro_zombie — target=destination_teleport_chapter3intro_zombie, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter2intro_zombie — target=destination_teleport_chapter2intro_zombie, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter5intro — target=destination_teleport_chapter5intro, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter4intro — target=destination_teleport_chapter4intro, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter3intro — target=destination_teleport_chapter3intro, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_07 — target=destination_teleport_lvl2_7, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter2intro — target=destination_teleport_chapter2intro, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_06 — target=randomizedlocations, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_04 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_fall — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_01a — target=destination_teleport_lvl1_01a, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_02 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_02 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_01b — target=destination_teleport_lvl1_01b, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_02 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_02 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_chapter1intro_zombie — target=destination_teleport_chapter1intro_zombie, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl2_03 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_03 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_03 — target=randomized, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_03 — target=randomized, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_03 — target=randomized, filter=filter_zombiesonly, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl5_01 — target=destination_teleport_lvl5_01, filter=filter_humansonly, StartDisabled=1, spawnflags=1
- trigger_teleport_fall — target=randomized, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport_lvl2_02 — target=randomized, filter=, StartDisabled=1, spawnflags=1
- trigger_teleport_lvl1_04 — target=destination_teleport_lvl1_04, filter=filter_humansonly, StartDisabled=0, spawnflags=1
- trigger_teleport_fall — target=randomized, filter=filter_humansonly, StartDisabled=0, spawnflags=1
- trigger_teleport_secret_01 — target=destination_teleport_secret_01, filter=filter_secretTeleport, StartDisabled=0, spawnflags=1
- trigger_teleport_secret_01 — target=destination_teleport_secret_01, filter=filter_secretTeleport, StartDisabled=0, spawnflags=1

**Push triggers** (0)
- None detected

**Hurt triggers** (17)
- hurt_helicopterblades — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_humansshouldntbehere — target=, filter=filter_humansonly, StartDisabled=0, spawnflags=1
- hurt_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- hurt_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- hurt_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_humansshouldntbehere — target=, filter=filter_humansonly, StartDisabled=0, spawnflags=1
- hurt_humansshouldntbehere — target=, filter=filter_humansonly, StartDisabled=0, spawnflags=1
- hurt_damage_secret — target=, filter=, StartDisabled=1, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1
- hurt_falldamage — target=, filter=, StartDisabled=0, spawnflags=1

## Entity class inventory

| Classname | Count |
|---|---:|
| prop_static | 665 |
| light | 154 |
| prop_dynamic | 123 |
| func_detail | 85 |
| path_track | 62 |
| info_teleport_destination | 44 |
| func_nobuild | 42 |
| info_player_teamspawn | 40 |
| trigger_teleport | 38 |
| info_particle_system | 37 |
| prop_dynamic_override | 34 |
| trigger_hurt | 17 |
| func_breakable | 13 |
| training_annotation | 13 |
| trigger_once | 13 |
| logic_case | 10 |
| func_brush | 9 |
| ambient_generic | 8 |
| func_door | 7 |
| info_observer_point | 6 |
| env_explosion | 4 |
| func_tracktrain | 3 |
| logic_relay | 3 |
| trigger_multiple | 3 |
| filter_activator_tfteam | 2 |
| game_round_win | 2 |
| info_target | 2 |
| logic_auto | 2 |
| env_fire | 1 |
| env_fog_controller | 1 |
| filter_multi | 1 |
| filter_tf_class | 1 |
| filter_tf_condition | 1 |
| func_movelinear | 1 |
| func_respawnroom | 1 |
| light_environment | 1 |
| logic_branch | 1 |
| math_counter | 1 |
| point_servercommand | 1 |
| point_template | 1 |
| sky_camera | 1 |
| team_round_timer | 1 |

## Interpretation notes

- This is static VMF analysis, not proof of runtime behaviour.
- A BSP-decompiled VMF is a reconstruction. VBSP may have consumed editor-only entities before compilation.
- Unmatched output targets are review hints, not automatically confirmed map errors.
- Confirm important mechanics in-game before changing plugin behaviour.
