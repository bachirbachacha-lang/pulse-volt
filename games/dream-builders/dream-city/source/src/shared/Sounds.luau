--!strict
-- DREAM CITY: every sound in one list. The ones that start with rbxasset ship inside Roblox, so they always work.
-- The numbered ones are free music and city sounds from the Roblox library; if one is ever removed, the city just stays quiet there.
export type Sound = { id: string, volume: number, speed: number, reach: number }

local function sound(id: string, volume: number, speed: number?, reach: number?): Sound
	return { id = id, volume = volume, speed = speed or 1, reach = reach or 70 }
end
local own = "rbxasset://sounds/"
local library = "rbxassetid://"

local Sounds: { [string]: Sound } = {
	note = sound(own .. "volume_slider.ogg", 0.7, 392 / 390.3, 90), -- a soft bell note, exactly a G
	click = sound(own .. "action_jump_land.mp3", 0.25, 2.6, 30),
	thud = sound(own .. "action_jump_land.mp3", 0.6),
	drum = sound(own .. "impact_explosion_03.mp3", 0.25, 2.2, 80),
	hop = sound(own .. "action_jump.mp3", 0.5),
	rustle = sound(own .. "action_get_up.mp3", 0.6),
	splash = sound(own .. "impact_water.mp3", 0.5),
	water = sound(own .. "action_swim.mp3", 4, 1.35, 35), -- a quiet running water loop
	bubbles = sound(own .. "action_swim.mp3", 4, 0.8, 35),
	steps = sound(own .. "action_footsteps_plastic.mp3", 0.4, 1.2, 40),
	quack = sound(own .. "ouch.ogg", 0.35, 1.9, 45),
	horn = sound(own .. "volume_slider.ogg", 1, 0.72, 160),
	wind = sound(own .. "action_falling.mp3", 0.25, 0.7, 60),
	music1 = sound(library .. "1842752570", 0.35, 1, 70),
	music2 = sound(library .. "1836349336", 0.35, 1, 70),
	music3 = sound(library .. "1840081722", 0.35, 1, 70),
	music4 = sound(library .. "1840650601", 0.35, 1, 70),
	city = sound(library .. "9112784190", 0.12),
	rain = sound(library .. "1516791621", 0.4), -- the rain sound from Roblox's own guide
	gale = sound(own .. "action_falling.mp3", 0.5, 0.55, 90),
	thunder = sound(own .. "impact_explosion_03.mp3", 0.9, 0.4, 2000),
	birds = sound(library .. "9112811947", 0.12),
}

return Sounds
