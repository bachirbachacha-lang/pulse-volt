--!nocheck
local W = require("./roblox")
local w = W.new("../DreamBuilders_TEST_City.rbxl")
for _, s in w.services.ServerScriptService.children do w:run(w.server, s) end
w:advance(0.5)
local Traffic, Roads, Clock = w:module(w.server, "Traffic"), w:module(w.server, "Roads"), w:module(w.server, "Clock")
local car = Traffic.autos[1][1]
for i = 1, 260 do
	w:advance(0.1, 0.1)
	local s, v = Roads.motion(car.motion, Clock.elapsed())
	if i % 5 == 0 then
		local a = ""
		for _, l in car.route.stops do a ..= string.format(" %.0f:%s", (l[1] - s - car.long / 2) % car.route.length, Clock.signal(l[2], Clock.now())) end
		print(string.format("%.1f s=%.1f v=%.1f goal=%.0f a=%.1f", Clock.elapsed(), s, v, car.motion.goal, car.motion.a), a)
	end
end
