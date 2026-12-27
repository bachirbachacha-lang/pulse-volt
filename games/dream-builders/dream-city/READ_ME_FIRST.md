# Dream City and Dream Bay for Dream Builders, version 2

**Status: Partly done.** Both cities are built, and every usable thing was tried by computer tests. Nobody has opened or played them in Roblox Studio yet.

## To play it
Double-click `DreamBuilders_TEST_City.rbxl`, then press Play. It is a separate test copy. It does not touch `DreamBuilders.rbxl`.

- Walk up to anything and press **E**. If a thing can do two things, the second one is **F**. On a phone, tap the sign that pops up.
- Press **Map** on the screen to travel to any of 52 places. The map has one page for each city.
- Cars, karts and boats: drive with **W A S D**, **Shift** drifts, **H** horn, **L** lights, **B** blue light (fire engine, patrol car, clinic car). Jump to get out.
- Trains, plane, helicopter and tour boat: press E at a ticket machine and wait next to it. You get on by yourself. Jump to get off.
- If it runs slowly, press the **quality button** on the screen (fewer effects).

## New in version 2 (more detail, more real)
- **Real ground.** Grass that moves, dunes around the desert, a beach that slopes into the sea, rocks.
- **Weather.** Sun, clouds, rain, thunder, fog and sand in the air. The roads get wet, and there are umbrellas to take. Every hour of the day has its own light.
- **Traffic.** Cars drive through the streets by themselves. They stop for red lights and for people.
- **Desert Camp** (new place): tents, a pond, camels, a falcon, a camp fire and dune buggies.
- **Buildings.** Window frames, doors with panels, frames and handles, skirting boards, cornices, gutters, and machines, skylights, vents and solar panels on the roofs. Three times as many parts as before.
- **Rooms.** Sockets, switches, pictures, books, clocks, plants, smoke detectors, and more things on shelves and tables.
- **Trees, palms, flowers, cars, boats, the plane, people and animals** have new, rounder shapes.
- **Materials.** Wood, stone, brick, cloth, metal and glass use Roblox's own detailed materials.

## Dream City
- **Dream Tower**: everything in it can be used. Real water in the pools, hot tub, baths, showers, taps, kitchens, beds, wardrobes, lamps, curtains, piano, pool table, gym, lifts.
- **TVs**: 10 different shows, all made for this game (news, football, cooking, a cartoon cat, a race and more). Computers have 5 little programs. The cinema shows 2 short films.
- **Sunrise School**: 19 rooms. Quizzes on the class boards, science lab, art, music, library, canteen, sports hall with basketball.
- **Skyline Offices**: 7 floors. Reception, game studio, TV news studio, architects, Dream Builders HQ, boardroom, gym, roof garden.
- **Old Town**: coffee shop, bakery, pizzeria, book shop, clothes shop, toy shop, flower shop, ice cream shop, market stalls and a fountain.
- **Cloud Cup**: a second coffee place with a drive-through.
- **Homes**: 2 villas with pools, a courtyard house with a majlis, 2 family houses, a cottage, a log cabin and 3 town houses.
- **Rose Hall**: parties, see below.
- **More**: supermarket, clinic, fire station with a pole to slide down, city patrol, cinema, a park with a pond, a fair with a big wheel, a carousel and a train.

## Dream Bay, by the sea
- **Sky Train**: goes from City Station (next to the clinic in Dream City) to the mall and the pier. There is also a road.
- **Beach, pier and sea**: real water, fishing, surfing, telescopes, a floating trampoline park, a boat harbour, a lighthouse with a zip line, an island with a treasure chest, dolphins, and a tour boat that sails around all of it.
- **Dream Bay Airport**: check in, put your suitcase on the belt, walk through the scanner, climb the stairs and fly over both cities. There is a sky tour helicopter too, and a control tower with a radar.
- **Bay Mall**: 2 floors with escalators. Toys, sweets, sport, home and gadget shops, a hair salon, an ice rink, bowling, an arcade with claw machines, a trampoline hall and a food court.
- **Sea Breeze Hotel**: 30 guest rooms with a bathroom, and a Royal Suite. Ring the bell to get a room: your name appears on the door and you get a key card with the number (rooms are not locked). Breakfast room, spa, a pool in the garden and another one on the roof.
- **Dream Bay Stadium**: football. The first team with 5 goals wins, and the big screen counts.
- **Bay Karts**: 8 karts, a race track and a board with the fastest laps.
- **Splash Bay**: 3 water slides (one is a race for three), a lazy river with rings, a big bucket that tips over, and a splash pad.
- **Happy Paws**: 47 animals that you can say hello to and feed. Camel rides. Eight pets that come with you.
- **Sky Needle**: a tower with a lift, a cafe, a glass floor and a giant slide back down.
- **Dream Drive**: a car show room. Try a car, or paint it in one of 12 colours.
- **Homes**: 2 beach houses, a villa with a pool, a courtyard house and a family house.

Both cities together: 55 cars, karts and boats to drive, 198 people who talk, 3,222 things to use, day and night with street lights.

## Three things that are different on purpose
1. **Marriages.** I did not make players marry each other. Roblox does not allow dating or romance between players. Instead there is Rose Hall, a party house. You can choose a garden party, a birthday, a graduation, or the wedding party of two story people, Sultan and Amal, where players are guests.
2. **No bars, no wine.** Roblox makes a game 18+ if it has a bar or wine bottles. The bars are juice bars, and the wine cellar is an arcade room.
3. **No gambling.** The claw machines are free. You steer the claw yourself, and it never costs or wins money. The arcade prizes up to $25 (decided on 26 December) are not in this version yet.

## What was tested, and what was not
See `TEST_RESULTS.md`. The tests run the real scripts in a copy of Roblox that I wrote. They cannot check these things, so please look at them in Studio:
- how the cars, karts and boats feel (real physics)
- how the water slides, the ice rink and swimming feel
- how it looks and how fast it runs, above all on a phone
- how characters move, sit and hold things
- the sounds and music
- two real players at the same time

## Files
- `DreamBuilders_TEST_City.rbxl`: both cities, ready to play.
- `models/`: every building on its own, and `DreamCity_Scripts.rbxm` with all the scripts.
- `DreamCity_AllInOne.jpg` and `pictures/`: computer pictures of the cities. They are not screenshots from Roblox.
- `source/`: the design, the scripts and the tests. `source/HOW_TO_BUILD.md` says how to change the cities and build them again.

## Coming next: the huge world
The next version puts both cities into one big land, 8,192 x 8,192 studs: a snowy mountain with a cable car, a forest lake, a red canyon, farm valleys, a skyline city, an old market town, a port, a race track, a fun park, a palm island, and highways between all of it. It is being built now and is not in this file.

---

## For Claude Code on the PC
The rules in the `dream-builders-rules` skill apply. Never publish and never use Save to Roblox.

**1. First test (Play in `DreamBuilders_TEST_City.rbxl`)**. Report each line as working or not working.

Dream City
- [ ] You start in front of Dream Tower. A hello message appears. No red errors and no yellow "Dream City:" warnings in Output.
- [ ] The ground is there after a few seconds: grass on the lawns, dunes around the city, sand that slopes into the sea. No grass comes through floors, roads or pavements.
- [ ] Glass doors of shops slide open by themselves. Other doors open with E.
- [ ] Tower lift: call it, step in, choose a floor, the cabin travels and the doors open on that floor.
- [ ] Tower pool, villa pool and pond have real water that stays inside. You can swim. The hot tub bubbles.
- [ ] TV: E changes the show, F turns it off. The picture moves and is easy to read.
- [ ] Shower, tap, bath (fill it, get in, let the water out), bed (lie down, get up with jump), wardrobe (outfits), curtains, lamps, light switches.
- [ ] Kitchen: cook something, hold it, eat it.
- [ ] Piano and pool table: play a song, finish a game of pool.
- [ ] School: answer a class quiz, ring the bell, throw a basketball.
- [ ] Rose Hall: change the party on the golden board. Guests appear and talk.
- [ ] Cinema: sit down and watch. Arcade: play all three games.
- [ ] Big wheel, carousel, train, swings, seesaw, trampolines, fire pole.
- [ ] Drive at least one small car, one bus, the fire engine and a dune buggy in the desert. Check steering, wheels, horn, lights, getting out, and that the car does not shake or tip over.
- [ ] Traffic: the cars that drive by themselves stop at red lights and in front of you, and do not drive through each other.
- [ ] Weather: rain comes and goes, no rain falls inside houses, the roads get wet and dry again. To see one kind at once, set the attribute `Weather` on `ReplicatedStorage.DreamCity` to `rain`, `storm`, `fog`, `sand`, `cloudy` or `clear`.
- [ ] People stand on the floor, sit on chairs properly, walk on the pavements and talk.
- [ ] Desert Camp: say hello to the camels and the falcon, light the fire, drive a dune buggy.

Dream Bay
- [ ] Sky Train: get on at City Station, ride to the mall and to the pier, get off with jump. The city must load around you while you ride.
- [ ] The sea is real water with waves. You can swim, and you cannot fall out of the world behind the buoys.
- [ ] Drive a speed boat, a jet ski and a fishing boat. They float, turn and do not flip over.
- [ ] Tour boat, plane and helicopter: one full round each. They do not shake, and nothing sticks through the floor.
- [ ] Airport: boarding pass, suitcase on the belt, scanner. The stairs go down before the plane leaves.
- [ ] Water slides, and the giant slide of the Sky Needle: you slide all the way down in the sliding pose. The water slides end in the pool, the giant slide ends on a soft mat.
- [ ] Lazy river, tipping bucket, surfing, zip line, fishing, treasure chest, telescope.
- [ ] Mall: escalators carry you, ice rink with skates, a full game of bowling, claw machine, hair salon.
- [ ] Hotel: ring the bell, get a room, your name is on the door, a second player gets another room.
- [ ] Stadium: kick the ball, score 5 goals, the board counts. Karts: drive one lap through all gates, your time appears.
- [ ] Animals: say hello, feed one, let a pet come with you and send it home. Camel ride.
- [ ] Sky Needle: lift, glass floor. Dream Drive: paint a car and drive it.

Both
- [ ] Map: travel to all 52 places, on both pages.
- [ ] Night: the street lights come on (one day takes 14 minutes).
- [ ] No flickering surfaces.
- [ ] Phone in the emulator: frame rate, size of the buttons and signs. The place has 238,735 parts and about 2,000 lamps. Streaming is on, so a player only gets what is near. If it is too slow: quality button first, then Workspace > StreamingTargetRadius from 320 to 256, then two separate places (leave out the models of one city).
- [ ] Two players (Test, Clients and Servers, 2 players): both see doors, lifts, TVs, rides, trains and pool shots the same way.

**2. How this fits the full handoff of 27 December**
- **Samples rule:** everything here was made without Blender and without the Creator Store, so it is a first version. On the PC every model is redone properly (store and Studio Assistant first, then Blender). Keep the names, tags and attributes, because the scripts look for them. `source/HOW_TO_BUILD.md` and the scripts in `models/DreamCity_Scripts.rbxm` show them.
- **Money:** the cities take and give no money. Install EconomyService first, then connect shops, hotel, cars and prizes to it on the server.
- **One system of each kind:** if the real game has its own day and night, weather, traffic, arcade or phone map, switch mine off in `ReplicatedStorage.DreamCity.Config` (`DayNight`, `SkyLook`, `Weather`, `Traffic`, `SetWaterLook`, `MapButton`).
- **Cars:** mine have a part `Chassis` with the tag `DreamCar`. Fuel and garage scripts can find them by that tag. Use only one drive script for each car.
- **Fishing Pier job:** it fits on the pier of Dream Bay. The vault script looks for parts named `FishingSpot` and `FishMarket`. They are not in this version yet.

**3. Things I could not be sure about**
- `Sounds.luau`: the file ending of `action_falling` (`.mp3` or `.ogg`) differs between Roblox versions. If the slides have no wind sound, change the ending.
- Character movements (sit, wave, walk, dance) use Roblox's own animation numbers, written from memory. If somebody does not move, check `MOVES` in `People.luau`.
- Poses (sliding, hanging on the zip line, surfing, skating) are set on the joints of the character every frame. If a newer avatar does not bend, look at `poses` in `Play.luau`.
- Boats are held on the water by a script that sets their speed, not by real buoyancy. If they jump or sink in Studio, look for `floats` in `Cars.luau` and for `boat` in `Drive.luau`.
- The ground is written by a script when the game starts (`Land.luau`, `Lawns.luau`). `RealGround = false` keeps the flat pieces.
- The real game uses the sound `electronicpingshort.wav` (metro chime, school bell). That file is no longer in the current Roblox files, so those two may be silent there. Not changed, only noticed.

**4. Putting it into the real game, only after the owner says yes in chat**
- Back up `DreamBuilders.rbxl` and check the SHA-256. Work in a new `DreamBuilders_TEST_` copy first.
- Insert the buildings from `models/`, then `DreamCity_Scripts.rbxm`. It has three folders, and each one says where its content goes: `DreamCity` into ReplicatedStorage, `DreamCityServer` into ServerScriptService, `DreamCityClient` into StarterPlayerScripts.
- All settings are in `ReplicatedStorage.DreamCity.Config`.
- Pools and the sea must stay on Roblox's 4-stud water grid. Move buildings only in steps of 4 studs and turn them only by 90 degrees.
- The routes of the train, plane, helicopter, boat, traffic and gulls, the ground and the travel map are world positions. If Dream Bay is moved, build it again from `source/` instead of dragging it.

## Before publishing: for the owner's dad
- Fill in Roblox's content questionnaire for the new places. There is no alcohol, no gambling, no weapons and no blood in the cities. There are three claw machines: free, no money, and skill decides. The paid prize wheel and paid claw from the handoff are random prizes for game money and would change that answer, so please decide about them first.
- Decide about the wedding party for the two story people. Older Roblox rules did not allow weddings at all, and I could not find a clear sentence in the current ones. `WeddingParty = false` in the settings removes it completely.
- Roblox pages: content ratings https://create.roblox.com/docs/production/promotion/content-ratings and community standards https://about.roblox.com/community-standards
