#!/bin/bash
# bash test/everything.sh : every test on the file as it is now, four at a time (about 10 minutes). Results: out/test, out/play, ../TEST_RESULTS.md
cd /home/user/dream-city/source; export L=/tmp/claude-0/s/049003155446/scratchpad/lune
job(){
  case $1 in
    use) timeout 580 $L run test/things ${2/:/ } > out/test/${2//[:\/]/-}.txt 2>&1;;
    play) timeout 580 $L run test/play $2 > out/play/$2.txt 2>&1;;
    late) timeout 580 $L run test/play deferred $2 > out/play/${2}_deferred.txt 2>&1;;
    first) timeout 580 $L run test/first > out/first.txt 2>&1;;
  esac
  echo "$(date +%H:%M:%S) $1 $2" >> out/everything.log
}
export -f job
sha256sum ../DreamBuilders_TEST_City.rbxl > out/everything.log
U="DesertCamp:1/1 DreamTower:1/8 DreamTower:2/8 DreamTower:3/8 DreamTower:4/8 DreamTower:5/8 DreamTower:6/8 DreamTower:7/8 DreamTower:8/8 SeaBreezeHotel:1/5 SeaBreezeHotel:2/5 SeaBreezeHotel:3/5 SeaBreezeHotel:4/5 SeaBreezeHotel:5/5 BayMall:1/3 BayMall:2/3 BayMall:3/3 SkylineOffices:1/2 SkylineOffices:2/2 SunriseSchool Streets RoseHall StarlightCinema PalmVilla CourtyardHouse FamilyHouse GardenVilla TownHouses BrickHouse FreshBasket CloudCup SunnyClinic FireStation CityPatrol BeanandDream GoldenCrumb SliceoftheMoon StoryNook ThreadandThimble ToyRocket PetalStreet Scoops GardenCottage PineCabin DreamBay SkyTrainLine BayRides ThePier Lighthouse TreasureIsland DreamBayAirport DreamBayStadium BayKarts SplashBay HappyPaws SkyNeedle DreamDrive BlueBeachHouse YellowBeachHouse BayVilla BayCourtyard BayFamilyHouse"
P="pool lifts two day home people travel school cars1 cars2 cars3 cars4 cars5 rides party cheat cheat2 airport animals mall sea slides sport claw bowling tickets boards rideSkyTrain rideDreamPlane rideSkyTour rideTourBoat rideLazyRiver rideCamelRide ground traffic traffic_client traffic_queue weather_wet weather_dry folk fire camp"
D="rides sea slides mall animals tickets sport party"
{ for p in $P; do echo "play $p"; done; echo first; for u in $U; do echo "use $u"; done; for d in $D; do echo "late $d"; done; } | xargs -P4 -L1 bash -c 'job $0 $1'
sha256sum ../DreamBuilders_TEST_City.rbxl >> out/everything.log
python3 test/summary.py >> out/everything.log
