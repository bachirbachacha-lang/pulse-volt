#!/bin/bash
# uses every thing in every place, four places at a time. bash test/all.sh [deferred]   ONLY="A B" for some places
cd /home/user/dream-city/source; L=/tmp/claude-0/s/049003155446/scratchpad/lune
f(){ timeout 580 $L run test/things $M ${1/:/ } > out/test/${1//[:\/]/-}.txt 2>&1; }
export -f f; export L; export M=$1
echo "${ONLY:-DreamTower:1/8 DreamTower:2/8 DreamTower:3/8 DreamTower:4/8 DreamTower:5/8 DreamTower:6/8 DreamTower:7/8 DreamTower:8/8 SkylineOffices:1/2 SkylineOffices:2/2 SunriseSchool Streets RoseHall StarlightCinema PalmVilla CourtyardHouse FamilyHouse GardenVilla TownHouses BrickHouse FreshBasket CloudCup SunnyClinic FireStation CityPatrol BeanandDream GoldenCrumb SliceoftheMoon StoryNook ThreadandThimble ToyRocket PetalStreet Scoops GardenCottage PineCabin DreamBay SkyTrainLine BayRides ThePier Lighthouse TreasureIsland DreamBayAirport BayMall:1/3 BayMall:2/3 BayMall:3/3 SeaBreezeHotel:1/5 SeaBreezeHotel:2/5 SeaBreezeHotel:3/5 SeaBreezeHotel:4/5 SeaBreezeHotel:5/5 DreamBayStadium BayKarts SplashBay HappyPaws SkyNeedle DreamDrive BlueBeachHouse YellowBeachHouse BayVilla BayCourtyard BayFamilyHouse}" | tr ' ' '\n' | xargs -P4 -I{} bash -c 'f {}'
