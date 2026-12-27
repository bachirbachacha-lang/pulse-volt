# How the cities are made (for Claude)

Nothing here is needed to play. It is for changing the cities later without starting from zero.

**Tools:** Python 3 with numpy, scipy, Pillow and (only for pictures) bpy; [Lune](https://github.com/lune-org/lune) 0.11.2; for `lint.sh` also selene and luau-lsp. The paths in `rebuild.sh`, `snap.sh`, `look.sh`, `lint.sh`, `test/*.sh`, `test/draw.py` and `pictures.py` point to the cloud computer of December 2026, so change them first.

**Order**
1. `./rebuild.sh` does everything: every building, the map, the ground, the traffic, the travel map and the game file. The result is in `out/rebuild.log`. `./rebuild.sh hotel streets` builds only these again and then the file. The names are in `city.py` (first word of each line). By hand it is:
   - `./all.sh <name> ...` builds buildings into `out/<name>.json` and checks every room. For the open places (streets, bay, bayrides, camp, vehicles) use `python3 run.py <name>`.
   - `python3 city.py` puts all buildings on the map. `python3 land.py` writes the ground, `roads.py` the lanes, `traffic.py` the cars that drive by themselves, `places_lua.py` the travel map, `mapfile.py` the list for the checker.
   - `lune run build` writes `../DreamBuilders_TEST_City.rbxl` and `../models/`.
2. Checks: `python3 citycheck.py` (ground, pavements, lifts, water grid), `python3 flicker.py city` (surfaces in the same place), `python3 routes.py` (do the train, plane, helicopter, boat and animals hit anything on their way), `python3 roam.py` (do animals walk through walls), `./lint.sh` (scripts).
3. `python3 spots.py` finds the places to stand for the tests. Run it after every rebuild.
4. `./test/everything.sh` runs every test, three at a time (each one needs about 2 to 4 GB), and writes `../TEST_RESULTS.md`. Parts of it: `lune run test/things BayMall 1/3` uses every third thing in a place; `lune run test/play <story>` plays one story. Put `deferred` before the story to run it with deferred signals, like a new Roblox place.
   - Stories for Dream City: home, lifts, travel, school, party, people, rides, cars1 to cars5, pool, cheat, two, day.
   - Stories for Dream Bay: rideSkyTrain, rideDreamPlane, rideSkyTour, rideTourBoat, rideLazyRiver, rideCamelRide, tickets, slides, bowling, claw, mall, airport, animals, sport, sea, boards, cheat2.
   - Ground, traffic, weather, people, camp: ground, traffic, traffic_client, traffic_queue, weather_wet, weather_dry, folk, fire, camp.
5. Pictures: `python3 render.py <building> <shot> 960 540 36` makes one picture (the shots are in `shots.py`), `./look.sh` a sheet of several. `lune run test/draw tv` (or film, pc, game, ui, phone, bay), then `python3 test/draw.py tv` to look at the screens.

**Files**
- Buildings: `kit.py` (bricks and rules), `furniture.py`, `props.py`, `common.py`, then for Dream City `tower.py`, `school.py`, `offices.py`, `houses.py`, `town.py`, `civic.py`, `vehicles.py`, `streets.py`, `camp.py`.
- Dream Bay: `bay.py` (land, beach, sea, roads), `bayprops.py` (lifts, escalators, chutes), `trip.py` (how a route is written down), `train.py`, `pier.py`, `bayrides.py` (plane, helicopter, tour boat, dolphins, gulls), `airport.py`, `mall.py`, `hotel.py`, `sport.py` (stadium and karts), `waterpark.py`, `animals.py`, `skyneedle.py`, `showroom.py`, `beachhouse.py`.
- New in version 2: `nature.py` (trees and plants), `beasts.py` (animals), `craft.py` (boats, plane, helicopter), `airthings.py`, `parkthings.py`, `gates.py`, `grand.py`, `roadside.py`, `rooftop.py`, `dress.py` (pictures, sockets, shelves in the rooms), `calm.py` (no flickering surfaces), `land.py` (ground), `roads.py` and `traffic.py`.
- Game scripts: `src/shared` (settings, sounds, places, clock), `src/server` (the truth: every request is checked here), `src/client` (what each player sees).
- `test/roblox.luau` is the pretend Roblox. It knows the real class and property names, but it has no real physics, sound or picture.
- Files that only show things for a picture: `boats.py`, `boats2.py`, `demo.py`, `folk.py`, `gates_view.py`, `rooms.py`, `shop.py`, `things2.py`, `things3.py`, `yard.py`, `zoo.py`.

**Rules that are easy to forget**
- Water must lie on multiples of 4 studs, also in height. No part may be longer than 2,048 studs.
- The rides move on every player's own device by the shared clock. The server only knows where they should be. After a change of a route run `routes.py`.
- Every lift needs its own `bank` name. `citycheck.py` tells if two lifts share one.
