# Dream Builders – feature status (honest)
Updated 27 Dec 2026 by Claude (Dream City row: version 2 of the test place). Before that: 25 Dec 2026 (the second city, Dream Bay, in the same test place), 24 Dec 2026 (three new rows under "Partly done": Dream City, Dream Tower, sofa set) and 9 Nov 2026 (Villa 10 row: Revision 3 rehearsal; the 00:59 live-file change).

Four labels:
- **Fully working:** tested in Roblox Studio Play mode, and the result was checked (money changed, item arrived, and so on).
- **Partly done:** built, but one part is untested or missing. What's missing is written next to it.
- **Planned:** designed or agreed, but not built yet.
- **Not started**

## Fully working (tested in Play)
| Feature | What was tested |
|---|---|
| Intro + job picker | 9 jobs; HUD shows the job and a hint |
| City, Palm Island, port, metro, tower elevator, ship interior | Visit, ride, elevator, board the ship |
| 15 drivable cars | E to drive, brakes and parks when you get out, realistic size |
| Rent a shop (any business type) | Pick a type and filtered brand name, the shop is furnished, AI customers come in, serve them, get paid. Re-tested 8 Nov (Café: −$50 rent, +$15 per customer). Sign, rent board and Serve/Hire key fixed 8 Nov (tested). Hire staff = F |
| AI staff for your business | Up to 3 staff ($150 each); more staff = faster service; owner keeps 70%; wages $5 per staff per minute (tested: 2 staff, +$14 sales and -$10 wages); unpaid staff quit |
| Buy a villa | Buy from the phone, name sign, other people's doors stay locked, My Home GPS, sell back at 80%. Re-tested 8 Nov (buy, sell, sign, My Home, owner opens the front door). Villa_PalmHills_1_Classic un-buried 8 Nov (tested); its pool water repaired 8 Nov 16:42 (tested, saved). Villas 6 and 10 still raised, see "Known bugs" (a Villa 10 repair was tried 8 Nov and undone, not saved) |
| Garages + driveways (24 villas) | Owner-only roll-up door; F = park the car you last drove inside |
| Phone: Bank, Maps (GPS), Jobs, Property, Business | Balance, transfers, travel, switch job, listings |
| Phone: Dream Eats | Order → paid → AI courier walks to you → food in backpack → eating heals and gives speed |
| Phone: Dreamgram | Post (filtered caption + place), feed, likes, follows |
| Phone: Messages | Inbox (game, jobs, business messages) + preset quick messages |
| Chef job | Start shift → AI diners order → cook at the grill → serve → paid + tips |
| Car Dealer job | Get a buyer at the Dream Motors kiosk → pitch the right car type → commission |
| Real Estate Agent job | Get a client at Dream Realty → meet at a for-sale villa → show it → commission or showing fee |
| Fashion Designer job | Design outfits at the plaza table → open the stall → AI shoppers buy |
| Port cargo contracts | Contract at the gate house → load a container onto your truck on the quay → deliver → paid |
| City bus | Bus loops the ring road with 4 stops; board at a stop, ride, Space to get off |
| Light traffic | 4 AI cars on the ring road; they stop for people and cars in front |
| A few pedestrians | 6 people walking the downtown and avenue sidewalks (kept few on purpose) |
| Weather + time-of-day lighting, real grass | Rain and storms cycle; lighting changes by the hour |
| Hair Stylist job | Plaza salon chair: open it, AI customers sit and ask for a style, hold to cut, paid + tips (+$42 tested) |
| Taxi rides | Phone › Maps › Taxi mode: an AI taxi with a driver picks you up and **drives the real roads** (route finding over the road network) to your destination. Spawn → Palm Island took ~19 s, $18 fare. |
| Airport + flight to the Maldives | Upgraded: entrance canopy, palms, parking, jet bridge, apron markings, runway lights, baggage carts, duty free, gate screens, new airliner (swept wings, engines, Dream Air tail). Dream International Airport (north of downtown): ticket desk $150 → flight fade → Maldives resort island (water villas, beach bar, seaplane dock). "Fly home" is free. Tested both ways. |
| Phone: Supplies app | Order a 10-brick pallet ($30) to a plot under construction; Construction Workers pick bricks from it (order + delivery tested) |
| Phone: Assistant app | Rule-based tips from your money, job, shop and villa, with "Take me there" buttons. Not an AI chat. |
| Business upgrades | Price tiers (Budget / Standard / Premium change price and customer speed); decor upgrade $250 (plants + chandelier, +$3 per customer). Tested: Premium + decor + staff paid $16 on a Café sale. |
| Export cargo contracts | City → cargo ship. Full run tested: load in Downtown → unload at the quay → +$320 |
| Security pass | See SECURITY_REVIEW.md: rate limits added, transfers notify both players, no teleports while seated |
| Metro stairs | Walk up real stairs to the platform at all 3 stations (tested at each) |
| Wheels spin on every car | Own car, other players' cars, traffic and taxis (tested) |
| Garage doors open for the owner | Roll up automatically when the owner comes close (tested) |
| Tower lobbies: Dream Bank, Sky Tower + Sky Deck, Dream Café | Auto doors, tellers/ATMs, lift to the roof deck, buy drinks (tested). 8 Nov: the Sky Deck lift now shows its fade + caption both ways (it used to cause the Phone:342 error) |
| Metro full trip (re-tested 8 Nov) | Street gate → platform → board → ride Downtown to Park → get off → exit to the street |
| Drive a car (re-tested 8 Nov) | MuscleCar: drove 25 studs, stopped when W released, car anchored after getting out |
| North District front | Road-side plaza, parking, big signs for the Mart, Academy, Hospital and Airport (screenshots) |
| City life NPCs | 55 AI people sitting, waiting and strolling; 60 fps on the server (tested) |
| Marina Row (6 new modern houses) | 6 different designs by the sea, furnished, stairs to every floor, garage, pool; $45,000 in Phone › Property (tested walking every house) |
| Readable signs | All wall signs re-scaled; checked on screenshots |
| Construction Worker / Architect | Carry bricks, build mansions in stages (older feature) |

## Known bugs
Fixed 8 Nov and tested in Play (details in BUGFIX_REPORT_2026-11-08.md):
- Villa_PalmHills_1_Classic buried in a dune: house lowered to its driveway, dune moved off the lot
- Shop signs: the street side now shows FOR RENT or the business name (was the old fixed names)
- Rent board text no longer floats after renting
- Hire staff is now F (gamepad Y), so E at the counter always serves
- Villa_PalmHills_1_Classic pool: floating water removed, pool refilled to y 5.41 like Villa 7; swim in/out by the steps tested (16:42; PLAN0_VILLA1_POOL_STATUS.md)

Still open (found 8 Nov, not fixed, waiting for the owner's OK):
| Bug | Where | Suggested fix |
|---|---|---|
| Villa_PalmHills_6_Classic: the house is 31.55 studs too high (on its correct plot; the garage is on the west side on purpose, away from the Port Road) | 47 house parts + pool water | Plan 2 in VILLA_6_10_REPAIR_PLAN.md (pool water must use the corrected Villa 1 method) |
| Villa_PalmHills_10_Pearl: house 7.578 studs too high (10-stud step, can't walk in); 39 parts inside dune #43 | 47 house parts, dune #43, pool water | Repair approved and tried 8 Nov (VILLA10_REPAIR_PLAN.md). It failed Play check 12: with the pool refilled, water lies on the narrow path between the pool and the house, and players get stuck swimming at the corner. **Undone, not saved.** Owner chose Option 1. A revised pool-edge plan was tested in a test copy only (0 accidental swimming round the pool): VILLA10_POOL_EDGE_PLAN.md. Codex reviewed it: approve with conditions. 9 Nov (Revision 3, test copy only): the scripts were rewritten for all three terrain channels and Stage B was fixed. The full rehearsal PASSED: Stage A/B exact, 0 accidental swimming in 1,334 samples plus real-key tests, both rollbacks exact. R10 acceptance (66% swim / 34% wading edge) is deferred by the owner; **no live authorization yet** (VILLA10_REV3_REPORT.md). **The live file was saved at 00:59 on 9 Nov (not by Claude)**: it holds 40 cells of hidden water under Villa 10's pool; the restore from the backup is prepared, not done (VILLA10_D1_RESTORE_PROCEDURE.md) |
| Villa_PalmHills_10_Pearl front bench: floats 1.8 studs above the sand (the house step it sat on is raised with the house). Villa 15's bench also hangs 1.8 above the sand. Not in the way of any door, garage or driveway | Bench part at (371.46, 2.25, −981.00) | Left in place on the owner's instruction (known issue) |
| Palm Hills road: lane markings continue onto the sand past the road's west end (x −490) | Roads | Trim the markings or extend the road |
| All villa pools (tested Villas 1, 7, 8, 15): walking on the deck right next to the outside of the pool wall can make you swim. The pools don't line up with the 4-stud terrain grid, so water reaches up to 1.8 studs past the walls. Measured 8 Nov 22:20 with the same walking test: Villa 15 24%, Villa 1 9% of deck walking spent swimming; Villa 15 has a near-trap at its north-west corner. | Terrain water at every villa pool | Not planned yet. The outer-ring method in VILLA10_POOL_EDGE_PLAN.md could fix it; it needs its own plan. |
| Villa_PalmHills_7_Sand: a sand dune rises just outside the pool's garden-side wall near the steps end (noticed 8 Nov, not checked further) | Mountains dune | Not planned yet |

## Partly done
| Feature | What's missing |
|---|---|
| Delivery Driver (real player) | Written: orders go to an online player with the Delivery Driver job (pickup marker → deliver → paid). **Not tested.** Needs 2 players at once. With no driver online, the AI courier delivers (tested). |
| Saving business + villa between sessions | Code written (DataStores DreamBusiness_v1 / DreamProperty_v1). **Can't be tested until the place is published.** Publishing is the owner's/Dad's decision. |
| Money saving | Same as above: needs publishing + API Services on. |
| Cars look | Size and driving are correct, but the bodies look toy-like. Needs pro car models (owner + Dad decision). |
| Dream City and Dream Bay (one separate test place, `dream-city/`) | Built and scripted in the cloud on 22, 24 and 25 Dec. Dream City: the tower, a school, offices, shops, homes, a party hall, a cinema, a park, a fair and streets. Dream Bay, by the sea: a beach, a pier with boats, a sky train, an airport with a plane to ride, a mall, a hotel, a stadium, a kart track, a water park, an animal park, a view tower, a car show room and homes. **Version 2, 27 Dec:** three times as many parts, real ground and grass, weather, traffic that drives by itself, a desert camp, and more detail in every room. Every usable thing was tried by computer tests outside Roblox (`dream-city/TEST_RESULTS.md`): 4,098 tries and 38,576 story checks, none failed. **Not opened or played in Roblox Studio yet. Not part of the real game.** |
| Dream Tower (separate test place, `dream-tower/`) | First version of the tower, 22 Dec. Built and checked by computer only, not played in Studio. The tower inside Dream City is newer: there everything can be used. |
| Penthouse sofa set (`sofa-set/`) | 3D files and a Studio setup script, 22 Dec. Not imported into Studio yet. |

## Planned (not built yet)
- Blender-made house models (blocked until the Blender link is started; Marina Row was built in Studio)
- Upper floors of towers 2, 5 and 6
- Real other-country servers (TeleportService to separate places): needs publishing. Today "Maldives" is a far island inside this same game world.
- A Blender-made jet to replace the Studio-built one, once Blender's MCP link is running again
- Documentation set (PROJECT_OVERVIEW, TECHNICAL_ARCHITECTURE, etc.): assigned to Codex.

## Not started
- Performance test with many players (needs a published test server or Studio multi-client test run by the owner)
- Professional security audit (only a code-read pass has been done; see SECURITY_REVIEW.md)
