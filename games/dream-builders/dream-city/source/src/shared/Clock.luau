--!strict
-- DREAM CITY: time. The server and every player work out the same time by themselves, so nothing has to be sent around.
local Config = require(script.Parent.Config)

local Clock = {}

local DAY_PART = 0.7 -- the sunny part takes 70% of the real time, the night 30%

function Clock.now(): number
	return workspace:GetServerTimeNow()
end

-- seconds since this server started
function Clock.elapsed(): number
	local began = script.Parent:GetAttribute("Began")
	return if type(began) == "number" then math.max(0, Clock.now() - began) else 0
end

-- the hour in the city, from 0 to 24
function Clock.hour(): number
	local start = (Config.StartHour - 6) / 12.5 * DAY_PART
	local u = (Clock.elapsed() / (Config.DayMinutes * 60) + start) % 1
	if u < DAY_PART then
		return 6 + 12.5 * u / DAY_PART
	end
	return (18.5 + 11.5 * (u - DAY_PART) / (1 - DAY_PART)) % 24
end

function Clock.isNight(hour: number): boolean
	return hour < 6.4 or hour > 17.9
end

-- traffic lights: "green", "amber" or "red". Phase 0 is the avenues, phase 1 the roads that cross them.
function Clock.signal(phase: number, t: number): string
	local u = t % 28
	if phase == 1 then
		u = (u + 14) % 28
	end
	if u < 11 then
		return "green"
	elseif u < 13 then
		return "amber"
	end
	return "red"
end

return Clock
