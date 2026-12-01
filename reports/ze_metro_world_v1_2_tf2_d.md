# Map analysis: ze_metro_world_v1_2_tf2_d

Source VMF: ze_metro_world_v1_2_tf2_d.vmf  
Entities: **2212** total; **175** selected for gameplay analysis  
Entity I/O connections: **316**

## Compatibility signals

| System | Detected |
|---|---:|
| Map round timers (team_round_timer / logic_timer) | 0 |
| Team filters | 2 |
| Teleport entities | 27 |
| Push triggers | 4 |
| Hurt triggers | 6 |
| Stage / round logic entities | 7 |
| Server-command outputs | 115 |
| Client-command outputs | 0 |
| Unclassified Command outputs | 0 |
| Timer-related commands | 1 |

## Spawn entities

- info_player_teamspawn TeamNum=2: 16
- info_player_teamspawn TeamNum=3: 16

## Map-owned server commands

- func_button / OnPressed (+0s): say *** Elevator arrives in 15 seconds. ***
- func_button / OnPressed (+14s): say *** It is here! ***
- func_breakable / OnBreak (+0s): say *** !? ***
- func_breakable / OnBreak (+1s): say *** RUN BACK TO THE LIFT! ***
- func_breakable / OnBreak (+1.5s): say *** RUN BACK TO THE LIFT! ***
- func_breakable / OnBreak (+2s): say *** RUN BACK TO THE LIFT! ***
- func_breakable / OnBreak (+5s): say *** DESTRUCTION IN 80 SECONDS ***
- func_breakable / OnBreak (+25s): say *** DESTRUCTION IN 60 SECONDS ***
- func_breakable / OnBreak (+45s): say *** DESTRUCTION IN 40 SECONDS ***
- func_breakable / OnBreak (+65s): say *** DESTRUCTION IN 20 SECONDS ***
- func_breakable / OnBreak (+35s): say *** ZOMBIES INCOMING IN 10 SECONDS ***
- func_breakable / OnBreak (+75s): say *** GET ON THE METAL GRATE NOW! ***
- logic_auto / OnMultiNewRound (+3s): say *** Map made by V0idventure ***
- logic_auto / OnMapSpawn (+0s): roundtime_new 1800
- func_button / OnPressed (+0s): say *** Gate unlocks in 22 seconds. ***
- func_button / OnPressed (+22s): say *** Fall Back! ***
- trigger_once / OnTrigger (+0s): say *** The train leaves soon. Hurry! ***
- trigger_once / OnTrigger (+10s): say *** Wait... It is broken? ***
- trigger_once / OnTrigger (+15s): say *** Looks like we have to take a different path. ***
- trigger_once / OnTrigger (+20s): say *** Backdoor opens in 5 seconds. ***
- trigger_once / OnTrigger (+25s): say *** Go! ***
- func_button / OnPressed (+0s): say *** Next gate opens in 25 seconds. ***
- func_button / OnPressed (+0s): say *** The large door opens in 20 seconds. ***
- func_button / OnPressed (+20s): say *** Get inside the airlock! ***
- trigger_once / OnTrigger (+0s): say *** Decontamination starts in 10 seconds! ***
- trigger_once / OnTrigger (+12s): say *** There has to be a way out of here. ***
- trigger_once / OnTrigger (+17s): say *** Just keep searching... ***
- trigger_once / OnTrigger (+20s): say *** Get downstairs quick! ***
- trigger_once / OnTrigger (+5s): say *** That crate upstairs seems easier to defend! ***
- trigger_once / OnTrigger (+0s): say *** This gate will open in 25 seconds. ***
- func_button / OnPressed (+0s): say *** The elevator leaves in 10 seconds! ***
- func_button / OnPressed (+1s): say *** Get inside! ***
- trigger_once / OnTrigger (+0s): say *** This is getting awkward... ***
- trigger_once / OnTrigger (+1s): say *** How deep does this place get? ***
- func_button / OnPressed (+0s): say *** This door will open in 20 seconds. ***
- func_button / OnPressed (+20s): say *** Fall back now! ***
- trigger_once / OnTrigger (+0s): say *** Next door will take a while to open. ***
- trigger_once / OnTrigger (+2s): say *** Prepare defenses! ***
- trigger_once / OnTrigger (+15s): say *** Make sure to check all 3 sides. ***
- trigger_once / OnTrigger (+40s): say *** RUN! ***
- trigger_once / OnTrigger (+37s): say *** GET READY ***
- trigger_once / OnTrigger (+0s): say *** Is this some sort of secret underground base? ***
- trigger_once / OnTrigger (+0s): say *** What could they possibly be hiding down here? ***
- trigger_once / OnTrigger (+1s): say *** STAY ON GRATES, ZMTP IN 9 SEC ***
- func_button / OnPressed (+0s): say *** Next gate opens in 30 seconds. ***
- func_button / OnPressed (+15s): say *** Do not let them climb up here! ***
- func_button / OnPressed (+30s): say *** Fall back! ***
- trigger_once / OnTrigger (+25s): say *** Go downstairs fast! ***
- trigger_once / OnTrigger (+2s): say *** It will break in 23 seconds! ***
- trigger_once / OnTrigger (+0s): say *** The box is blocking our path... ***
- trigger_once / OnTrigger (+0s): say *** Looks like we have no other choice. ***
- trigger_once / OnTrigger (+2s): say *** The shield will turn off in 28 seconds! ***
- trigger_once / OnTrigger (+20s): say *** Keep holding and check all sides! ***
- trigger_once / OnTrigger (+30s): say *** Shield down! Destroy the reactor! ***
- trigger_once / OnTrigger (+5s): say *** STAY AFTER THE BLUE LINE! ***
- trig_1 / OnTrigger (+0s): say *** FORGET THE ELEVATOR... ***
- trig_1 / OnTrigger (+1s): say *** GET TO THE CRYSTAL! ***
- trigger_once / OnTrigger (+0s): say *** This lift thing leaves in 20 seconds. ***
- trigger_once / OnTrigger (+15s): say *** Get on the lift quick! ***
- func_button / OnPressed (+0s): say *** Where the hell are we? ***
- trigger_once / OnTrigger (+0s): say *** Resist until something happens... ***
- trigger_once / OnTrigger (+17s): say *** The passages have been unlocked! Step back! ***
- trigger_once / OnTrigger (+0s): say *** Vent will be dismounted in 20 seconds. ***
- trigger_once / OnTrigger (+20s): say *** Keep going! ***
- trigger_once / OnTrigger (+0s): say *** Another one? Keep defending! ***
- trigger_once / OnTrigger (+15s): say *** Some should stay and defend up here! ***
- trigger_once / OnTrigger (+17s): say *** That gate down below will take a bit to open. ***
- trigger_once / OnTrigger (+10s): say *** Gate is open. Fall back! ***
- trigger_once / OnTrigger (+0s): say *** DO NOT touch the electric fence!!! ***
- trigger_once / OnTrigger (+4s): say *** It will turn off in 20 seconds. ***
- trigger_once / OnTrigger (+24s): say *** Jump now! It's safe! ***
- trigger_once / OnTrigger (+0s): say *** DO NOT touch the electric fence!!! ***
- trigger_once / OnTrigger (+0s): say *** DO NOT touch the electric fence!!! ***
- trigger_once / OnTrigger (+2s): say *** Split up! We cannot let them overrun any side. ***
- metro_split_counter1 / OnHitMax (+0s): say *** Both sides are ready. Barrier breaks in 27 seconds! ***
- metro_split_counter1 / OnHitMax (+27s): say *** The 2 sides should fall back now! ***
- trigger_once / OnTrigger (+0s): say *** Resist for another 10 seconds. ***
- trigger_once / OnTrigger (+10s): say *** Get in! ***
- trigger_once / OnTrigger (+0s): say *** Facility doors will open in 25 seconds. ***
- trigger_once / OnTrigger (+25s): say *** Someone has to take the upper path!!! ***
- trigger_once / OnTrigger (+2s): say *** Prepare defenses! ***
- func_button / OnPressed (+0s): say *** Panel activated. Defend for a bit! ***
- func_button / OnPressed (+15s): say *** Step back now! ***
- func_button / OnPressed (+17s): say *** Upper crew needs to sneak into the control room. ***
- func_button / OnPressed (+0s): say *** Metro bridge activated. ***
- func_button / OnPressed (+2s): say *** Resist until its fully deployed! ***
- func_button / OnPressed (+15s): say *** Get ready to run! ***
- trigger_once / OnTrigger (+0s): say *** Door opens in 20 seconds. Defend! ***
- trigger_once / OnTrigger (+20s): say *** Go! Go! Go! ***
- trigger_once / OnTrigger (+0s): say *** Do not slip into the water! ***
- trigger_once / OnTrigger (+0s): say *** Defend this bridge! Next door opens soon. ***
- trigger_once / OnTrigger (+22s): say *** Quick! Get inside! ***
- func_button / OnPressed (+0s): say *** KILLSWITCH ACTIVATED, FALL BACK IN 27 SECONDS ***
- func_button / OnPressed (+27s): say *** RUN AWAY! ***
- func_button / OnPressed (+29s): say *** THIS PLACE IS FALLING APART ***
- func_button / OnPressed (+2s): say *** GET UP HERE BEFORE COUNTDOWN ENDS ***
- func_button / OnPressed (+3s): say *** OR YOU GET TELEPORTED TO ZOMBIES ***
- func_button / OnPressed (+22s): say *** GET READY TO DROP DOWN AND RUN ***
- func_button / OnPressed (+22s): say *** GET READY TO DROP DOWN AND RUN ***
- func_button / OnPressed (+22s): say *** GET READY TO DROP DOWN AND RUN ***
- func_button / OnPressed (+22s): say *** GET READY TO DROP DOWN AND RUN ***
- func_button / OnPressed (+22s): say *** GET READY TO DROP DOWN AND RUN ***
- trigger_once / OnTrigger (+0s): say *** EMERGENCY ELEVATOR HAS BEEN CALLED ***
- trigger_once / OnTrigger (+2s): say *** THIS IS OUR FINAL DEFENSE ***
- trigger_once / OnTrigger (+26s): say *** GET INSIDE! ***
- trigger_once / OnTrigger (+37s): say *** THE DOOR IS CLOSING ***
- s1_win_relay / OnTrigger (+0s): say *** STAGE 1 BEATEN ***
- s1_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 1 ***
- s1_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 1 ***
- s1_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 1 ***
- s2_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 2 ***
- s2_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 2 ***
- s2_button / OnPressed (+0s): say *** ADMIN SWITCHED TO STAGE 2 ***
- s2_win_relay / OnTrigger (+0s): say *** STAGE 2 BEATEN ***
- s2_win_relay / OnTrigger (+3s): say *** GG ***

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Client-command outputs

No point_clientcommand outputs detected.

## Unclassified Command outputs

No unclassified Command outputs detected.

## Timer-related commands

- roundtime_new 1800

## Stage logic

Stage/round-control entities or stage-labelled commands are present. Inspect the structured JSON for full properties and I/O links.
- say *** STAGE 1 BEATEN ***
- say *** ADMIN SWITCHED TO STAGE 1 ***
- say *** ADMIN SWITCHED TO STAGE 1 ***
- say *** ADMIN SWITCHED TO STAGE 1 ***
- say *** ADMIN SWITCHED TO STAGE 2 ***
- say *** ADMIN SWITCHED TO STAGE 2 ***
- say *** ADMIN SWITCHED TO STAGE 2 ***
- say *** STAGE 2 BEATEN ***

## Team filters

- filter_red: TeamNum=2, Negated=Allow entities that match criteria
- filter_blu: TeamNum=3, Negated=Allow entities that match criteria

## Teleport / push / damage systems

**Teleports** (27)
- afk_tp1 — target=afk_dest_1, filter=, StartDisabled=1, spawnflags=0
- afk_tp1 — target=afk_dest_1, filter=, StartDisabled=1, spawnflags=1
- elevator_tp_1 — target=elevator_dest_1, filter=, StartDisabled=1, spawnflags=1
- crystal_tp_1 — target=crystal_dest_1, filter=filter_blu, StartDisabled=1, spawnflags=1
- trigger_teleport — target=metro_falltp_2, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=metro_falltp_5, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=metro_falltp_3, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=crystal_pit_tp, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=metro_falltp_1, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=metro_falltp_4, filter=, StartDisabled=0, spawnflags=1
- trigger_teleport — target=falltp_1, filter=, StartDisabled=0, spawnflags=1
- afk_tp2 — target=afk_dest_2, filter=, StartDisabled=1, spawnflags=1
- afk_tp3 — target=elevator_dest_1, filter=, StartDisabled=1, spawnflags=1
- afk_tp4 — target=afk_dest_3, filter=, StartDisabled=1, spawnflags=1
- afk_tp5 — target=afk_dest_4, filter=, StartDisabled=1, spawnflags=1
- afk_tp6 — target=afk_dest_5, filter=, StartDisabled=1, spawnflags=1
- afk_tp7_s — target=zombieroom_dest, filter=, StartDisabled=1, spawnflags=1
- anticamp1 — target=zombieroom_dest, filter=, StartDisabled=1, spawnflags=1
- afk_tp8 — target=afk_dest_6, filter=, StartDisabled=1, spawnflags=1
- afk_tp9 — target=afk_dest_7, filter=, StartDisabled=1, spawnflags=1
- afk_tp10 — target=metro_falltp_3, filter=, StartDisabled=1, spawnflags=1
- afk_tp11 — target=zmroom_2_dest, filter=, StartDisabled=1, spawnflags=1
- anticamp3 — target=zombieroom_dest, filter=filter_red, StartDisabled=1, spawnflags=1
- spawn_tp_blu — target=, filter=, StartDisabled=1, spawnflags=1
- spawn_tp_red — target=, filter=, StartDisabled=1, spawnflags=1
- s2_winroom_tele — target=s2_winroom_dest, filter=filter_blu, StartDisabled=1, spawnflags=1
- lift_barrier_zm — target=bru, filter=filter_red, StartDisabled=1, spawnflags=1

**Push triggers** (4)
- trigger_push — target=, filter=, StartDisabled=0, spawnflags=1
- trig_2 — target=, filter=, StartDisabled=1, spawnflags=1
- trigger_push — target=, filter=filter_red, StartDisabled=0, spawnflags=0
- trigger_push — target=, filter=filter_red, StartDisabled=0, spawnflags=0

**Hurt triggers** (6)
- metro_gate6_hurt — target=, filter=, StartDisabled=0, spawnflags=1
- nuke — target=, filter=, StartDisabled=1, spawnflags=1
- anticamp2 — target=, filter=, StartDisabled=1, spawnflags=1
- nuke2 — target=, filter=, StartDisabled=1, spawnflags=1
- the_other_other_nuke — target=, filter=, StartDisabled=1, spawnflags=1
- the_other_nuke — target=, filter=, StartDisabled=1, spawnflags=1

## Entity class inventory

| Classname | Count |
|---|---:|
| func_detail | 943 |
| prop_static | 706 |
| light | 152 |
| info_teleport_destination | 89 |
| func_brush | 41 |
| func_nobuild | 37 |
| info_player_teamspawn | 32 |
| trigger_once | 31 |
| func_door | 28 |
| trigger_teleport | 27 |
| func_breakable | 17 |
| prop_dynamic | 17 |
| func_button | 13 |
| infodecal | 11 |
| trigger_hurt | 6 |
| ambient_generic | 5 |
| info_particle_system | 5 |
| point_worldtext | 5 |
| prop_dynamic_override | 5 |
| env_fade | 4 |
| logic_relay | 4 |
| trigger_push | 4 |
| filter_activator_tfteam | 2 |
| func_respawnroom | 2 |
| game_text | 2 |
| info_observer_point | 2 |
| info_overlay | 2 |
| info_target | 2 |
| light_spot | 2 |
| logic_auto | 2 |
| math_counter | 2 |
| path_track | 2 |
| env_fog_controller | 1 |
| env_shake | 1 |
| env_sprite | 1 |
| func_rotating | 1 |
| func_tracktrain | 1 |
| light_environment | 1 |
| logic_case | 1 |
| point_servercommand | 1 |
| point_template | 1 |
| water_lod_control | 1 |

## Interpretation notes

- This is static VMF analysis, not proof of runtime behaviour.
- A BSP-decompiled VMF is a reconstruction. VBSP may have consumed editor-only entities before compilation.
- Unmatched output targets are review hints, not automatically confirmed map errors.
- Confirm important mechanics in-game before changing plugin behaviour.
