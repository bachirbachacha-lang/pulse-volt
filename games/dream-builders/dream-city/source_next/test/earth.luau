--!nocheck
-- lune run test/earth : reads the map of the huge world like the game does and measures how long it takes (the numbers are compared by test/earth.py)
local fs, roblox, process = require("@lune/fs"), require("@lune/roblox"), require("@lune/process")
local luau = require("@lune/luau")
local cache = {}
local function load(name)
	if cache[name] == nil then
		local fake = { Parent = { FindFirstChild = function(_, n) return n end } }
		setmetatable(fake.Parent, { __index = function(_, n) return n end })
		local env = setmetatable({ script = fake, require = load }, { __index = getfenv and nil or _G })
		local f = luau.load(luau.compile(fs.readFile("src/shared/" .. name .. ".luau"), { optimizationLevel = 2 }), { debugName = name, environment = { script = fake, require = load }, codegenEnabled = true })
		cache[name] = f()
	end
	return cache[name]
end
local World = load("World")
local t = os.clock()
World.load()
print(string.format("map read in %.3f s", os.clock() - t))
local rows = {}
t = os.clock()
local count = 0
for x = World.X0 + 2, World.X1 - 1, 4 * 8 do
	for z = World.Z0 + 2, World.Z1 - 1, 4 * 8 do
		local h, k = World.height(x, z)
		count += 1
		rows[count] = string.format("%d %d %.3f %d %d", x, z, h, k, World.growsAt(x, z))
	end
end
print(string.format("%d heights in %.3f s, %.2f millionths each", count, os.clock() - t, (os.clock() - t) / count * 1e6))
t = os.clock()
local sum = 0
for i = 1, 400000 do
	local h = World.height(-4600 + (i * 37) % 5000, -4000 + (i * 91) % 8000)
	sum += h
end
print(string.format("only the heights: %.2f millionths each", (os.clock() - t) / 400000 * 1e6))
fs.writeFile("out/earth.txt", table.concat(rows, "\n"))
