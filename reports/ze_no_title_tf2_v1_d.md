# Map analysis: ze_no_title_tf2_v1_d

Source VMF: ze_no_title_tf2_v1_d.vmf  
Entities: **388** total; **294** selected for gameplay analysis  
Entity I/O connections: **327**

## Compatibility signals

| System | Detected |
|---|---:|
| Map round timers (team_round_timer / logic_timer) | 3 |
| Team filters | 3 |
| Teleport entities | 62 |
| Push triggers | 2 |
| Hurt triggers | 46 |
| Stage / round logic entities | 19 |
| Server-command outputs | 93 |
| Client-command outputs | 0 |
| Unclassified Command outputs | 0 |
| Timer-related commands | 0 |

## Spawn entities

- info_player_teamspawn TeamNum=2: 32
- info_player_teamspawn TeamNum=3: 32

## Map-owned server commands

- start_tri / OnTrigger (+0s): say ***10 seconds***
- start_tri / OnTrigger (+7s): say ***Thanks to Hestia reflelia***
- start_tri / OnTrigger (+8s): say ***DJ_tusla Aoba Dus?K P0P***
- start_tri / OnTrigger (+9s): say ***And you playing this map***
- level_case / OnCase01 (+2s): say ***STAGE 1***
- level_case / OnCase01 (+5s): say ***White is Floor and Wall***
- level_case / OnCase02 (+2s): say ***STAGE 2***
- level1_button / OnPressed (+0s): say ***Someone pressed STAGE1 button in Admin room***
- level1_button / OnPressed (+2s): say ***Round will restart in 5 seconds***
- level2_button / OnPressed (+0s): say ***Someone pressed STAGE2 button in Admin room***
- level2_button / OnPressed (+2s): say ***Round will restart in 5 seconds***
- st1_black / OnStartTouch (+0s): say ***Black is Door or Teleport***
- st1_door1_tri / OnStartTouch (+0s): say ***15 seconds***
- st1_door1_tri / OnStartTouch (+10s): say ***5 seconds***
- st1_door1_tri / OnStartTouch (+0s): say ***20 seconds***
- st1_door1_tri / OnStartTouch (+15s): say ***5 seconds***
- st1_b_e / OnStartTouch (+0s): say ***And black is the elevator***
- st1_button1 / OnPressed (+0s): say ***25 seconds***
- st1_button1 / OnPressed (+10s): say ***15 seconds***
- st1_button1 / OnPressed (+20s): say ***5 seconds***
- st1_marble / OnStartTouch (+0s): say ***Marble is button***
- st1_pink / OnStartTouch (+0s): say ***Pink is a ladder***
- st1_tele2_tri / OnStartTouch (+0s): say ***30 seconds***
- st1_tele2_tri / OnStartTouch (+15s): say ***15 seconds***
- st1_tele2_tri / OnStartTouch (+25s): say ***5 seconds***
- st1_door2_tri / OnStartTouch (+0s): say ***40 seconds***
- st1_door2_tri / OnStartTouch (+20s): say ***20 seconds***
- st1_door2_tri / OnStartTouch (+35s): say ***5 seconds***
- st1_tele3_tri / OnStartTouch (+0s): say ***30 seconds***
- st1_tele3_tri / OnStartTouch (+25s): say ***5 seconds***
- st1_tele3_tri / OnStartTouch (+15s): say ***15 seconds***
- st1_trap / OnStartTouch (+0s): say ***Wood is a Trap***
- st1_door3_tri / OnStartTouch (+0s): say ***20 seconds***
- st1_door3_tri / OnStartTouch (+15s): say ***5 seconds***
- st1_tele4_tri / OnStartTouch (+0s): say ***30 seconds***
- st1_tele4_tri / OnStartTouch (+15s): say ***15 seconds***
- st1_tele4_tri / OnStartTouch (+25s): say ***5 seconds***
- st1_door4_tri / OnStartTouch (+0s): say ***Defend this position***
- st1_door4_tri / OnStartTouch (+10s): say ***40 seconds***
- st1_door4_tri / OnStartTouch (+30s): say ***20 seconds***
- st1_door4_tri / OnStartTouch (+40s): say ***10 seconds***
- st1_door4_tri / OnStartTouch (+45s): say ***5 seconds***
- st1_final_tri / OnStartTouch (+46s): say ***30 seconds***
- st1_final_tri / OnStartTouch (+61s): say ***15 seconds***
- st1_final_tri / OnStartTouch (+71s): say ***5 seconds***
- st1_fail / OnStartTouch (+0s): say ***FAIL***
- st1_clear_tri / OnTrigger (+0s): say ***STAGE 1 Complete***
- st1_clear_tri / OnTrigger (+3s): say ***MAP BY Kizan Flandre***
- st2_door1_tri / OnStartTouch (+0s): say ***20 seconds***
- st2_door1_tri / OnStartTouch (+15s): say ***5 seconds***
- st2_start_tri / OnStartTouch (+0s): say ***Remember wood is a trap***
- st2_door2_tri / OnStartTouch (+0s): say ***25 seconds***
- st2_door2_tri / OnStartTouch (+20s): say ***5 seconds***
- st2_tele1_tri / OnStartTouch (+0s): say ***30 seconds***
- st2_tele1_tri / OnStartTouch (+15s): say ***15 seconds***
- st2_tele1_tri / OnStartTouch (+25s): say ***5 seconds***
- st2_door3_tri / OnStartTouch (+0s): say ***15 seconds***
- st2_door3_tri / OnStartTouch (+10s): say ***5 seconds***
- st2_tele2_tri / OnStartTouch (+0s): say ***25 seconds***
- st2_tele2_tri / OnStartTouch (+20s): say ***5 seconds***
- st2_button1 / OnPressed (+0s): say ***20 seconds***
- st2_button1 / OnPressed (+15s): say ***5 seconds***
- st2_button2_1 / OnPressed (+0s): say ***10 seconds***
- st2_button2_2 / OnPressed (+0s): say ***10 seconds***
- st2_button2_3 / OnPressed (+0s): say ***25 seconds***
- st2_button2_3 / OnPressed (+10s): say ***15 seconds***
- st2_button2_3 / OnPressed (+20s): say ***5 seconds***
- st2_boss_fail_relay / OnTrigger (+100s): say ***20 seconds***
- st2_boss_fail_relay / OnTrigger (+120s): say ***FAIL***
- st2_boss_tri / OnTrigger (+33s): say ***Kill the boss in Two minutes***
- st2_boss_pattern_case / OnCase01 (+1s): say ***Hold S Key when Gravity is running***
- st2_boss_pattern_case / OnCase01 (+2s): say ***3***
- st2_boss_pattern_case / OnCase01 (+3s): say ***2***
- st2_boss_pattern_case / OnCase01 (+4s): say ***1***
- st2_boss_pattern_case / OnCase02 (+0s): say ***Upper Laser***
- st2_boss_pattern_case / OnCase02 (+2s): say ***Triggered twice***
- st2_boss_pattern_case / OnCase02 (+1s): say ***Crouch***
- st2_boss_pattern_case / OnCase03 (+0s): say ***Zombies are coming from behind you***
- st2_boss_pattern_case / OnCase04 (+0s): say ***Plasma bullet***
- st2_boss_pattern_case / OnCase05 (+0s): say ***Get ready to jump***
- st2_boss_pattern_case / OnCase06 (+0s): say ***Go to the Front Hurry!!***
- st2_boss_pattern_case / OnCase06 (+5s): say ***Go to the Back Hurry!!***
- st2_boss_pattern_case / OnCase01 (+0s): say ***Gravity***
- st2_escape_relay / OnTrigger (+100s): say ***15 seconds***
- st2_escape_relay / OnTrigger (+110s): say ***5 seconds***
- st2_escape_relay / OnTrigger (+122s): say ***Protect the white cube***
- st2_escape_relay / OnTrigger (+147s): say ***20 seconds***
- st2_escape_relay / OnTrigger (+157s): say ***10 seconds***
- st2_fail_trigger / OnStartTouch (+0s): say ***FAIL***
- st2_clear_tri / OnTrigger (+0s): say ***STAGE 2 Complete***
- st2_clear_tri / OnTrigger (+3s): say ***MAP BY Kizan Flandre***
- st2_clear_tri / OnTrigger (+7s): say ***Thank you for playing***
- st2_clear_tri / OnTrigger (+8s): say ***Map Reset***

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Timer-related commands

No timer-related command strings detected.

## Stage logic

Stage/round-control entities or stage-labelled commands are present. Inspect the structured JSON for full properties and I/O links.
- say ***STAGE 1***
- say ***STAGE 2***
- say ***Someone pressed STAGE1 button in Admin room***
- say ***Someone pressed STAGE2 button in Admin room***
- say ***STAGE 1 Complete***
- say ***STAGE 2 Complete***

## Team filters

- human: TeamNum=3, Negated=Allow entities that match criteria
- zombie: TeamNum=2, Negated=Allow entities that match criteria
- nf: TeamNum=?, Negated=1

## Teleport / push / damage systems

**Teleports** (62)
- start_tele — target=st1_start_des, filter=, StartDisabled=1, spawnflags=1
- st1_tele1_hm — target=st1_tele1_des, filter=human, StartDisabled=1, spawnflags=1
- st1_tele1_zm — target=st1_tele1_des, filter=zombie, StartDisabled=1, spawnflags=1
- st1_fall1_zm — target=st1_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_fall1_zm — target=st1_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_fall1_zm — target=st1_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_afk2_1 — target=st1_afk2_1_des, filter=, StartDisabled=1, spawnflags=1
- st1_afk1 — target=st1_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st1_tele2_zm — target=st1_tele2_des, filter=zombie, StartDisabled=1, spawnflags=1
- st1_tele2_hm — target=st1_tele2_des, filter=human, StartDisabled=1, spawnflags=1
- st1_afk2_2 — target=st1_tele2_des, filter=, StartDisabled=1, spawnflags=1
- st1_fall2_zm — target=st1_tele2_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_afk3_1 — target=st1_afk3_1_des, filter=, StartDisabled=1, spawnflags=1
- st1_tele3_hm — target=st1_afk3_2_des, filter=human, StartDisabled=1, spawnflags=1
- st1_tele3_zm — target=st1_afk3_2_des, filter=zombie, StartDisabled=1, spawnflags=1
- st1_afk3_2 — target=st1_afk3_2_des, filter=, StartDisabled=1, spawnflags=1
- st1_fall3_zm — target=st1_afk3_2_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_afk4_1 — target=st1_afk4_1_des, filter=, StartDisabled=1, spawnflags=1
- st1_tele4 — target=st1_tele4_des, filter=human, StartDisabled=1, spawnflags=1
- st1_afk4_2 — target=, filter=, StartDisabled=1, spawnflags=1
- st1_fall4_zm — target=, filter=zombie, StartDisabled=0, spawnflags=1
- st1_tele5 — target=st1_tele5_des, filter=human, StartDisabled=0, spawnflags=1
- st1_afk5 — target=st1_tele5_des, filter=, StartDisabled=1, spawnflags=1
- st1_afk6 — target=st1_afk6_des, filter=, StartDisabled=1, spawnflags=1
- st1_fall5_zm — target=st1_fall5_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_fall6_zm — target=st1_afk6_des, filter=zombie, StartDisabled=0, spawnflags=1
- st1_clear_tele — target=st1_clear_des, filter=human, StartDisabled=0, spawnflags=1
- st2_fall1_1_zm — target=st2_start_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_fall1_2_zm — target=st2_start_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_afk1 — target=st2_afk1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk1 — target=st2_afk1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk1 — target=st2_afk1_des, filter=, StartDisabled=1, spawnflags=1
- st2_tele1_hm — target=st2_tele1_des, filter=human, StartDisabled=1, spawnflags=1
- st2_tele1_zm — target=st2_tele1_des, filter=zombie, StartDisabled=1, spawnflags=1
- st2_afk2 — target=st2_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk2 — target=st2_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk2 — target=st2_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk2 — target=st2_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_fall2_zm — target=st2_fall2_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_fall2_zm — target=st2_fall2_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_fall3_zm — target=st2_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_tele2_hm — target=st2_tele2_des, filter=human, StartDisabled=1, spawnflags=1
- st2_tele2_zm — target=st2_tele2_des, filter=zombie, StartDisabled=1, spawnflags=1
- st2_afk3 — target=st2_tele2_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk3 — target=st2_tele2_des, filter=, StartDisabled=1, spawnflags=1
- st2_ele_tele — target=st2_ele_des, filter=, StartDisabled=1, spawnflags=1
- st2_fall4_zm — target=st2_fall4_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_tele3_hm — target=st2_tele3_des, filter=human, StartDisabled=1, spawnflags=1
- st2_boss_fall_zm — target=st2_tele3_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_fall_hm_tele — target=st2_boss_hm_fall_des, filter=human, StartDisabled=0, spawnflags=1
- st2_boss_zway_tele — target=, filter=, StartDisabled=1, spawnflags=1
- st2_escape_tele1_hm — target=st2_escape_tele1_des, filter=human, StartDisabled=1, spawnflags=1
- st2_escape_tele1_zm — target=st2_escape_tele1_des, filter=zombie, StartDisabled=1, spawnflags=1
- st2_fall5_zm — target=st2_escape_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_afk5 — target=st2_escape_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_afk4 — target=st2_tele3_des, filter=, StartDisabled=1, spawnflags=1
- st2_escape_tele2 — target=st2_escape_tele2_des, filter=human, StartDisabled=1, spawnflags=1
- st2_afk6 — target=st2_escape_tele1_des, filter=, StartDisabled=1, spawnflags=1
- st2_escape_tele3 — target=st2_escape_tele2_des, filter=human, StartDisabled=1, spawnflags=1
- st2_escape_fall2 — target=st2_escape_tele1_des, filter=zombie, StartDisabled=0, spawnflags=1
- st2_clear_tele_hm — target=st2_clear_hm_des, filter=human, StartDisabled=1, spawnflags=1
- st2_clear_tele_zm — target=st2_clear_zm_des, filter=zombie, StartDisabled=1, spawnflags=1

**Push triggers** (2)
- st2_boss_push — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_boss_grav — target=, filter=, StartDisabled=1, spawnflags=1

**Hurt triggers** (46)
- st1_fall1_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall1_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall1_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall2_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall3_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall4_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fall5_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_fail_nuke — target=, filter=human, StartDisabled=1, spawnflags=1
- st1_fall6_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st1_clear_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- st2_fall1_1_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall1_2_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall2_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall2_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall3_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall4_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall_hm_hurt — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_boss_laser_hurt — target=, filter=, StartDisabled=0, spawnflags=1
- st2_boss_bullet_hurt — target=, filter=, StartDisabled=0, spawnflags=1
- st2_boss_jump_hurt — target=, filter=, StartDisabled=0, spawnflags=1
- st2_boss_down_hurt1 — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_boss_down_hurt2 — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fall5_hm — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_escape_fall_hurt2 — target=, filter=human, StartDisabled=0, spawnflags=1
- st2_fail_nuke — target=, filter=human, StartDisabled=1, spawnflags=1
- st2_clear_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- admin_nuke — target=, filter=, StartDisabled=1, spawnflags=1

## Entity class inventory

| Classname | Count |
|---|---:|
| info_player_teamspawn | 64 |
| trigger_teleport | 62 |
| trigger_hurt | 46 |
| light | 34 |
| trigger_once | 28 |
| func_breakable | 27 |
| info_teleport_destination | 25 |
| logic_relay | 10 |
| env_sprite | 7 |
| func_button | 7 |
| func_ladder | 7 |
| func_movelinear | 7 |
| ambient_generic | 6 |
| path_track | 6 |
| point_template | 6 |
| env_fade | 5 |
| func_wall_toggle | 5 |
| logic_case | 5 |
| func_tracktrain | 3 |
| trigger_multiple | 3 |
| filter_activator_tfteam | 2 |
| func_respawnroom | 2 |
| game_round_win | 2 |
| game_text | 2 |
| info_target | 2 |
| logic_timer | 2 |
| math_counter | 2 |
| trigger_push | 2 |
| env_entity_maker | 1 |
| env_spritetrail | 1 |
| filter_damage_type | 1 |
| info_observer_point | 1 |
| light_environment | 1 |
| point_servercommand | 1 |
| team_round_timer | 1 |
| trigger_teleport_relative | 1 |
| water_lod_control | 1 |

## Interpretation notes

- This is static VMF analysis, not proof of runtime behaviour.
- A BSP-decompiled VMF is a reconstruction. VBSP may have consumed editor-only entities before compilation.
- Unmatched output targets are review hints, not automatically confirmed map errors.
- Confirm important mechanics in-game before changing plugin behaviour.
