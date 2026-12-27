--!nocheck
-- lune run test/ground job.json : the ground and the plants for the pictures, worked out by the game's own modules
-- lune run test/ground check    : looks at everything that grows in the whole world
local fs, process, serde, luau, roblox = require("@lune/fs"), require("@lune/process"), require("@lune/serde"), require("@lune/luau"), require("@lune/roblox")
local cache = {}
local function load(name)
	if cache[name] == nil then
		local up = setmetatable({ FindFirstChild = function(_, n) return n end }, { __index = function(_, n) return n end })
		cache[name] = luau.load(luau.compile(fs.readFile("src/shared/" .. name .. ".luau"), { optimizationLevel = 2 }), { debugName = name, environment = { script = { Parent = up }, require = load }, codegenEnabled = true })()
	end
	return cache[name]
end
local World, Growth, Highways = load("World"), load("Growth"), load("Highways")
World.load()
local job = process.args[1]
if job == "check" then
	local t, count, rows, fields, names, bad = os.clock(), 0, 0, 0, {}, {}
	local most, mostAt = 0, ""
	local function wrong(what, thing)
		bad[what] = (bad[what] or 0) + 1
		if bad[what] <= 4 then print("  WRONG", what, thing.name, math.round(thing.x), math.round(thing.y), math.round(thing.z)) end
	end
	for i = 0, 127 do
		for j = 0, 127 do
			local cell = Growth.cell(i, j)
			count += #cell.things; rows += #cell.rows; fields += #cell.fields
			if #cell.things > most then most, mostAt = #cell.things, (World.X0 + i * 64) .. " " .. (World.Z0 + j * 64) end
			for _, thing in cell.things do
				local kind = thing.name:gsub("%d+$", "")
				names[kind] = (names[kind] or 0) + 1
				local h = World.height(thing.x, thing.z)
				if thing.name ~= "RoadPost" then
					if World.clear(thing.x, thing.z) < 8.9 then wrong("on a road or in a town", thing) end
					if math.abs(h - thing.y) > (if kind:find("Rock") then 3.7 else 1.7) then wrong("not on the ground", thing) end
					if h < World.SEA - 0.71 then wrong("in the water", thing) end
				elseif math.abs(h - thing.y) > 1 then wrong("a post in the air", thing) end
				if thing.x < World.X0 + i * 64 - 20 or thing.x > World.X0 + i * 64 + 84 then wrong("outside of its cell", thing) end
			end
			for _, row in cell.rows do
				if math.abs(World.height(row.x, row.z) - row.y) > 1.2 then wrong("a row that is not on the ground", row) end
			end
		end
	end
	print(string.format("%d things, %d rows, %d fields in %.1f s (%.3f ms for one cell), most in one cell %d at %s", count, rows, fields, os.clock() - t, (os.clock() - t) / 16384 * 1000, most, mostAt))
	local list = {}
	for k, n in names do table.insert(list, k .. " " .. n) end
	table.sort(list)
	print(table.concat(list, ", "))
	-- the same again gives the same
	local a, b = Growth.cell(20, 30), Growth.cell(20, 30)
	print("the same every time", #a.things == #b.things and (#a.things == 0 or a.things[1].x == b.things[1].x and a.things[#a.things].turn == b.things[#b.things].turn))
	print(next(bad) and "FAILED" or "all good")
	return
end
local d = serde.decode("json", fs.readFile(job))
for n, g in d.grids do
	local out = buffer.create(g.nx * g.nz * 5)
	local at = 0
	for a = 0, g.nx - 1 do
		for b = 0, g.nz - 1 do
			local x, z = g.x0 + a * g.step, g.z0 + b * g.step
			local h, k = -30, 11
			if World.inside(x, z) then h, k = World.height(x, z) end
			buffer.writef32(out, at, h); buffer.writeu8(out, at + 4, k)
			at += 5
		end
	end
	fs.writeFile(d.out .. n .. ".bin", buffer.tostring(out))
end
local list = {}
if d.eye then
	local x, z, far = d.eye[1], d.eye[2], d.reach[3]
	for i = math.max(0, (x - far - World.X0) // 64), math.min(127, (x + far - World.X0) // 64) do
		for j = math.max(0, (z - far - World.Z0) // 64), math.min(127, (z + far - World.Z0) // 64) do
			local dx = math.max(math.abs(World.X0 + (i + 0.5) * 64 - x) - 32, 0)
			local dz = math.max(math.abs(World.Z0 + (j + 0.5) * 64 - z) - 32, 0)
			local by = math.sqrt(dx * dx + dz * dz)
			local level = if by < d.reach[1] then 1 elseif by < d.reach[2] then 2 elseif by < far then 3 else 0
			if level > 0 then
				local cell = Growth.cell(i, j)
				for _, t in cell.things do table.insert(list, { t.name, t.x, t.y, t.z, t.turn, t.lean, t.side, level, if t.far then 1 else 0 }) end
				for _, t in if level == 3 then cell.fields else cell.rows do table.insert(list, { t.name, t.x, t.y, t.z, t.turn, t.lean, t.side, level, 1 }) end
			end
		end
	end
end
fs.writeFile(d.out .. "things.json", serde.encode("json", list))
