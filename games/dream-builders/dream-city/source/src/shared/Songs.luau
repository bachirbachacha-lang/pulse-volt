--!strict
-- DREAM CITY: tunes for the pianos and the school bell. All of them are very old tunes that belong to everybody, or were written for this game.
export type Event = { at: number, note: number }
export type Song = { name: string, beat: number, voices: { string } }

local Songs = {}

Songs.list = {
	{
		name = "Twinkle Twinkle",
		beat = 0.42,
		voices = {
			"C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2 G4 G4 F4 F4 E4 E4 D4:2 G4 G4 F4 F4 E4 E4 D4:2 C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2",
			"C3:2 E3:2 F3:2 E3:2 D3:2 C3:2 G3:2 C3:2 E3:2 D3:2 C3:2 G3:2 E3:2 D3:2 C3:2 G3:2 C3:2 E3:2 F3:2 E3:2 D3:2 C3:2 G3:2 C3:2",
		},
	},
	{
		name = "Ode to Joy",
		beat = 0.42,
		voices = {
			"E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 E4:1.5 D4:0.5 D4:2 E4 E4 F4 G4 G4 F4 E4 D4 C4 C4 D4 E4 D4:1.5 C4:0.5 C4:2",
			"C3:4 G3:4 C3:4 G3:4 C3:4 G3:4 C3:4 G3:2 C3:2",
		},
	},
	{
		name = "Moonlight Letter",
		beat = 0.21,
		voices = {
			"E5 D#5 E5 D#5 E5 B4 D5 C5 A4:3 C4 E4 A4 B4:3 E4 G#4 B4 C5:3 E4 E5 D#5 E5 D#5 E5 B4 D5 C5 A4:3 C4 E4 A4 B4:3 E4 C5 B4 A4:5",
			"-:8 A3 E4 -:4 E3 E4 -:4 A3 E4 -:12 A3 E4 -:4 E3 E4 -:4 A3 E4",
		},
	},
	{
		name = "Are You Sleeping",
		beat = 0.4,
		voices = {
			"C4 D4 E4 C4 C4 D4 E4 C4 E4 F4 G4:2 E4 F4 G4:2 G4:0.5 A4:0.5 G4:0.5 F4:0.5 E4 C4 G4:0.5 A4:0.5 G4:0.5 F4:0.5 E4 C4 C4 G3 C4:2 C4 G3 C4:2",
		},
	},
	{
		name = "Dream City Sunrise",
		beat = 0.36,
		voices = {
			"D4 G4 B4 D5:2 B4 C5 A4 F#4 G4:3 E4 G4 C5 B4:2 G4 A4 F#4 D4 G4:3 B4 D5 G5 E5:2 C5 D5 B4 G4 A4:3 C5 B4 A4 G4:2 F#4 G4:6",
			"G3:3 G3:3 D3:3 G3:3 C3:3 G3:3 D3:3 G3:3 G3:3 C3:3 G3:3 D3:3 C3:3 D3:3 G3:6",
		},
	},
	{
		name = "The Old Garden",
		beat = 0.2,
		voices = {
			"D4 F#4 A4 D5 A3 C#4 E4 A4 B3 D4 F#4 B4 F#3 A3 C#4 F#4 G3 B3 D4 G4 D3 F#3 A3 D4 G3 B3 D4 G4 A3 C#4 E4 A4 D4 F#4 A4 D5 A3 C#4 E4 A4 B3 D4 F#4 B4 F#3 A3 C#4 F#4 G3 B3 D4 G4 D3 F#3 A3 D4 G3 B3 D4 G4 A3 C#4 E4 A4 D4:8",
			"F#5:4 E5:4 D5:4 C#5:4 B4:4 A4:4 B4:4 C#5:4 D5:2 C#5:2 A4:4 F#4:2 A4:2 A4:4 B4:2 D5:2 F#4:4 G4:2 B4:2 C#5:2 E5:2 D5:8",
		},
	},
} :: { Song }

local STEP = { C = 0, D = 2, E = 4, F = 5, G = 7, A = 9, B = 11 }

-- "F#4:0.5" -> semitones away from the G above middle C, and beats
local function read(token: string): (number?, number)
	local name, beats = token:match("^([^:]+):?([%d%.]*)$")
	local length = tonumber(beats) or 1
	if not name or name == "-" then
		return nil, length
	end
	local letter, sharp, octave = name:match("^([A-G])(#?)(%d)$")
	local step = if letter then STEP[letter] else nil
	if not step then
		return nil, length
	end
	return step + (if sharp == "#" then 1 else 0) + (tonumber(octave) :: number) * 12 - 55, length
end

-- every note of a song with the second it starts, and how long the song takes
function Songs.events(index: number): ({ Event }, number)
	local song = Songs.list[index]
	local events: { Event } = {}
	local longest = 0
	if song then
		for _, voice in song.voices do
			local at = 0
			for token in voice:gmatch("%S+") do
				local note, beats = read(token)
				if note then
					table.insert(events, { at = at, note = note })
				end
				at += beats * song.beat
			end
			longest = math.max(longest, at)
		end
		table.sort(events, function(a, b)
			return a.at < b.at
		end)
	end
	return events, longest
end

-- how fast to play the bell sound for a note that is n semitones away from G
function Songs.speed(n: number): number
	return 2 ^ (n / 12) * 392 / 390.3
end

return Songs
