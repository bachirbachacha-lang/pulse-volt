-- lune run test/mem : how much memory the pretend world needs, step by step
local fs, process = require("@lune/fs"), require("@lune/process")
local function step(name)
	local pid = fs.readFile("/proc/self/stat"):match("^(%d+)")
	local rss
	for line in fs.readFile("/proc/self/status"):gmatch("[^\n]+") do
		rss = line:match("^VmRSS:%s+(%d+)") or rss
	end
	print(string.format("%-22s Luau %5d MB, all %5d MB", name, gcinfo() // 1024, tonumber(rss) // 1024))
end
local W = require("./roblox")
step("start")
local w = W.new("../DreamBuilders_TEST_City.rbxl", {})
step("loaded")
for _, s in w.services.ServerScriptService.children do
	w:run(w.server, s)
end
step("scripts started")
w:advance(0.5)
step("half a second")
local me = w:join("Sam")
step("a player")
w:advance(4, 0.1)
step("four seconds")
w:advance(10, 0.1)
step("ten more")
for _ = 1, 4 do
	collectgarbage("count")
end
