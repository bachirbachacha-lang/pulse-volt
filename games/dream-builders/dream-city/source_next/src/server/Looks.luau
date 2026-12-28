--!strict
-- DREAM CITY: clothes, hats and hair, built from simple parts. Players change in wardrobes, and the people in the city wear them too.
local Looks = {}

type Shape = "Block" | "Ball" | "Cylinder"
local M = Enum.Material

local function limb(character: Model, name: string): BasePart?
	local part = character:FindFirstChild(name)
	return if part and part:IsA("BasePart") then part else nil
end

-- one piece of clothing, fixed to a part of the body
local function piece(folder: Instance, on: BasePart, size: Vector3, offset: CFrame, colour: string, material: Enum.Material?, shape: Shape?, see: number?)
	local part = Instance.new("Part")
	part.Name = "Wear"
	part.Shape = if shape == "Cylinder" then Enum.PartType.Cylinder else Enum.PartType.Block
	if shape == "Ball" then
		-- a round mesh can be wider than it is tall; a ball part cannot
		local round = Instance.new("SpecialMesh")
		round.MeshType = Enum.MeshType.Sphere
		round.Parent = part
	end
	part.Size = size
	part.Color = Color3.fromHex(colour)
	part.Material = material or M.Fabric
	part.Transparency = see or 0
	part.TopSurface, part.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	part.CanCollide, part.CanTouch, part.CanQuery, part.Massless = false, false, false, true
	-- a cylinder lies along X in Roblox, so stand it up
	local turn = if shape == "Cylinder" then CFrame.Angles(0, 0, math.rad(90)) else CFrame.identity
	part.CFrame = on.CFrame * offset * turn
	local weld = Instance.new("Weld")
	weld.Part0, weld.Part1, weld.C0 = on, part, offset * turn
	weld.Parent = part
	part.Parent = folder
end

type Tailor = {
	folder: Instance,
	character: Model,
	-- a shell around a limb, a little bigger than the limb
	shell: (names: { string }, grow: number, colour: string, material: Enum.Material?) -> (),
	-- something on the head, measured in head heights: x, y, z, then width, height, depth
	head: (x: number, y: number, z: number, w: number, h: number, d: number, colour: string, material: Enum.Material?, shape: Shape?, see: number?) -> (),
	-- something on another limb, measured in studs
	on: (name: string, x: number, y: number, z: number, w: number, h: number, d: number, colour: string, material: Enum.Material?, shape: Shape?) -> (),
}

local function tailor(character: Model, folder: Instance): Tailor
	return {
		folder = folder,
		character = character,
		shell = function(names, grow, colour, material)
			for _, name in names do
				local part = limb(character, name)
				if part then
					piece(folder, part, part.Size * Vector3.new(grow, 1.02, grow) + Vector3.new(0.02, 0.02, 0.02), CFrame.identity, colour, material)
				end
			end
		end,
		head = function(x, y, z, w, h, d, colour, material, shape, see)
			local part = limb(character, "Head")
			if part then
				local u = part.Size.Y
				local size = if shape == "Cylinder" then Vector3.new(h * u, w * u, d * u) else Vector3.new(w * u, h * u, d * u)
				piece(folder, part, size, CFrame.new(x * u, y * u, z * u), colour, material, shape, see)
			end
		end,
		on = function(name, x, y, z, w, h, d, colour, material, shape)
			local part = limb(character, name)
			if part then
				local size = if shape == "Cylinder" then Vector3.new(h, w, d) else Vector3.new(w, h, d)
				piece(folder, part, size, CFrame.new(x, y, z), colour, material, shape)
			end
		end,
	}
end

local TOP = { "UpperTorso", "Torso" }
local ARMS = { "LeftUpperArm", "RightUpperArm", "LeftLowerArm", "RightLowerArm", "Left Arm", "Right Arm" }
local SLEEVES = { "LeftUpperArm", "RightUpperArm" }
local HIPS = { "LowerTorso" }
local LEGS = { "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "Left Leg", "Right Leg" }
local SHOES = { "LeftFoot", "RightFoot" }

-- Hats and hair --------------------------------------------------------------------
local hats: { [string]: (t: Tailor, colour: string) -> () } = {}
function hats.short(t, c)
	t.head(0, 0.2, 0.09, 1.16, 1.02, 1.16, c, M.Fabric, "Ball")
end
function hats.long(t, c)
	hats.short(t, c)
	t.head(0, -0.3, 0.46, 0.98, 1.05, 0.3, c)
	t.head(-0.52, -0.15, 0.22, 0.16, 0.8, 0.5, c)
	t.head(0.52, -0.15, 0.22, 0.16, 0.8, 0.5, c)
end
function hats.bun(t, c)
	hats.short(t, c)
	t.head(0, 0.78, 0.25, 0.5, 0.5, 0.5, c, M.Fabric, "Ball")
end
function hats.curly(t, c)
	for _, p in { { 0, 0.52, 0.05 }, { -0.38, 0.42, 0 }, { 0.38, 0.42, 0 }, { 0, 0.4, 0.42 }, { -0.42, 0.15, 0.32 }, { 0.42, 0.15, 0.32 }, { 0, 0.42, -0.3 } } do
		t.head(p[1], p[2], p[3], 0.58, 0.58, 0.58, c, M.Fabric, "Ball")
	end
end
function hats.hijab(t, c)
	t.head(0, 0.04, 0.2, 1.3, 1.3, 1.3, c, M.Fabric, "Ball")
	t.head(0, -0.58, 0.04, 1.02, 0.5, 1.02, c, M.Fabric, "Cylinder")
	t.head(0, -0.82, 0, 1.45, 0.3, 0.98, c)
end
function hats.ghutra(t, c)
	t.head(0, 0.12, 0.14, 1.24, 1.24, 1.24, c, M.Fabric, "Ball")
	t.head(0, -0.42, 0.52, 1.25, 1.15, 0.2, c)
	t.head(-0.62, -0.4, 0.16, 0.14, 1, 0.72, c)
	t.head(0.62, -0.4, 0.16, 0.14, 1, 0.72, c)
	t.head(0, 0.46, 0.14, 1.1, 0.09, 1.1, "#1b1b1d", M.Fabric, "Cylinder")
	t.head(0, 0.55, 0.14, 1.02, 0.09, 1.02, "#1b1b1d", M.Fabric, "Cylinder")
end
function hats.chef(t)
	t.head(0, 0.6, 0.03, 1.06, 0.4, 1.06, "#ffffff", M.Fabric, "Cylinder")
	t.head(0, 0.95, 0.03, 1.4, 0.62, 1.4, "#ffffff", M.Fabric, "Cylinder")
end
function hats.helmet(t, c)
	t.head(0, 0.32, 0.03, 1.28, 1.1, 1.28, c, M.SmoothPlastic, "Ball")
	t.head(0, 0.28, 0.06, 1.62, 0.08, 1.75, c, M.SmoothPlastic, "Cylinder")
	t.head(0, 0.55, -0.56, 0.34, 0.4, 0.1, "#ffd75e", M.SmoothPlastic)
end
function hats.cap(t, c)
	t.head(0, 0.28, 0.04, 1.16, 1.02, 1.16, c, M.Fabric, "Ball")
	t.head(0, 0.3, -0.72, 0.78, 0.07, 0.6, c)
end
function hats.fisher(t, c)
	t.head(0, 0.3, 0.03, 1.72, 0.1, 1.72, "#c9b58a", M.Fabric, "Cylinder")
	t.head(0, 0.58, 0.03, 1.14, 0.5, 1.14, "#c9b58a", M.Fabric, "Cylinder")
	t.head(0, 0.42, 0.03, 1.18, 0.16, 1.18, c, M.Fabric, "Cylinder")
	t.head(0.42, 0.46, -0.4, 0.12, 0.26, 0.12, "#ffd75e", M.SmoothPlastic, "Ball")
end
function hats.party(t, c)
	for i = 0, 4 do
		t.head(0, 0.58 + 0.17 * i, 0, 0.72 - 0.15 * i, 0.18, 0.72 - 0.15 * i, if i % 2 == 0 then c else "#ffffff", M.SmoothPlastic, "Cylinder")
	end
	t.head(0, 1.46, 0, 0.22, 0.22, 0.22, "#ffd75e", M.Neon, "Ball")
end
function hats.bobble(t, c)
	t.head(0, 0.28, 0.04, 1.2, 1.1, 1.2, c, M.Fabric, "Ball")
	t.head(0, 0.26, 0.02, 1.24, 0.22, 1.24, "#ffffff", M.Fabric, "Cylinder")
	t.head(0, 0.92, 0.04, 0.36, 0.36, 0.36, "#ffffff", M.Fabric, "Ball")
end
function hats.space(t)
	t.head(0, 0.05, 0, 1.75, 1.75, 1.75, "#dff1ff", M.Glass, "Ball", 0.7)
	t.head(0, -0.62, 0, 1.45, 0.25, 1.45, "#e9edf2", M.SmoothPlastic, "Cylinder")
end
function hats.beard(t, c)
	t.head(0, -0.36, -0.22, 0.86, 0.6, 0.7, c, M.Fabric, "Ball")
end
function hats.glasses(t)
	t.head(-0.24, 0.06, -0.53, 0.34, 0.28, 0.05, "#1b1b1d", M.SmoothPlastic)
	t.head(0.24, 0.06, -0.53, 0.34, 0.28, 0.05, "#1b1b1d", M.SmoothPlastic)
	t.head(0, 0.08, -0.53, 0.2, 0.06, 0.05, "#1b1b1d", M.SmoothPlastic)
	t.head(-0.24, 0.06, -0.55, 0.26, 0.2, 0.04, "#bfe3ff", M.SmoothPlastic)
	t.head(0.24, 0.06, -0.55, 0.26, 0.2, 0.04, "#bfe3ff", M.SmoothPlastic)
end

function hats.racer(t, c)
	t.head(0, 0.12, 0.06, 1.5, 1.45, 1.55, c, M.SmoothPlastic, "Ball")
	t.head(0, 0.12, -0.6, 1.02, 0.42, 0.34, "#26303f", M.SmoothPlastic)
	t.head(0, 0.78, 0.1, 0.24, 0.14, 1.1, "#ffffff", M.SmoothPlastic)
end
function hats.phones(t, c)
	t.head(0, 0.68, 0.02, 1.2, 0.12, 0.2, "#2f3237", M.SmoothPlastic)
	t.head(-0.64, 0.38, 0.02, 0.12, 0.62, 0.2, "#2f3237", M.SmoothPlastic)
	t.head(0.64, 0.38, 0.02, 0.12, 0.62, 0.2, "#2f3237", M.SmoothPlastic)
	t.head(-0.66, 0, 0.02, 0.28, 0.6, 0.6, c, M.SmoothPlastic, "Ball")
	t.head(0.66, 0, 0.02, 0.28, 0.6, 0.6, c, M.SmoothPlastic, "Ball")
end
function hats.pillow(t, c)
	for i = 0, 6 do
		-- a half ring that is open at the front
		local a = math.rad(-120 + 40 * i)
		t.head(0.62 * math.sin(a), -0.62, 0.05 + 0.55 * math.cos(a), 0.56, 0.46, 0.56, c, M.Fabric, "Ball")
	end
end

-- Whole outfits ------------------------------------------------------------------------
local outfits: { [string]: (t: Tailor) -> () } = {}
outfits["Business suit"] = function(t)
	t.shell(TOP, 1.07, "#2c3445")
	t.shell(ARMS, 1.08, "#2c3445")
	t.shell(HIPS, 1.06, "#2c3445")
	t.shell(LEGS, 1.05, "#2c3445")
	t.on(TOP[1], 0, 0.25, -0.56, 0.6, 1.1, 0.06, "#f7f7f5")
	t.on(TOP[1], 0, 0.15, -0.6, 0.2, 1, 0.06, "#b8323a")
	t.shell(SHOES, 1.05, "#17181b", M.Leather)
end
outfits["Chef"] = function(t)
	t.shell(TOP, 1.07, "#ffffff")
	t.shell(ARMS, 1.08, "#ffffff")
	t.on(TOP[1], -0.25, 0.1, -0.56, 0.1, 1.1, 0.06, "#c9cdd3")
	t.on(HIPS[1], 0, -0.5, -0.56, 1.7, 1.5, 0.08, "#c9473c")
	hats.chef(t, "")
end
outfits["Doctor"] = function(t)
	t.shell(TOP, 1.08, "#ffffff")
	t.shell(ARMS, 1.09, "#ffffff")
	t.on(HIPS[1], 0, -0.7, 0.5, 2, 1.7, 0.14, "#ffffff")
	t.on(HIPS[1], -1, -0.7, 0, 0.12, 1.7, 1.1, "#ffffff")
	t.on(HIPS[1], 1, -0.7, 0, 0.12, 1.7, 1.1, "#ffffff")
	t.on(TOP[1], 0, 0.15, -0.58, 0.55, 1.2, 0.05, "#7fc4c0")
	t.on(TOP[1], 0.62, 0.3, -0.6, 0.3, 0.3, 0.05, "#2fa39b")
end
outfits["Firefighter"] = function(t)
	t.shell(TOP, 1.12, "#d8a13a")
	t.shell(ARMS, 1.13, "#d8a13a")
	t.shell(HIPS, 1.11, "#d8a13a")
	t.shell(LEGS, 1.1, "#d8a13a")
	t.on(TOP[1], 0, -0.25, 0, 2.3, 0.24, 1.17, "#f2f4cf", M.SmoothPlastic)
	for _, arm in SLEEVES do
		t.on(arm, 0, -0.35, 0, 1.2, 0.2, 1.2, "#f2f4cf", M.SmoothPlastic)
	end
	t.shell(SHOES, 1.12, "#1d1e21", M.Rubber)
	hats.helmet(t, "#c9362f")
end
outfits["Football kit"] = function(t)
	t.shell(TOP, 1.05, "#2f7fd6")
	t.shell(SLEEVES, 1.08, "#2f7fd6")
	t.shell(HIPS, 1.06, "#ffffff")
	t.shell({ "LeftUpperLeg", "RightUpperLeg" }, 1.09, "#ffffff")
	t.on(TOP[1], 0, 0.1, 0.56, 0.24, 1, 0.05, "#ffffff")
	t.on(TOP[1], -0.32, 0.42, 0.56, 0.5, 0.2, 0.05, "#ffffff")
	t.shell(SHOES, 1.06, "#ff7a2f", M.SmoothPlastic)
end
outfits["Pyjamas"] = function(t)
	t.shell(TOP, 1.07, "#9fb8e8")
	t.shell(ARMS, 1.08, "#9fb8e8")
	t.shell(HIPS, 1.07, "#9fb8e8")
	t.shell(LEGS, 1.08, "#9fb8e8")
	for i, p in { { -0.55, 0.4 }, { 0.5, 0.1 }, { -0.3, -0.35 }, { 0.45, 0.55 } } do
		t.on(TOP[1], p[1], p[2], -0.56, 0.18, 0.18, 0.05, if i % 2 == 0 then "#fff2b0" else "#ffffff", M.SmoothPlastic)
	end
	hats.bobble(t, "#6f8fd0")
end
outfits["Winter coat"] = function(t)
	t.shell(TOP, 1.2, "#c4503f")
	t.shell(ARMS, 1.2, "#c4503f")
	t.shell(HIPS, 1.2, "#c4503f")
	t.shell(LEGS, 1.05, "#39465c")
	t.on(TOP[1], 0, 0.75, 0, 1.5, 0.35, 1.35, "#f0e7d8", M.Fabric, "Cylinder")
	t.on(TOP[1], 0.35, 0.1, -0.66, 0.35, 1.2, 0.14, "#f0e7d8")
	hats.bobble(t, "#39465c")
end
outfits["Astronaut"] = function(t)
	t.shell(TOP, 1.14, "#f1f3f6", M.SmoothPlastic)
	t.shell(ARMS, 1.15, "#f1f3f6", M.SmoothPlastic)
	t.shell(HIPS, 1.13, "#f1f3f6", M.SmoothPlastic)
	t.shell(LEGS, 1.12, "#f1f3f6", M.SmoothPlastic)
	t.shell(SHOES, 1.15, "#ff8a3c", M.SmoothPlastic)
	t.on(TOP[1], 0, 0, 0.86, 1.6, 1.6, 0.6, "#d5dae2", M.SmoothPlastic)
	t.on(TOP[1], 0, 0.1, -0.62, 0.9, 0.5, 0.1, "#39465c", M.SmoothPlastic)
	t.on(TOP[1], -0.2, 0.15, -0.68, 0.16, 0.16, 0.06, "#ff5e5e", M.Neon)
	t.on(TOP[1], 0.15, 0.15, -0.68, 0.16, 0.16, 0.06, "#7be07b", M.Neon)
	hats.space(t, "")
end
outfits["Party"] = function(t)
	t.shell(TOP, 1.07, "#d9a531", M.SmoothPlastic)
	t.shell(ARMS, 1.08, "#d9a531", M.SmoothPlastic)
	t.shell(HIPS, 1.05, "#2a2140")
	t.shell(LEGS, 1.05, "#2a2140")
	t.on(TOP[1], 0, 0.2, -0.57, 0.55, 1.1, 0.05, "#fdfdfb")
	t.on(TOP[1], 0, 0.62, -0.62, 0.42, 0.2, 0.1, "#7a2f8f")
	hats.party(t, "#e0457b")
end
outfits["Hero cape"] = function(t)
	t.shell(TOP, 1.05, "#2f5fc4", M.SmoothPlastic)
	t.shell(ARMS, 1.05, "#2f5fc4", M.SmoothPlastic)
	t.shell(HIPS, 1.08, "#d8432b", M.SmoothPlastic)
	t.on(TOP[1], 0, -1.05, 0.68, 1.9, 3.5, 0.1, "#d8432b")
	t.on(TOP[1], 0, 0.15, -0.56, 0.8, 0.22, 0.06, "#ffd75e", M.Neon)
	t.on(TOP[1], 0, 0.15, -0.56, 0.22, 0.8, 0.06, "#ffd75e", M.Neon)
	t.shell(SHOES, 1.08, "#d8432b", M.SmoothPlastic)
end
outfits["Thobe and ghutra"] = function(t)
	t.shell(TOP, 1.08, "#fbfaf6")
	t.shell(ARMS, 1.1, "#fbfaf6")
	t.shell(HIPS, 1.08, "#fbfaf6")
	t.on(HIPS[1], 0, -1.15, 0, 2.12, 2.1, 1.2, "#fbfaf6")
	hats.ghutra(t, "#f6f3ee")
end
outfits["Abaya"] = function(t)
	t.shell(TOP, 1.09, "#2b2a33")
	t.shell(ARMS, 1.14, "#2b2a33")
	t.shell(HIPS, 1.09, "#2b2a33")
	t.on(HIPS[1], 0, -1.15, 0, 2.2, 2.1, 1.3, "#2b2a33")
	t.on(TOP[1], 0, 0, -0.58, 0.16, 1.5, 0.05, "#c9a35a")
end

-- what a wardrobe offers, in this order
Looks.choices = { "Business suit", "Chef", "Doctor", "Firefighter", "Football kit", "Pyjamas", "Winter coat", "Astronaut", "Party", "Hero cape", "Thobe and ghutra", "My own clothes" }

local function fresh(character: Model, name: string): Folder
	local old = character:FindFirstChild(name)
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = character
	return folder
end

function Looks.wear(character: Model, name: string)
	local folder = fresh(character, "DreamOutfit")
	local make = outfits[name]
	if make then
		make(tailor(character, folder))
	end
	character:SetAttribute("Outfit", if make then name else nil)
end

-- one hat, hair style or pair of glasses on top of what somebody already wears
function Looks.add(character: Model, hat: string, colour: string)
	local folder = character:FindFirstChild("DreamHat_" .. hat)
	if folder then
		folder:Destroy()
	end
	local make = hats[hat]
	if make then
		make(tailor(character, fresh(character, "DreamHat_" .. hat)), colour)
	end
end

function Looks.scarf(character: Model, colour: string)
	local t = tailor(character, fresh(character, "DreamHat_scarf"))
	t.on(TOP[1], 0, 0.78, 0, 1.45, 0.32, 1.25, colour, M.Fabric, "Cylinder")
	t.on(TOP[1], 0.35, 0.15, -0.6, 0.34, 1.2, 0.12, colour)
end

-- white boots with a blade under each foot
function Looks.skates(character: Model, on: boolean)
	local folder = fresh(character, "DreamHat_skates")
	if not on then
		folder:Destroy()
		return
	end
	local t = tailor(character, folder)
	t.shell(SHOES, 1.16, "#fafafa", M.Leather)
	for _, foot in SHOES do
		t.on(foot, 0, -0.22, 0, 0.12, 0.2, 1.5, "#c6ccd4", M.Metal)
	end
end

function Looks.shirt(character: Model, colour: string)
	local t = tailor(character, fresh(character, "DreamHat_shirt"))
	t.shell(TOP, 1.04, colour)
	t.shell(SLEEVES, 1.06, colour)
end

return Looks
