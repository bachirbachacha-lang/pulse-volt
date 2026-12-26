--!strict
-- DREAM CITY: settings. This is the only place where these numbers and switches are kept.
return {
	-- day and night. Set DayNight to false if the game already has its own.
	DayNight = true,
	DayMinutes = 14, -- one whole day and night, in real minutes
	StartHour = 9.5,

	-- using things
	UseDistance = 9, -- how close you stand to use something, in studs
	ServerSlack = 7, -- extra studs the server allows, because players keep moving while the message travels
	MaxItems = 6, -- how many foods and toys one player can carry

	-- people in the city
	People = true,
	PeopleAppear = 150, -- they appear when a player is this close ...
	PeopleVanish = 220, -- ... and go when everybody is further away than this

	-- the big map with fast travel (made for the test place)
	MapButton = true,
	TravelWait = 3, -- seconds between two trips

	-- Rose Hall. Set WeddingParty to false to take the wedding party out completely.
	WeddingParty = true,

	-- water colour for the whole place. Set to false to keep the colours the game already has.
	SetWaterLook = true,

	-- small hello message when somebody joins
	Welcome = "Welcome to Dream City! Walk up to anything and press the button that pops up.",
}
