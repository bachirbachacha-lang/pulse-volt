# How the city is made (for Claude)

Nothing here is needed to play. It is for changing the city later without starting from zero.

**Tools:** Python 3 with numpy, scipy, Pillow and (only for pictures) bpy; [Lune](https://github.com/lune-org/lune) 0.11.2; for `lint.sh` also selene and luau-lsp. The paths in `test/all.sh`, `lint.sh`, `test/draw.py` and `pictures.py` point to the cloud computer of 24 Dec 2026, so change them first.

**Order**
1. `./all.sh <name> ...` builds one or more buildings into `out/<name>.json` and checks every room (names are in `run.py`, `places.py`).
2. `python3 city.py` puts all buildings on the map (`out/city.json`, `out/map.json`).
3. `python3 places_lua.py` writes `src/shared/Places.luau` (the travel map).
4. `lune run build` writes `../DreamBuilders_TEST_City.rbxl` and `../models/`.
5. `python3 citycheck.py` checks the ground, the pavements and every street thing. `./lint.sh` checks the scripts.
6. `python3 spots.py` finds the places to stand for the tests.
7. `./test/all.sh` uses every thing in every place (`./test/all.sh deferred` does it with deferred signals). `lune run test/play <story>` plays a story: home, lifts, travel, school, party, people, rides, cars, pool, cheat, two, day. `python3 test/summary.py` writes `../TEST_RESULTS.md`.
8. `lune run test/draw tv` (or film, pc, game, ui), then `python3 screens.py` and `python3 pictures.py render` make the pictures.

**Files**
- Buildings: `kit.py` (bricks and rules), `furniture.py`, `props.py`, `common.py`, then `tower.py`, `school.py`, `offices.py`, `houses.py`, `town.py`, `civic.py`, `vehicles.py`, `streets.py`.
- Game scripts: `src/shared` (settings, sounds, places), `src/server` (the truth: every request is checked here), `src/client` (what each player sees).
- `test/roblox.luau` is the pretend Roblox. It knows the real class and property names, but it has no real physics, sound or picture.
