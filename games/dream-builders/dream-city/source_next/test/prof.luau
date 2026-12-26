--!nocheck
-- which script needs how much time (only a hint: this is not the real Roblox)
local process, rb = require("@lune/process"), require("@lune/roblox")
local W = require("./roblox")
local w = W.new("../DreamBuilders_TEST_City.rbxl")
for _, s in w.services.ServerScriptService.children do w:run(w.server, s) end
w:advance(0.5)
local x, z = tonumber(process.args[1] or "0"), tonumber(process.args[2] or "-60")
local me = w:join("Sam")
w:put(me, rb.CFrame.new(x, 3, z))
w:advance(2, 0.1)
w.prof = {}
local t = os.clock()
w:advance(4, 0.1)
local all = os.clock() - t
local list, sum = {}, 0
for k, v in w.prof do
	table.insert(list, { k, v })
	sum += v
end
table.sort(list, function(a, b) return a[2] > b[2] end)
print(string.format("40 steps took %.1f s, of it scripts %.1f s", all, sum))
for i = 1, 14 do
	if list[i] then print(string.format("%6.2f  %s", list[i][2], list[i][1])) end
end
