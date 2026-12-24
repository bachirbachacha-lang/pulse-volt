# Dream City for Dream Builders

**Status: Partly done.** Everything is built, and every usable thing was tried by computer tests. It has not been opened or played in Roblox Studio yet.

## To play it
Double-click `DreamBuilders_TEST_City.rbxl`, then press Play. It is a separate test copy. It does not touch `DreamBuilders.rbxl`.

- Walk up to anything and press **E**. If a thing can do two things, the second one is **F**.
- Press **Map** on the screen to travel to any of 29 places.
- Cars: drive with **W A S D**, **Shift** drifts, **H** horn, **L** lights, **B** blue light (fire engine, patrol car, clinic car). Jump to get out.

## What is in the city
- **Dream Tower**: the same tower as before, and now everything in it works. Real water in the pools, hot tub, baths, showers, taps, kitchens, beds, wardrobes, lamps, curtains, piano, pool table, gym, lifts.
- **TVs**: 10 different shows, all made for this game (news, football, cooking, a cartoon cat, a race and more). Computers have 5 little programs. The cinema shows 2 short films.
- **Sunrise School**: 19 rooms. Quizzes on the class boards, science lab, art, music, library, canteen, sports hall with basketball.
- **Skyline Offices**: 7 floors. Reception, game studio, TV news studio, architects, Dream Builders HQ, boardroom, gym, roof garden.
- **Old Town**: coffee shop, bakery, pizzeria, book shop, clothes shop, toy shop, flower shop, ice cream shop, market stalls and a fountain.
- **Cloud Cup**: a second coffee place with a drive-through.
- **Homes**: 2 villas with pools, a courtyard house with a majlis, 2 family houses, a cottage, a log cabin and 3 town houses.
- **Rose Hall**: parties, see below.
- **More**: supermarket, clinic, fire station with a pole to slide down, city patrol, cinema, a park with a pond, a fair with a big wheel, a carousel and a train, and 21 cars and buses to drive.
- **People**: 87 people who talk. Day and night, with street lights.

## Two things that are different on purpose
1. **Marriages.** I did not make players marry each other. Roblox does not allow dating or romance between players. Instead there is Rose Hall, a party house. You can choose a garden party, a birthday, a graduation, or the wedding party of two story people, Sultan and Amal, where players are guests.
2. **No bars, no wine.** Roblox makes a game 18+ if it has a bar or wine bottles. The bars in the tower are juice bars now, and the wine cellar is an arcade room.

## What was tested, and what was not
See `TEST_RESULTS.md`. The tests run the real scripts in a copy of Roblox that I wrote. They cannot check these things, so please look at them in Studio:
- how the cars feel on the road (real physics)
- how it looks and how fast it runs, above all on a phone
- how characters move, sit and hold things
- the sounds and music
- two real players at the same time

## Files
- `DreamBuilders_TEST_City.rbxl`: the whole city, ready to play.
- `models/`: every building on its own, and `DreamCity_Scripts.rbxm` with all the scripts.
- `DreamCity_AllInOne.jpg` and `pictures/`: computer pictures of the city. They are not screenshots from Roblox.
- `source/`: the design, the scripts and the tests. `source/HOW_TO_BUILD.md` says how to change the city and build it again.

---

## For Claude Code on the PC
The rules in the `dream-builders-rules` skill apply. Never publish and never use Save to Roblox.

**1. First test (Play in `DreamBuilders_TEST_City.rbxl`)**. Report each line as working or not working.
- [ ] You start in front of Dream Tower. A hello message appears. No red errors and no yellow "Dream City:" warnings in Output.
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
- [ ] Drive at least one small car, one bus and the fire engine. Check steering, wheels, horn, lights, getting out, and that the car does not shake or tip over.
- [ ] People stand on the floor, sit on chairs properly, walk on the pavements and talk.
- [ ] Map: travel to all 29 places.
- [ ] Night: the street lights come on (one day takes 14 minutes).
- [ ] No flickering surfaces.
- [ ] Phone in the emulator: frame rate, size of the buttons and signs. The city has 44,602 parts and 1,170 lamps, and streaming is on.
- [ ] Two players (Test, Clients and Servers, 2 players): both see doors, lifts, TVs, rides and pool shots the same way.

**2. Things I could not be sure about**
- `Sounds.luau`: the file ending of `action_falling` (`.mp3` or `.ogg`) differs between Roblox versions. If the slide has no wind sound, change the ending.
- Character movements (sit, wave, walk, dance) use Roblox's own animation numbers, written from memory. If somebody does not move, check `MOVES` in `People.luau`.
- The real game uses the sound `electronicpingshort.wav` (metro chime, school bell). That file is no longer in the current Roblox files, so those two may be silent there. Not changed, only noticed.

**3. Putting it into the real game, only after the owner says yes in chat**
- Back up `DreamBuilders.rbxl` and check the SHA-256. Work in a new `DreamBuilders_TEST_` copy first.
- Insert the buildings from `models/`, then `DreamCity_Scripts.rbxm`. It has three folders, and each one says where its content goes: `DreamCity` into ReplicatedStorage, `DreamCityServer` into ServerScriptService, `DreamCityClient` into StarterPlayerScripts.
- All settings are in `ReplicatedStorage.DreamCity.Config`. In the real game set `DayNight = false` and `SetWaterLook = false` if the game already has its own, and `MapButton = false` if fast travel is not wanted.
- Pools must stay on Roblox's 4-stud water grid. Move buildings only in steps of 4 studs and turn them only by 90 degrees.
- The city gives no money. Food, clothes and cars are free here. Prices and jobs would have to be connected to the real game's own server scripts.

## Before publishing: for the owner's dad
- Fill in Roblox's content questionnaire for the new places. There is no alcohol, no gambling, no weapons and no blood in the city.
- Decide about the wedding party for the two story people. Older Roblox rules did not allow weddings at all, and I could not find a clear sentence in the current ones. `WeddingParty = false` in the settings removes it completely.
- Roblox pages: content ratings https://create.roblox.com/docs/production/promotion/content-ratings and community standards https://about.roblox.com/community-standards
