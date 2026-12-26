# How the cities are made (for Claude)

Nothing here is needed to play. It is for changing the cities later without starting from zero.

**Tools:** Python 3 with numpy, scipy, Pillow and (only for pictures) bpy; [Lune](https://github.com/lune-org/lune) 0.11.2; for `lint.sh` also selene and luau-lsp. The paths in `test/*.sh`, `lint.sh`, `test/draw.py` and `pictures.py` point to the cloud computer of December 2026, so change them first.

**Order**
1. `./all.sh <name> ...` builds one or more buildings into `out/<name>.json` and checks every room. The names are in `city.py` (first word of each line). For the two open places use `python3 run.py bay` and `python3 run.py bayrides`.
2. `python3 city.py` puts all buildings on the map (`out/city.json`, `out/map.json`).
3. `python3 places_lua.py` writes `src/shared/Places.luau` (the travel map).
4. `lune run build` writes `../DreamBuilders_TEST_City.rbxl` and `../models/`.
5. Checks: `python3 citycheck.py` (ground, pavements, lifts, water grid), `python3 flicker.py city` (surfaces in the same place), `python3 routes.py` (do the train, plane, helicopter, boat and animals hit anything on their way), `python3 roam.py` (do animals walk through walls), `./lint.sh` (scripts).
6. `python3 spots.py` finds the places to stand for the tests.
7. `./test/everything.sh` runs every test, four at a time, and writes `../TEST_RESULTS.md`. Parts of it: `ONLY="BayMall:1/3" ./test/all.sh` uses every thing in a place; `lune run test/play <story>` plays one story. Put `deferred` before the story to run it with deferred signals, like a new Roblox place.
   - Stories for Dream City: home, lifts, travel, school, party, people, rides, cars1 to cars5, pool, cheat, two, day.
   - Stories for Dream Bay: rideSkyTrain, rideDreamPlane, rideSkyTour, rideTourBoat, rideLazyRiver, rideCamelRide, tickets, slides, bowling, claw, mall, airport, animals, sport, sea, boards, cheat2.
8. Pictures: `lune run test/draw tv` (or film, pc, game, ui, phone, bay), then `python3 test/draw.py tv` to look at the screens; `python3 screens.py` and `python3 pictures.py render` make the pictures for the owner.

**Files**
- Buildings: `kit.py` (bricks and rules), `furniture.py`, `props.py`, `common.py`, then for Dream City `tower.py`, `school.py`, `offices.py`, `houses.py`, `town.py`, `civic.py`, `vehicles.py`, `streets.py`.
- Dream Bay: `bay.py` (land, beach, sea, roads), `bayprops.py` (lifts, escalators, boats, chutes), `trip.py` (how a route is written down), `train.py`, `pier.py`, `bayrides.py` (plane, helicopter, tour boat, dolphins, gulls), `airport.py`, `mall.py`, `hotel.py`, `sport.py` (stadium and karts), `waterpark.py`, `animals.py`, `skyneedle.py`, `showroom.py`, `beachhouse.py`.
- Game scripts: `src/shared` (settings, sounds, places, clock), `src/server` (the truth: every request is checked here), `src/client` (what each player sees).
- `test/roblox.luau` is the pretend Roblox. It knows the real class and property names, but it has no real physics, sound or picture.

**Rules that are easy to forget**
- Water must lie on multiples of 4 studs, also in height. No part may be longer than 2,048 studs.
- The rides move on every player's own device by the shared clock. The server only knows where they should be. After a change of a route run `routes.py`.
- Every lift needs its own `bank` name. `citycheck.py` tells if two lifts share one.
