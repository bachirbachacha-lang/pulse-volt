# Dream Tower for Dream Builders

**Status: Partly done.** Built and checked by computer, not yet opened or played in Roblox Studio.

**There is a newer tower in `../dream-city/`.** It has the same rooms, everything in it can be used, and its bars and wine cellar became juice bars and an arcade room (Roblox makes a game with bars or wine 18+). Take that one for the real game (`../dream-city/models/DreamTower.rbxm`).

## To look at it
Double-click `DreamBuilders_TEST_Penthouse.rbxl`, then press Play. It is a separate test place. It does not touch `DreamBuilders.rbxl`.

## Files
- `DreamBuilders_TEST_Penthouse.rbxl`: the whole tower with street, sky and lighting.
- `DreamTower.rbxm`: only the building, to put into the real game later.
- `source/`: the design and the tests that made it.

## For Claude Code on the PC
1. Open `DreamBuilders_TEST_Penthouse.rbxl` in Studio. Never publish and never use Save to Roblox.
2. Press Play and check:
   - you spawn on the street facing the entrance, and the glass doors open by themselves
   - stairs can be walked from the lobby to level 10
   - lift: Call lift, step in, click a floor button, arrive on that floor
   - ten room doors and three balcony doors open and close
   - you can sit on sofas and chairs, facing the right way (beds are for looks)
   - no red errors in Output
   - no flickering surfaces, and frame rate is fine on a phone-size device in the emulator (517 lights, 12,667 parts)
3. Report each line as working or not working.
4. Only after the owner says yes in chat: back up `DreamBuilders.rbxl`, then insert `DreamTower.rbxm` into a `DreamBuilders_TEST_` copy first.

## Known limits
- The pool, hot tub and bath water are for looks. You can't swim in them.
- Lifts move you to the matching cabin on the other floor. The cabin itself does not travel.
- TVs, taps, ovens and gym machines are for looks.
