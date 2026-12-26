-- lune run folk : puts dressed people into out/folk.json, to look at with render.py
local fs, serde, luau, roblox = require("@lune/fs"), require("@lune/serde"), require("@lune/luau"), require("@lune/roblox")
local env = setmetatable({ Instance = roblox.Instance, Vector3 = roblox.Vector3, CFrame = roblox.CFrame, Color3 = roblox.Color3, Enum = roblox.Enum }, { __index = getfenv and getfenv() or _G })
for _, k in { "math", "string", "table", "pairs", "ipairs", "next", "tostring", "tonumber", "type", "typeof", "assert", "error", "print", "warn", "setmetatable", "getmetatable" } do env[k] = ({ math = math, string = string, table = table, pairs = pairs, ipairs = ipairs, next = next, tostring = tostring, tonumber = tonumber, type = type, typeof = typeof, assert = assert, error = error, print = print, warn = warn, setmetatable = setmetatable, getmetatable = getmetatable })[k] end
local Folk = luau.load(luau.compile(fs.readFile("src/shared/Folk.luau")), { debugName = "Folk", environment = env })()
local V3, CF = roblox.Vector3, roblox.CFrame
local BODY = {
	{ "HumanoidRootPart", 2, 2, 1, 0, 0 }, { "LowerTorso", 2, 0.4, 1, 0, -0.8 }, { "UpperTorso", 2, 1.6, 1, 0, 0.2 }, { "Head", 1.2, 1.2, 1.2, 0, 1.6 },
	{ "LeftUpperArm", 1, 1.17, 1, -1.5, 0.45 }, { "LeftLowerArm", 1, 1.05, 1, -1.5, -0.45 }, { "LeftHand", 1, 0.3, 1, -1.5, -1.05 },
	{ "RightUpperArm", 1, 1.17, 1, 1.5, 0.45 }, { "RightLowerArm", 1, 1.05, 1, 1.5, -0.45 }, { "RightHand", 1, 0.3, 1, 1.5, -1.05 },
	{ "LeftUpperLeg", 1, 1.22, 1, -0.5, -1.4 }, { "LeftLowerLeg", 1, 1.19, 1, -0.5, -2.25 }, { "LeftFoot", 1, 0.3, 1, -0.5, -2.85 },
	{ "RightUpperLeg", 1, 1.22, 1, 0.5, -1.4 }, { "RightLowerLeg", 1, 1.19, 1, 0.5, -2.25 }, { "RightFoot", 1, 0.3, 1, 0.5, -2.85 },
}
local WHO = { { "Omar", "Neighbour", "#3f7fc4", "#33415c" }, { "Mia", "Barista", "#e8b64c", "#2f3237" }, { "Fahad", "Neighbour", "#ffffff", "#ffffff" }, { "Layla", "Neighbour", "#6f5a8a", "#2f3237" }, { "Hassan", "Baker", "#ffffff", "#2f3237" }, { "Dr. Lina", "Dentist", "#ffffff", "#2f3237" }, { "Karim", "Principal", "#b8323a", "#2f3237" }, { "Lulu", "Firefighter", "#d8a13a", "#d8a13a" },
	{ "Officer Hadi", "City patrol", "#7fa6d6", "#2b3242" }, { "Pilot Zain", "Helicopter pilot", "#ffffff", "#26304a" }, { "Farmer Joe", "Farmer", "#cf4a3d", "#3f7fc4" }, { "Runner Lena", "Runner", "#e0457b", "#26304a" }, { "Noor", "Student", "#5aa469", "#33415c" }, { "Emma", "Student", "#e58a9b", "#33415c" }, { "Grandpa Saleh", "Neighbour", "#ffffff", "#ffffff" }, { "Sara", "English teacher", "#3a9a98", "#4a4038" } }
local WIDE = { man = { 0.84, 1.0, 0.84 }, woman = { 0.74, 0.96, 0.76 }, child = { 0.68, 0.72, 0.7 } }
local parts, n = {}, 0
for i, w in WHO do
	local look = Folk.look(w[1], w[2], w[3], w[4], "stand")
	local k = WIDE[look.kind]
	local at = CF.new(((i - 1) % 8) * 3.6, 3 * k[2], ((i - 1) // 8) * -7) * CF.Angles(0, math.rad(if i % 2 == 0 then 14 else -14), 0)
	local model = roblox.Instance.new("Model")
	for _, b in BODY do
		local p = roblox.Instance.new("Part")
		local s = if b[1] == "Head" then (if look.kind == "child" then 0.88 else 0.95) else 1
		p.Name, p.Size = b[1], if b[1] == "Head" then V3.new(b[2] * s, b[3] * s, b[4] * s) else V3.new(b[2] * k[1], b[3] * k[2], b[4] * k[3])
		p.CFrame = at * CF.new(b[5] * k[1], b[6] * k[2] + (if b[1] == "Head" and look.kind == "child" then 0.12 else 0), 0)
		p.Parent = model
	end
	local folder = Folk.dress(model, look)
	for _, p in folder:GetChildren() do
		n += 1
		local x, y, z, a, b, c, d, e, f, g, h, l = p.CFrame:GetComponents()
		local col = p.Color
		local mesh = p:FindFirstChildOfClass("SpecialMesh")
		table.insert(parts, { c = { x, y, z }, s = { p.Size.X, p.Size.Y, p.Size.Z }, R = { { a, b, c }, { d, e, f }, { g, h, l } }, st = if p.Material == roblox.Enum.Material.Metal then "gold" else "paint_white", hx = string.format("#%02x%02x%02x", math.round(col.R * 255), math.round(col.G * 255), math.round(col.B * 255)), sh = if mesh then "Oval" elseif p.Shape == roblox.Enum.PartType.Cylinder then "Cylinder" else "Block", n = "Look", path = "P" .. i, nc = 1, mat = p.Material.Name })
	end
	print(w[1], look.kind, look.outfit, #folder:GetChildren())
end
table.insert(parts, { c = { 12, -0.55, -4 }, s = { 80, 1, 40 }, R = { { 1, 0, 0 }, { 0, 1, 0 }, { 0, 0, 1 } }, st = "paving", sh = "Block", n = "Ground", path = "" })
fs.writeFile("out/folk_parts.json", serde.encode("json", parts))
print(n, "parts")
