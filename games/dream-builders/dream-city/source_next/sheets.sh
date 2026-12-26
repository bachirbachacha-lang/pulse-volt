#!/bin/bash
# ./sheets.sh : many small sheets one after the other (in the background). Results: scratchpad/s_<name>.png
export N=${N:-8}
./look.sh s_school.png "school r_class" "school r_lab" "school r_library" "school r_hall" "school r_canteen" "school r_music"
./look.sh s_homes.png "villa r_living" "villa r_kitchen" "family r_living" "courtyard r_majlis" "townrow r_living" "cabin r_living"
./look.sh s_work.png "office r_lobby" "office r_news" "office r_hq" "clinic r_in" "firestation r_in" "patrol r_in"
./look.sh s_shops.png "coffeeshop r_in" "bakery r_in" "pizzeria r_in" "bookshop r_in" "toyshop r_in" "supermarket r_in"
./look.sh s_party.png "rosehall r_in" "cinema r_lobby" "drivethrough r_in" "clothes r_in" "florist r_in" "icecream r_in"
./look.sh s_hotel.png "hotel lobby" "hotel lounge" "hotel room" "hotel suite" "hotel spa" "hotel roof"
./look.sh s_mall.png "mall hall" "mall rink" "mall bowl" "mall food" "mall toy" "mall hair"
./look.sh s_air.png "airport hall" "airport lounge" "airport arr" "needle cafe" "needle lobby" "showroom in"
./look.sh s_out.png "waterpark all" "waterpark splash" "stadium pitch" "karts start" "animalpark farm" "animalpark lion"
echo done > out/sheets_done.txt
