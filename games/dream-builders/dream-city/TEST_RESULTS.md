# Test results

All of this ran in a copy of Roblox that I wrote for testing (`source/test/roblox.luau`). It runs the real scripts of the city, but it is **not** Roblox Studio.

This file: `DreamBuilders_TEST_City.rbxl`, SHA-256 `c44a999b95a912daef0d2d9b0b9ad5732adcae00a5773071c769f40a65539ade`.

**Which tests ran on exactly this file:** the stories `travel`, `cars1`, `cars2`, `people`, `animals`, `camp` and the usable things of the Desert Camp. All the other tests ran on the file from a few hours earlier (SHA-256 `50d8f573c5055947539862b4f4379711ecb2130485491f05d06dedd97d6d0208`). The only difference between the two is one person, Layla on the Star Deck, who stood 0.4 studs too deep in the floor and was moved up. The scripts are the same.

In the first run 16 checks of 38,569 failed. 15 of them were mistakes in the tests themselves (they looked at an invisible part of the animals, drove cars over the dunes at one height, and did not know that the Desert Camp is an open place). One was real: Layla. The tests and Layla were corrected, and these stories ran again.

## A player walks up to every thing and uses it

4098 tries, 0 not reachable, 0 without an effect, 0 errors, 0 warnings.

| Place | Tries | Not reachable | No effect | Errors | Warnings |
|---|---|---|---|---|---|
| BayCourtyard | 47 | 0 | 0 | 0 | 0 |
| BayFamilyHouse | 64 | 0 | 0 | 0 | 0 |
| BayKarts | 14 | 0 | 0 | 0 | 0 |
| BayMall-1-3 | 72 | 0 | 0 | 0 | 0 |
| BayMall-2-3 | 73 | 0 | 0 | 0 | 0 |
| BayMall-3-3 | 72 | 0 | 0 | 0 | 0 |
| BayRides | 0 | 0 | 0 | 0 | 0 |
| BayVilla | 65 | 0 | 0 | 0 | 0 |
| BeanandDream | 35 | 0 | 0 | 0 | 0 |
| BlueBeachHouse | 40 | 0 | 0 | 0 | 0 |
| BrickHouse | 64 | 0 | 0 | 0 | 0 |
| CityPatrol | 18 | 0 | 0 | 0 | 0 |
| CloudCup | 8 | 0 | 0 | 0 | 0 |
| CourtyardHouse | 47 | 0 | 0 | 0 | 0 |
| DesertCamp-1-1 | 23 | 0 | 0 | 0 | 0 |
| DreamBay | 39 | 0 | 0 | 0 | 0 |
| DreamBayAirport | 60 | 0 | 0 | 0 | 0 |
| DreamBayStadium | 42 | 0 | 0 | 0 | 0 |
| DreamDrive | 24 | 0 | 0 | 0 | 0 |
| DreamTower-1-8 | 164 | 0 | 0 | 0 | 0 |
| DreamTower-2-8 | 165 | 0 | 0 | 0 | 0 |
| DreamTower-3-8 | 165 | 0 | 0 | 0 | 0 |
| DreamTower-4-8 | 165 | 0 | 0 | 0 | 0 |
| DreamTower-5-8 | 165 | 0 | 0 | 0 | 0 |
| DreamTower-6-8 | 165 | 0 | 0 | 0 | 0 |
| DreamTower-7-8 | 164 | 0 | 0 | 0 | 0 |
| DreamTower-8-8 | 164 | 0 | 0 | 0 | 0 |
| FamilyHouse | 64 | 0 | 0 | 0 | 0 |
| FireStation | 36 | 0 | 0 | 0 | 0 |
| FreshBasket | 30 | 0 | 0 | 0 | 0 |
| GardenCottage | 29 | 0 | 0 | 0 | 0 |
| GardenVilla | 65 | 0 | 0 | 0 | 0 |
| GoldenCrumb | 17 | 0 | 0 | 0 | 0 |
| HappyPaws | 18 | 0 | 0 | 0 | 0 |
| Lighthouse | 4 | 0 | 0 | 0 | 0 |
| PalmVilla | 65 | 0 | 0 | 0 | 0 |
| PetalStreet | 38 | 0 | 0 | 0 | 0 |
| PineCabin | 21 | 0 | 0 | 0 | 0 |
| RoseHall | 27 | 0 | 0 | 0 | 0 |
| Scoops | 7 | 0 | 0 | 0 | 0 |
| SeaBreezeHotel-1-5 | 119 | 0 | 0 | 0 | 0 |
| SeaBreezeHotel-2-5 | 120 | 0 | 0 | 0 | 0 |
| SeaBreezeHotel-3-5 | 120 | 0 | 0 | 0 | 0 |
| SeaBreezeHotel-4-5 | 119 | 0 | 0 | 0 | 0 |
| SeaBreezeHotel-5-5 | 119 | 0 | 0 | 0 | 0 |
| SkyNeedle | 41 | 0 | 0 | 0 | 0 |
| SkyTrainLine | 29 | 0 | 0 | 0 | 0 |
| SkylineOffices-1-2 | 170 | 0 | 0 | 0 | 0 |
| SkylineOffices-2-2 | 171 | 0 | 0 | 0 | 0 |
| SliceoftheMoon | 5 | 0 | 0 | 0 | 0 |
| SplashBay | 14 | 0 | 0 | 0 | 0 |
| StarlightCinema | 16 | 0 | 0 | 0 | 0 |
| StoryNook | 20 | 0 | 0 | 0 | 0 |
| Streets | 101 | 0 | 0 | 0 | 0 |
| SunnyClinic | 23 | 0 | 0 | 0 | 0 |
| SunriseSchool | 172 | 0 | 0 | 0 | 0 |
| ThePier | 32 | 0 | 0 | 0 | 0 |
| ThreadandThimble | 12 | 0 | 0 | 0 | 0 |
| TownHouses | 88 | 0 | 0 | 0 | 0 |
| ToyRocket | 19 | 0 | 0 | 0 | 0 |
| TreasureIsland | 3 | 0 | 0 | 0 | 0 |
| YellowBeachHouse | 40 | 0 | 0 | 0 | 0 |

Not counted as misses: bath seats (they are switched off until the bath is full), and cars, ducks and the flower arch (this test has no walking spots for them; the stories below use them). BayRides has 0 tries because the train, plane, helicopter and tour boat are used in the ride stories.

## Stories: longer games with one or two players

A name with `_deferred` is the same story again with deferred signals, the setting of a new Roblox place.

38576 checks passed, 0 failed.

| Story | Passed | Failed | Errors |
|---|---|---|---|
| airport | 66 | 0 | 0 |
| animals | 364 | 0 | 0 |
| animals_deferred | 364 | 0 | 0 |
| boards | 40 | 0 | 0 |
| bowling | 103 | 0 | 0 |
| camp | 24 | 0 | 0 |
| cars1 | 188 | 0 | 0 |
| cars2 | 192 | 0 | 0 |
| cars3 | 194 | 0 | 0 |
| cars4 | 188 | 0 | 0 |
| cars5 | 190 | 0 | 0 |
| cheat | 15 | 0 | 0 |
| cheat2 | 258 | 0 | 0 |
| claw | 86 | 0 | 0 |
| day | 3 | 0 | 0 |
| fire | 181 | 0 | 0 |
| folk | 19 | 0 | 0 |
| ground | 279 | 0 | 0 |
| home | 395 | 0 | 0 |
| lifts | 780 | 0 | 0 |
| mall | 354 | 0 | 0 |
| mall_deferred | 354 | 0 | 0 |
| party | 24 | 0 | 0 |
| party_deferred | 24 | 0 | 0 |
| people | 1281 | 0 | 0 |
| pool | 1171 | 0 | 0 |
| rideCamelRide | 12 | 0 | 0 |
| rideDreamPlane | 12 | 0 | 0 |
| rideLazyRiver | 11 | 0 | 0 |
| rideSkyTour | 12 | 0 | 0 |
| rideSkyTrain | 12 | 0 | 0 |
| rideTourBoat | 12 | 0 | 0 |
| rides | 233 | 0 | 0 |
| rides_deferred | 233 | 0 | 0 |
| school | 307 | 0 | 0 |
| sea | 308 | 0 | 0 |
| sea_deferred | 308 | 0 | 0 |
| slides | 63 | 0 | 0 |
| slides_deferred | 63 | 0 | 0 |
| sport | 70 | 0 | 0 |
| sport_deferred | 70 | 0 | 0 |
| tickets | 40 | 0 | 0 |
| tickets_deferred | 40 | 0 | 0 |
| traffic | 29040 | 0 | 0 |
| traffic_client | 19 | 0 | 0 |
| traffic_queue | 4 | 0 | 0 |
| travel | 404 | 0 | 0 |
| two | 139 | 0 | 0 |
| weather_dry | 6 | 0 | 0 |
| weather_wet | 21 | 0 | 0 |
