# How the world is made (for Claude)

Nothing here is needed to play. It is for changing the cities later without starting from zero.

**Tools:** Python 3 with numpy, scipy, Pillow and (only for pictures) bpy; [Lune](https://github.com/lune-org/lune) 0.11.2; for `lint.sh` also selene and luau-lsp. The paths in `test/*.sh`, `lint.sh`, `test/draw.py` and `pictures.py` point to the cloud computer of December 2026, so change them first.

**The short way:** `python3 run.py <name>` for every set that changed, then `./rebuild.sh city` (about 100 seconds, result in `out/rebuild.log`). It does steps 2 to 4 and also writes the land, the highways, the forests and the map.

**Order**
1. `./all.sh <name> ...` builds one or more buildings into `out/<name>.json` and checks every room. The names are in `city.py` (first word of each line). For the two open places use `python3 run.py bay` and `python3 run.py bayrides`.
2. `python3 city.py` puts all buildings on the map (`out/city.json`, `out/map.json`).
3. `python3 places_lua.py` writes `src/shared/Places.luau` (the travel map).
4. `lune run build` writes `../DreamBuilders_TEST_City.rbxl` and `../models/`.
5. Checks: `python3 citycheck.py` (ground, pavements, lifts, water grid), `python3 flicker.py city` (surfaces in the same place), `python3 routes.py` (do the train, plane, helicopter, boat and animals hit anything on their way), `python3 roam.py` (do animals walk through walls), `./lint.sh` (scripts).
   - Also: `python3 edges.py <name>` (open edges high up, where a player could fall), `python3 through.py <name>` (solid looking things that a player walks through), `python3 landcheck.py` (thin walls of ground in the water of a town), `python3 roadcheck.py` (drives along every highway, lane by lane: steps and holes), `python3 onroad.py` (things that stand on a highway), `python3 check.py <name>` (rooms a player cannot reach).
6. `python3 spots.py` finds the places to stand for the tests. Always run it after a rebuild. `python3 npcfloor.py` tells which people do not stand on a floor.
7. `./test/everything.sh` runs every test, four at a time, and writes `../TEST_RESULTS.md`. The newest way is `python3 test/round.py`: one full round on exactly one file, never with more memory than a computer of 16 GB has, and it goes on after a stop (delete `out/test` and `out/play` first to begin again). Afterwards `python3 test/summary.py` writes the results. Parts of it: `ONLY="BayMall:1/3" ./test/all.sh` uses every thing in a place; `lune run test/play <story>` plays one story. Put `deferred` before the story to run it with deferred signals, like a new Roblox place.
   - Stories for Dream City: home, lifts, travel, school, party, people, rides, cars1 to cars5, pool, cheat, two, day.
   - Stories for Dream Bay: rideSkyTrain, rideDreamPlane, rideSkyTour, rideTourBoat, rideLazyRiver, rideCamelRide, tickets, slides, bowling, claw, mall, airport, animals, sport, sea, boards, cheat2.
   - Stories for the big world: fuelSunny, fuelPine, fuelBreeze, wheel, wonder, speedway, sledge, boatsLake, boatsPort, boatsIsland, rideCableCar, rideCableCar2, ridePortFerry, rideBalloonRide, rideFlyingCarpet, rideComet, rideSkyDrop, travel1 to travel6, bigland.
   - The whole file needs 3 to 5 GB for one test. That is why the tests run on pieces: `python3 cuts.py`, then `lune run test/cut` writes `out/cut/<piece>.rbxl`, then `./test/pieces.sh` runs everything on them, four at a time (`ONLY=word` for a part, `RESUME=1` to go on after a stop). `test/part.sh <piece> <story>` runs one thing. Only travel1 to travel6 and bigland need the whole file.
8. Pictures: `lune run test/draw tv` (or film, pc, game, ui, phone, bay), then `python3 test/draw.py tv` to look at the screens; `python3 screens.py` and `python3 pictures.py render` make the pictures for the owner.

**Files**
- Buildings: `kit.py` (bricks and rules), `furniture.py`, `props.py`, `common.py`, then for Dream City `tower.py`, `school.py`, `offices.py`, `houses.py`, `town.py`, `civic.py`, `vehicles.py`, `streets.py`.
- Dream Bay: `bay.py` (land, beach, sea, roads), `bayprops.py` (lifts, escalators, boats, chutes), `trip.py` (how a route is written down), `train.py`, `pier.py`, `bayrides.py` (plane, helicopter, tour boat, dolphins, gulls), `airport.py`, `mall.py`, `hotel.py`, `sport.py` (stadium and karts), `waterpark.py`, `animals.py`, `skyneedle.py`, `showroom.py`, `beachhouse.py`.
- The big world: `world.py` (the shape of the land, 8,192 x 8,192 studs, with a flat pad for every town), `worldfile.py` (writes it for the game), `highway.py`, `roadside.py`, `wildthings.py` (trees, rocks and bushes near the players), `worldmap.py` (the picture from above), `worldrides.py` (cable cars, ferry, balloon, flying carpet, coaster, drop tower).
- The new towns: `skyline.py`, `skycity.py`, `highstreet.py`, `towns.py` (Skyline City), `souk.py`, `valley.py` (village and farm), `port.py`, `speedway.py`, `peak.py`, `hills.py` (star hill, lake camp, canyon, grape hill), `fuel.py`, `wonder.py`, `isle.py`, `boardwalk.py`. The names of their sets are in `places.py`.
- Game scripts: `src/shared` (settings, sounds, places, clock), `src/server` (the truth: every request is checked here), `src/client` (what each player sees).
- `test/roblox.luau` is the pretend Roblox. It knows the real class and property names, but it has no real physics, sound or picture.

**Rules that are easy to forget**
- After a change in `world.py` run `python3 world.py`, then the rebuild. Every town stands on a pad with a fixed height, a multiple of 4.
- `python3 routes.py <ride>` after every change near the way of a ride.
- Water must lie on multiples of 4 studs, also in height. No part may be longer than 2,048 studs.
- The rides move on every player's own device by the shared clock. The server only knows where they should be. After a change of a route run `routes.py`.
- Every lift needs its own `bank` name. `citycheck.py` tells if two lifts share one.
