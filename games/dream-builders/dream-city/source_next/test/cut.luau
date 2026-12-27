--!nocheck
-- lune run test/cut : the game file cut into pieces, one for every part of the big world -> out/cut/<name>.rbxl. The stories can then run on a small file: PLACE=out/cut/park.rbxl lune run test/play wonder
-- lune run test/cut park peak : only these pieces. Every piece has all the scripts and exactly the same buildings as the whole file.
local fs, serde, process, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/process"), require("@lune/roblox")
local plan = serde.decode("json", fs.readFile("out/cuts.json"))
local want = {}
for _, a in process.args do
	want[a] = true
end
local place = rb.deserializePlace(fs.readFile("../DreamBuilders_TEST_City.rbxl"))
local city = place:GetService("Workspace"):FindFirstChild("DreamCity")
local buildings = city:GetChildren()
fs.writeDir("out/cut")
for name, list in plan do
	if next(want) and not want[name] then
		continue
	end
	local keep, found, parts = {}, 0, 0
	for _, id in list do
		keep[id] = true
	end
	for _, b in buildings do
		if keep[b.Name] then
			b.Parent = city
			found += 1
		else
			b.Parent = nil
		end
	end
	fs.writeFile("out/cut/" .. name .. ".rbxl", rb.serializePlace(place))
	print(string.format("%s: %d of %d buildings", name, found, #list))
	if found ~= #list then
		for _, id in list do
			if not city:FindFirstChild(id) then
				print("  missing: " .. id)
			end
		end
	end
end
