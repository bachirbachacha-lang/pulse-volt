--!strict
-- DREAM CITY: how the people look. A plain Roblox body gets round arms and legs, a face, hair, shoes and work clothes.
-- Only looks: every device draws this for itself (client module Dress), so the server and the network have no extra work.
local Folk = {}

export type Look = { kind: string, skin: string, shirt: string, pants: string, hair: string, hairColour: string, outfit: string, glasses: boolean, beard: string?, robe: boolean, eyes: string }

local M = Enum.Material
local SKIN = { "#f3cdb0", "#e0ac82", "#c98f63", "#a06d48", "#7c5138", "#eabf98" }
local DARKHAIR = { "#1f1712", "#2a1c14", "#4a2f1f", "#6b4129", "#33241b" }
local HAIR: { [string]: { string } } = {
	Layla = { "hijab", "#8a6f9e" }, Aisha = { "hijab", "#c98a9a" }, Huda = { "hijab", "#3f6f7a" }, ["Umm Khalid"] = { "hijab", "#2b2a33" }, Hessa = { "hijab", "#b79f7f" }, Noura = { "hijab", "#5f7f5f" }, Salma = { "hijab", "#d8c3a5" }, Rania = { "hijab", "#44506b" }, Amira = { "hijab", "#a8677a" }, Leila = { "hijab", "#54748c" }, Yasmin = { "hijab", "#c7b79b" }, ["Pilot Layla"] = { "hijab", "#26304a" }, Selma = { "hijab", "#3f5f8a" },
	Mia = { "long", "#6b4129" }, Sara = { "long", "#2a1c14" }, Tala = { "long", "#3a241a" }, Reem = { "long", "#1f1712" }, Farah = { "long", "#4a2f1f" }, Lola = { "long", "#8a4f2c" }, Jasmine = { "long", "#241811" }, Maya = { "long", "#5a3420" }, Lamia = { "long", "#7a2f2f" }, Mimi = { "long", "#c9954a" }, Nora = { "long", "#2a1c14" }, June = { "long", "#a5562c" }, Nadine = { "long", "#2a1c14" }, Sunny = { "long", "#d9a94e" }, Tia = { "long", "#3a241a" }, Zara = { "long", "#1f1712" }, Lea = { "long", "#6b4129" }, Mona = { "long", "#241811" }, Gina = { "long", "#4a2f1f" }, Serena = { "long", "#3a241a" }, Wendy = { "long", "#b5482f" }, Celeste = { "long", "#c9954a" }, Aria = { "long", "#5a3420" }, Skye = { "long", "#8a4f2c" }, Vera = { "long", "#2a1c14" }, Fay = { "long", "#6b4129" }, Dina = { "long", "#1f1712" }, ["Maya Kick"] = { "tail", "#5a3420" },
	Emma = { "bun", "#c9954a" }, Hana = { "bun", "#2a1c14" }, Yara = { "bun", "#3a241a" }, Lina = { "bun", "#6b4129" }, Pia = { "bun", "#a5562c" }, Hala = { "bun", "#1f1712" }, Dana = { "bun", "#4a2f1f" }, ["Officer Rima"] = { "bun", "#2a1c14" }, ["Wheel Wanda"] = { "bun", "#b5482f" }, Nina = { "bun", "#4a2f1f" }, Ingrid = { "bun", "#e0b765" }, Kiki = { "bun", "#1f1712" }, ["Dr. Lina"] = { "bun", "#2a1c14" }, ["Nurse Noor"] = { "bun", "#3a241a" }, ["Nurse Amal"] = { "bun", "#1f1712" }, ["Chef Aya"] = { "bun", "#2a1c14" }, Coco = { "bun", "#c04f7a" }, Mei = { "bun", "#17120f" }, Ines = { "bun", "#5a3420" }, Lily = { "bun", "#c9954a" }, Polly = { "bun", "#b5482f" }, Rita = { "bun", "#8b8580" }, ["Skipper Dana"] = { "bun", "#4a2f1f" }, Praline = { "bun", "#6b4129" },
	["Runner Lena"] = { "tail", "#c9954a" }, ["Coach Mira"] = { "tail", "#2a1c14" }, ["Coach Rosa"] = { "tail", "#3a241a" }, ["Turbo Tara"] = { "tail", "#b5482f" }, Zuzu = { "tail", "#e08a3c" }, ["Captain Coral"] = { "tail", "#a5562c" }, Shelly = { "tail", "#2fa39b" }, ["Lifeguard Lou"] = { "tail", "#d9a94e" }, Lulu = { "tail", "#4a2f1f" },
	Jude = { "curly", "#2a1c14" }, Noor = { "curly", "#1f1712" }, Lulwa = { "curly", "#6b4129" }, Leo = { "curly", "#c9954a" }, Zed = { "curly", "#2a1c14" }, Bobo = { "curly", "#3a241a" }, Ravi = { "curly", "#17120f" }, Theo = { "curly", "#6b4129" }, Boing = { "curly", "#e08a3c" },
	["Grandpa Saleh"] = { "short", "#e9e7e1" }, ["Old Hamid"] = { "short", "#d8d5ce" }, ["Uncle Samir"] = { "short", "#8b8580" }, Salim = { "short", "#b9b5ad" },
}
local WOMAN = { long = true, bun = true, tail = true, hijab = true }
local ALSO_WOMAN = { Lulwa = true, Noor = true, Jude = true }
local THOBE = { ["Grandpa Saleh"] = true, Fahad = true, Faisal = true, Khalid = true, Majid = true, Salem = true }
local BEARD = { ["Grandpa Saleh"] = "#f1efe9", ["Old Hamid"] = "#dcd8d0", Salim = "#c4c0b8", ["Uncle Samir"] = "#8b8580", ["Farmer Joe"] = "#7a4a2a", Hassan = "#2a1c14", Bruno = "#3a241a", Salem = "#1f1712", ["Tower Tom"] = "#6b4129", ["Captain Nour"] = "#2a1c14", ["Big Ben"] = "#1f1712" }
local OUTFIT: { [string]: string } = {
	Chef = "chef", ["Pizza chef"] = "chef", ["Deli chef"] = "chef", Baker = "chef", ["Fair cook"] = "chef", ["Popcorn chef"] = "chef", ["Burger chef"] = "chef", ["Noodle chef"] = "chef", ["Grill chef"] = "chef", ["Breakfast chef"] = "chef",
	Doctor = "doctor", Dentist = "doctor", Nurse = "doctor", ["Science teacher"] = "doctor", ["Fire captain"] = "fire", Firefighter = "fire",
	Principal = "suit", ["News reader"] = "suit", Director = "suit", Reporter = "suit", ["Tour guide"] = "suit", Receptionist = "suit",
	Barista = "apron", ["Juice maker"] = "apron", ["Juice chef"] = "apron", Florist = "apron", ["Flower seller"] = "apron", ["Fruit seller"] = "apron", ["Ice cream maker"] = "apron", ["Ice cream seller"] = "apron", ["Snack seller"] = "apron", ["Sweet maker"] = "apron", ["Sweet seller"] = "apron", ["Toy maker"] = "apron", Painter = "apron", Hairdresser = "apron", ["Drinks seller"] = "apron", ["Art teacher"] = "apron", Cashier = "apron", ["Penguin keeper"] = "apron",
	["City patrol"] = "guard", ["Lost and found"] = "guard", ["Scanner helper"] = "guard", ["Gate helper"] = "guard", ["Park ranger"] = "guard", ["Lion keeper"] = "guard", ["Race marshal"] = "guard", ["Door helper"] = "guard",
	Pilot = "pilot", ["Helicopter pilot"] = "pilot", ["Air controller"] = "pilot", ["Boat captain"] = "pilot", ["Harbour master"] = "pilot",
	Farmer = "overall", Mechanic = "overall", ["Kart mechanic"] = "overall", Builder = "overall", ["Ride helper"] = "overall", Fisher = "overall",
	Coach = "sport", Runner = "sport", Striker = "sport", Midfielder = "sport", Goalkeeper = "sport", ["Football coach"] = "sport", ["Swim teacher"] = "sport", Lifeguard = "sport", ["Sport helper"] = "sport", ["Jump helper"] = "sport", Player = "sport", Fan = "sport",
}
local CHILD = { Student = true, ["Little splasher"] = true, Player = true, Juggler = false }

local function pick<T>(list: { T }, word: string): T
	local n = 0
	for i = 1, #word do
		n += word:byte(i) * i
	end
	return list[n % #list + 1]
end

-- who looks how: worked out from the name and the job, so it is the same everywhere
function Folk.look(name: string, role: string, shirt: string, pants: string, pose: string): Look
	local hair = HAIR[name] or { if pick({ 1, 2, 3 }, name) == 1 then "side" else "short", pick(DARKHAIR, name) }
	local woman = WOMAN[hair[1]] == true or ALSO_WOMAN[name] == true
	local outfit = if THOBE[name] then "thobe" else OUTFIT[role] or "plain"
	local kind = if CHILD[role] then "child" elseif woman then "woman" else "man"
	return {
		kind = kind,
		skin = pick(SKIN, name .. role),
		shirt = shirt,
		pants = pants,
		hair = hair[1],
		hairColour = hair[2],
		outfit = outfit,
		glasses = pick({ 1, 2, 3, 4, 5 }, role .. name) == 1,
		beard = if kind == "man" then BEARD[name] or (if pick({ 1, 2, 3, 4 }, name .. "b") == 1 and hair[1] == "short" then hair[2] else nil) else nil,
		robe = (outfit == "thobe" or (hair[1] == "hijab" and outfit == "plain")) and pose ~= "sit",
		eyes = pick({ "#4a2f1c", "#2f2018", "#5d6b3a", "#3f6a86", "#4a2f1c" }, name .. "e"),
	}
end

local function shade(colour: string, f: number): Color3
	local c = Color3.fromHex(colour)
	return Color3.new(math.clamp(c.R * f, 0, 1), math.clamp(c.G * f, 0, 1), math.clamp(c.B * f, 0, 1))
end

type Shape = "Oval" | "Tube" | "Block"
type Add = (on: BasePart, shape: Shape, x: number, y: number, z: number, w: number, h: number, d: number, colour: Color3, turn: CFrame?, material: Enum.Material?) -> Part

local function maker(folder: Instance): Add
	return function(on, shape, x, y, z, w, h, d, colour, turn, material)
		local part = Instance.new("Part")
		part.Name = "Look"
		local place = CFrame.new(x, y, z) * (turn or CFrame.identity)
		if shape == "Tube" then
			part.Shape = Enum.PartType.Cylinder
			part.Size = Vector3.new(h, w, d)
			place *= CFrame.Angles(0, 0, math.pi / 2)
		else
			part.Size = Vector3.new(w, h, d)
			if shape == "Oval" then
				local round = Instance.new("SpecialMesh")
				round.MeshType = Enum.MeshType.Sphere
				round.Parent = part
			end
		end
		part.Color = colour
		part.Material = material or M.SmoothPlastic
		part.CanCollide, part.CanTouch, part.CanQuery, part.Massless = false, false, false, true
		part.CastShadow = math.max(w, h, d) > 0.7
		part.CFrame = on.CFrame * place
		local weld = Instance.new("Weld")
		weld.Part0, weld.Part1, weld.C0 = on, part, place
		weld.Parent = part
		part.Parent = folder
		return part
	end
end

type Pen = { add: Add, look: Look, limb: (name: string) -> BasePart?, u: number, head: BasePart, skin: Color3 }

-- something on the head, measured in head heights
local function onHead(p: Pen, shape: Shape, x: number, y: number, z: number, w: number, h: number, d: number, colour: Color3, roll: number?, pitch: number?, material: Enum.Material?)
	local u = p.u
	p.add(p.head, shape, x * u, y * u, z * u, w * u, h * u, d * u, colour, CFrame.Angles(math.rad(pitch or 0), 0, math.rad(roll or 0)), material)
end
-- something on another part of the body, measured in the size of that part
local function onLimb(p: Pen, name: string, shape: Shape, x: number, y: number, z: number, w: number, h: number, d: number, colour: Color3, turn: CFrame?, material: Enum.Material?)
	local part = p.limb(name)
	if part then
		local s = part.Size
		material = material or (if colour == p.skin then M.SmoothPlastic else M.Fabric)
		p.add(part, shape, x * s.X, y * s.Y, z * s.Z, w * s.X, h * s.Y, d * (if shape == "Tube" then s.X else s.Z), colour, turn, material)
	end
end

local SIDES = { { "Left", -1 }, { "Right", 1 } } :: { { any } }

local function face(p: Pen)
	local look, skin = p.look, p.skin
	local lip = if look.kind == "woman" then shade("#b5545a", 1) else skin:Lerp(Color3.fromHex("#8e3f3a"), 0.45)
	local lid, brow = skin:Lerp(Color3.new(0, 0, 0), 0.1), if look.hair == "hijab" then Color3.fromHex("#2a1c14") else shade(look.hairColour, 0.8)
	onHead(p, "Oval", 0, 0.1, 0.04, 0.8, 0.9, 0.9, skin)
	onHead(p, "Oval", 0, -0.14, -0.05, if look.kind == "man" then 0.7 else 0.64, 0.7, 0.76, skin)
	onHead(p, "Tube", 0, -0.6, 0.06, if look.kind == "man" then 0.4 else 0.33, 0.5, if look.kind == "man" then 0.4 else 0.33, skin)
	onHead(p, "Oval", 0, -0.045, -0.44, 0.12, 0.18, 0.15, lid)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.41, 0, 0.05, 0.09, 0.24, 0.16, skin, s * -6)
		onHead(p, "Oval", s * 0.16, 0.07, -0.385, 0.185, 0.135, 0.1, Color3.fromHex("#fbfaf7"))
		onHead(p, "Oval", s * 0.158, 0.068, -0.42, 0.098, 0.112, 0.055, Color3.fromHex(look.eyes))
		onHead(p, "Oval", s * 0.158, 0.07, -0.436, 0.046, 0.052, 0.035, Color3.fromHex("#0c0b0b"))
		onHead(p, "Oval", s * 0.165, 0.134, -0.382, 0.205, 0.045, 0.115, if look.kind == "woman" then Color3.fromHex("#2a1c14") else lid, s * -4)
		onHead(p, "Oval", s * 0.17, 0.19, -0.405, 0.2, if look.kind == "man" then 0.045 else 0.03, 0.06, brow, s * -3)
		onHead(p, "Oval", s * 0.052, -0.215, -0.41, 0.125, if look.kind == "woman" then 0.042 else 0.03, 0.06, lip, s * 17)
	end
	if look.beard then
		local c = Color3.fromHex(look.beard)
		onHead(p, "Oval", 0, -0.33, -0.12, 0.64, 0.42, 0.62, c)
		onHead(p, "Oval", 0, -0.145, -0.425, 0.26, 0.05, 0.07, c)
		for _, s in { -1, 1 } do
			onHead(p, "Oval", s * 0.32, -0.12, -0.06, 0.12, 0.42, 0.34, c)
		end
	end
	if look.glasses then
		local dark = Color3.fromHex("#1b1b1d")
		for _, s in { -1, 1 } do
			for _, bar in { { 0.17, 0.15, 0.2, 0.022 }, { 0.17, -0.015, 0.2, 0.022 }, { 0.075, 0.068, 0.022, 0.17 }, { 0.265, 0.068, 0.022, 0.17 } } do
				onHead(p, "Block", s * bar[1], bar[2], -0.49, bar[3], bar[4], 0.022, dark)
			end
			onHead(p, "Block", s * 0.34, 0.12, -0.24, 0.022, 0.022, 0.5, dark)
		end
		onHead(p, "Block", 0, 0.09, -0.49, 0.14, 0.022, 0.022, dark)
	end
end

local hairs: { [string]: (p: Pen, c: Color3) -> () } = {}
function hairs.cap(p, c)
	onHead(p, "Oval", 0, 0.2, 0.12, 0.9, 0.84, 0.94, c)
end
function hairs.short(p, c)
	hairs.cap(p, c)
	for i, f in { { -0.24, 0.4, -0.2, 20 }, { -0.08, 0.47, -0.25, 8 }, { 0.09, 0.48, -0.25, -6 }, { 0.25, 0.41, -0.19, -20 } } do
		onHead(p, "Oval", f[1], f[2], f[3], 0.26, 0.17, 0.34, if i % 2 == 0 then c else c:Lerp(Color3.new(1, 1, 1), 0.05), f[4], 14)
	end
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.4, 0.08, 0.02, 0.09, 0.3, 0.22, c)
	end
	onHead(p, "Oval", 0, -0.12, 0.36, 0.66, 0.4, 0.3, c)
end
function hairs.side(p, c)
	hairs.cap(p, c)
	onHead(p, "Oval", -0.1, 0.5, -0.12, 0.72, 0.24, 0.66, c, 10, 8)
	onHead(p, "Oval", 0.2, 0.42, -0.24, 0.42, 0.18, 0.3, c:Lerp(Color3.new(1, 1, 1), 0.05), -24, 12)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.4, 0.08, 0.02, 0.09, 0.32, 0.24, c)
	end
	onHead(p, "Oval", 0, -0.12, 0.36, 0.66, 0.4, 0.3, c)
end
local function fringe(p: Pen, c: Color3)
	onHead(p, "Oval", -0.17, 0.4, -0.24, 0.44, 0.2, 0.3, c, 24, 16)
	onHead(p, "Oval", 0.2, 0.39, -0.23, 0.38, 0.2, 0.3, c:Lerp(Color3.new(1, 1, 1), 0.05), -28, 16)
end
function hairs.long(p, c)
	hairs.cap(p, c)
	fringe(p, c)
	onHead(p, "Oval", 0, -0.24, 0.34, 0.86, 1.3, 0.36, c)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.4, -0.12, 0.08, 0.17, 1.0, 0.42, c:Lerp(Color3.new(1, 1, 1), 0.04), s * 3)
		onHead(p, "Oval", s * 0.38, -0.5, 0.14, 0.2, 0.62, 0.3, c, s * 6)
	end
end
function hairs.bun(p, c)
	hairs.cap(p, c)
	fringe(p, c)
	onHead(p, "Oval", 0, 0.62, 0.26, 0.4, 0.38, 0.4, c)
	onHead(p, "Oval", 0, 0.5, 0.22, 0.3, 0.1, 0.3, Color3.fromHex("#d9485a"), 0, -14)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.41, 0.04, 0.0, 0.07, 0.34, 0.14, c)
	end
end
function hairs.tail(p, c)
	hairs.cap(p, c)
	fringe(p, c)
	onHead(p, "Oval", 0, 0.34, 0.56, 0.24, 0.24, 0.24, Color3.fromHex("#2fa39b"))
	onHead(p, "Oval", 0, 0.12, 0.7, 0.3, 0.6, 0.3, c, 0, -20)
	onHead(p, "Oval", 0, -0.24, 0.76, 0.24, 0.56, 0.22, c, 0, 4)
end
function hairs.curly(p, c)
	hairs.cap(p, c)
	for i = 1, 16 do
		local v, a = 1 - i / 17, i * 2.4
		local r = math.sqrt(math.max(0, 1 - v * v))
		local x, y, z = 0.4 * r * math.cos(a), 0.2 + 0.4 * v, 0.12 + 0.44 * r * math.sin(a)
		if not (z < -0.05 and y < 0.42) then
			onHead(p, "Oval", x, y, z, 0.3, 0.3, 0.3, if i % 2 == 0 then c else c:Lerp(Color3.new(1, 1, 1), 0.06))
		end
	end
	onHead(p, "Oval", 0, 0.44, -0.24, 0.3, 0.26, 0.26, c)
	onHead(p, "Oval", -0.22, 0.38, -0.2, 0.26, 0.26, 0.26, c)
	onHead(p, "Oval", 0.22, 0.38, -0.2, 0.26, 0.26, 0.26, c)
end
function hairs.hijab(p, c)
	local deep = c:Lerp(Color3.new(0, 0, 0), 0.1)
	onHead(p, "Oval", 0, 0.08, 0.13, 1.0, 1.12, 1.04, c)
	onHead(p, "Oval", 0, 0.4, -0.12, 0.74, 0.34, 0.62, c, 0, 12)
	onHead(p, "Oval", 0, -0.48, 0.02, 0.72, 0.46, 0.82, deep)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.36, -0.06, -0.06, 0.2, 0.86, 0.62, c, s * 3)
	end
	onLimb(p, "UpperTorso", "Oval", 0, 0.4, -0.03, 0.72, 0.44, 1.08, c)
	onLimb(p, "UpperTorso", "Oval", 0.1, 0.22, -0.4, 0.3, 0.7, 0.26, deep, CFrame.Angles(0, 0, math.rad(-14)))
end
function hairs.ghutra(p, c)
	local black, deep = Color3.fromHex("#17171a"), c:Lerp(Color3.new(0, 0, 0), 0.05)
	onHead(p, "Oval", 0, 0.2, 0.1, 0.98, 0.9, 1.04, c)
	onHead(p, "Oval", 0, 0.36, -0.18, 0.72, 0.24, 0.6, c, 0, 14)
	onHead(p, "Tube", 0, 0.4, 0.08, 0.96, 0.07, 1.0, black, 0, 8)
	onHead(p, "Tube", 0, 0.48, 0.09, 0.93, 0.07, 0.97, black, 0, 8)
	onHead(p, "Oval", 0, -0.36, 0.42, 1.1, 1.2, 0.3, c, 0, 8)
	for _, s in { -1, 1 } do
		onHead(p, "Oval", s * 0.47, -0.26, 0.1, 0.17, 1.02, 0.72, c, s * 8)
		onHead(p, "Oval", s * 0.44, -0.62, -0.02, 0.36, 0.7, 0.42, deep, s * 24)
	end
end
function hairs.chef(p)
	local white = Color3.fromHex("#fdfdfb")
	onHead(p, "Tube", 0, 0.52, 0.06, 0.9, 0.34, 0.9, white)
	for i = 0, 6 do
		local a = i * math.pi * 2 / 7
		onHead(p, "Oval", 0.3 * math.cos(a), 0.84, 0.06 + 0.3 * math.sin(a), 0.5, 0.42, 0.5, if i % 2 == 0 then white else Color3.fromHex("#f1efea"))
	end
	onHead(p, "Oval", 0, 0.94, 0.06, 0.66, 0.4, 0.66, white)
end
function hairs.peak(p, c)
	-- a cap with a peak: pilots, guards, keepers
	onHead(p, "Oval", 0, 0.42, 0.08, 1.02, 0.42, 1.06, c)
	onHead(p, "Tube", 0, 0.34, 0.06, 0.92, 0.14, 0.94, c:Lerp(Color3.new(0, 0, 0), 0.25))
	onHead(p, "Oval", 0, 0.29, -0.42, 0.66, 0.06, 0.42, Color3.fromHex("#17171a"), 0, -14)
	onHead(p, "Oval", 0, 0.42, -0.425, 0.2, 0.1, 0.05, Color3.fromHex("#e0b04a"), 0, 0, M.Metal)
end
function hairs.helmet(p, c)
	onHead(p, "Oval", 0, 0.3, 0.06, 1.12, 0.96, 1.18, c)
	onHead(p, "Oval", 0, 0.24, 0.1, 1.34, 0.1, 1.52, c:Lerp(Color3.new(0, 0, 0), 0.12), 0, -4)
	onHead(p, "Oval", 0, 0.74, 0.06, 0.16, 0.24, 1.0, Color3.fromHex("#e9c04a"))
	onHead(p, "Oval", 0, 0.5, -0.48, 0.3, 0.36, 0.1, Color3.fromHex("#ffd75e"), 0, 14, M.Metal)
end

-- the body: one round shape for every part of the plain one
local function bodyOf(p: Pen, shirt: Color3, sleeve: Color3?, trousers: Color3, shorts: boolean, shoe: Color3, belt: boolean?)
	local man, skin = p.look.kind == "man", p.skin
	local deep, darker = shirt:Lerp(Color3.new(0, 0, 0), 0.1), trousers:Lerp(Color3.new(0, 0, 0), 0.12)
	local T, H = "UpperTorso", "LowerTorso"
	if man then
		onLimb(p, T, "Oval", 0, 0.1, 0, 0.98, 1.02, 0.94, shirt)
		onLimb(p, T, "Oval", 0, -0.28, 0, 0.84, 0.86, 0.86, shirt)
	else
		onLimb(p, T, "Oval", 0, 0.12, -0.01, 0.88, 0.9, 0.86, shirt)
		onLimb(p, T, "Oval", 0, -0.24, 0, 0.7, 0.92, 0.74, shirt)
	end
	onLimb(p, T, "Oval", 0, 0.45, 0.02, 0.46, 0.14, 0.56, deep)
	onLimb(p, H, "Oval", 0, 0, 0, if man then 0.84 else 0.88, 2.7, 0.86, trousers)
	if belt then
		onLimb(p, H, "Oval", 0, 0.72, 0, if man then 0.86 else 0.78, 0.55, if man then 0.88 else 0.8, Color3.fromHex("#2b2320"))
		onLimb(p, H, "Oval", 0, 0.72, if man then -0.44 else -0.4, 0.13, 0.36, 0.06, Color3.fromHex("#c9b27a"), nil, M.Metal)
	end
	for _, side in SIDES do
		local name: string, s: number = side[1], side[2]
		local arm = sleeve or skin
		local ax = -s * (if man then 0.2 else 0.24)
		onLimb(p, name .. "UpperArm", "Oval", ax - s * 0.1, 0.27, 0, if man then 0.76 else 0.64, 0.46, if man then 0.7 else 0.6, shirt)
		onLimb(p, name .. "UpperArm", "Tube", ax, -0.1, 0, if man then 0.56 else 0.48, 0.66, if man then 0.56 else 0.48, shirt)
		onLimb(p, name .. "UpperArm", "Tube", ax, -0.4, 0, if man then 0.6 else 0.52, 0.09, if man then 0.6 else 0.52, deep)
		onLimb(p, name .. "UpperArm", "Oval", ax, -0.5, 0, if man then 0.5 else 0.43, 0.42, if man then 0.5 else 0.43, arm)
		onLimb(p, name .. "LowerArm", "Oval", ax, 0.12, 0, if man then 0.5 else 0.43, 0.96, if man then 0.52 else 0.45, arm)
		onLimb(p, name .. "LowerArm", "Tube", ax, -0.18, 0, if man then 0.38 else 0.33, 0.66, if man then 0.38 else 0.33, arm)
		if sleeve then
			onLimb(p, name .. "LowerArm", "Tube", ax, -0.44, 0, if man then 0.44 else 0.39, 0.12, if man then 0.44 else 0.39, deep)
		end
		onLimb(p, name .. "Hand", "Oval", ax, -0.15, 0, 0.3, 1.7, 0.42, skin)
		onLimb(p, name .. "Hand", "Oval", ax, -1.0, -0.02, 0.24, 1.35, 0.36, skin)
		onLimb(p, name .. "Hand", "Oval", ax - s * 0.05, -0.35, -0.24, 0.15, 1.1, 0.16, skin, CFrame.Angles(math.rad(-20), 0, 0))
		local shin = if shorts then skin else trousers
		onLimb(p, name .. "UpperLeg", "Oval", 0, 0.1, 0, 0.78, 1.2, 0.82, trousers)
		onLimb(p, name .. "UpperLeg", "Tube", 0, -0.18, 0, 0.62, 0.7, 0.62, trousers)
		onLimb(p, name .. "UpperLeg", "Oval", 0, -0.52, 0, 0.56, 0.44, 0.58, shin)
		onLimb(p, name .. "LowerLeg", "Oval", 0, 0.14, 0.04, 0.55, 0.96, 0.62, shin)
		onLimb(p, name .. "LowerLeg", "Tube", 0, -0.14, 0, if shorts then 0.38 else 0.48, 0.74, if shorts then 0.38 else 0.48, shin)
		onLimb(p, name .. "LowerLeg", "Tube", 0, -0.42, 0, if shorts then 0.44 else 0.56, if shorts then 0.24 else 0.12, if shorts then 0.44 else 0.56, if shorts then Color3.fromHex("#f4f3ee") else darker)
		onLimb(p, name .. "Foot", "Oval", 0, 0.3, -0.1, 0.5, 1.7, 1.18, shoe)
		onLimb(p, name .. "Foot", "Oval", 0, -0.12, -0.28, 0.52, 1.0, 0.86, shoe)
		onLimb(p, name .. "Foot", "Block", 0, -0.42, -0.02, 0.44, 0.22, 0.96, if shoe.R + shoe.G + shoe.B > 1.5 then Color3.fromHex("#3a3c42") else Color3.fromHex("#efece4"))
	end
end

-- a robe, a long coat or a skirt: one smooth tube from the hips down. low: how far it goes, 1 = to the feet
local function robe(p: Pen, colour: Color3, low: number, seam: Color3?)
	local hips, leg = p.limb("LowerTorso"), p.limb("LeftUpperLeg")
	if not hips or not leg then
		return
	end
	local w, long = hips.Size.X * 0.91, leg.Size.Y * 1.98 * low
	local wide = if low > 0.8 then 1.1 else 1.04
	p.add(hips, "Oval", 0, -0.02, 0, w * wide, hips.Size.Y * 3.2, w * wide * 0.94, colour, nil, M.Fabric)
	p.add(hips, "Tube", 0, -0.04 - long / 2, 0, w * wide, long, w * wide * 0.94, colour, nil, M.Fabric)
	p.add(hips, "Tube", 0, 0.02 - long, 0, w * wide * 1.02, 0.07, w * wide * 0.96, colour:Lerp(Color3.new(0, 0, 0), 0.07), nil, M.Fabric)
	if seam then
		p.add(hips, "Block", 0, -0.04 - long / 2, -w * wide * 0.47, if low > 0.8 then 0.07 else 0.16, long * 0.98, 0.05, seam, nil, M.Fabric)
	end
end
-- an apron: three flat pieces of cloth around the front of the legs, and a bib with straps
local function apron(p: Pen, colour: Color3, bib: boolean)
	local hips, leg = p.limb("LowerTorso"), p.limb("LeftUpperLeg")
	if not hips or not leg then
		return
	end
	local w, long = hips.Size.X * 0.42, leg.Size.Y * 1.15
	for i = -1, 1 do
		local a = math.rad(-38 * i)
		p.add(hips, "Block", math.sin(-a) * w * 0.94, 0.04 - long / 2, -math.cos(a) * w * 0.98, w * 0.7, long, 0.05, colour, CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(-5), 0, 0), M.Fabric)
	end
	p.add(hips, "Oval", 0, 0.14, 0, w * 2.24, 0.34, w * 2.3, colour:Lerp(Color3.new(0, 0, 0), 0.12), nil, M.Fabric)
	p.add(hips, "Block", 0, -long * 0.42, -w * 1.06, w * 0.5, long * 0.24, 0.05, colour:Lerp(Color3.new(1, 1, 1), 0.1), CFrame.Angles(math.rad(-5), 0, 0), M.Fabric)
	if bib then
		local man = p.look.kind == "man"
		onLimb(p, "UpperTorso", "Oval", 0, -0.12, -0.2, if man then 0.6 else 0.52, 0.92, if man then 0.66 else 0.56, colour)
		for _, s in { -1, 1 } do
			onLimb(p, "UpperTorso", "Oval", s * 0.17, if man then 0.1 else 0.12, 0, 0.1, if man then 0.99 else 0.87, if man then 0.92 else 0.83, colour)
		end
	end
end

local works: { [string]: (p: Pen) -> () } = {}
local function c3(hex: string): Color3
	return Color3.fromHex(hex)
end
local DARKSHOE, LEATHER = "#1d1d20", "#5a3a26"
function works.plain(p)
	local look = p.look
	local shirt, pants = c3(look.shirt), c3(look.pants)
	if look.robe then
		bodyOf(p, shirt, shirt, shirt, false, c3(LEATHER))
		robe(p, shirt, 1, shirt:Lerp(Color3.new(1, 1, 1), 0.35))
	else
		local long = look.hair == "hijab" or pick({ 1, 2 }, look.shirt .. look.hairColour) == 1
		bodyOf(p, shirt, if long then shirt else nil, pants, look.kind == "child" and pick({ 1, 2 }, look.shirt) == 1, c3(pick({ "#f2f1ec", DARKSHOE, LEATHER, "#3f6fb5", "#c9473c" }, look.shirt .. look.pants)), true)
	end
end
function works.thobe(p)
	local white = c3("#fbfaf6")
	bodyOf(p, white, white, white, false, c3(LEATHER))
	if p.look.robe then
		robe(p, white, 1)
	end
	for i = 0, 3 do
		onLimb(p, "UpperTorso", "Oval", 0, 0.34 - 0.14 * i, -0.44 - (if i > 0 then 0.03 else 0), 0.035, 0.04, 0.06, c3("#c9cdd3"))
	end
end
function works.suit(p)
	local cloth = pick({ "#2c3445", "#3a3f4a", "#27303a", "#4a4038" }, p.look.shirt .. p.look.hairColour)
	bodyOf(p, c3(cloth), c3(cloth), c3(cloth), false, c3(DARKSHOE))
	onLimb(p, "UpperTorso", "Oval", 0, 0.16, -0.33, 0.3, 0.8, 0.36, c3("#f7f7f5"))
	onLimb(p, "UpperTorso", "Oval", 0, 0.1, -0.48, 0.085, 0.72, 0.09, c3(p.look.shirt))
	onLimb(p, "UpperTorso", "Oval", 0, 0.41, -0.42, 0.11, 0.1, 0.13, c3(p.look.shirt))
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.15, 0.16, -0.39, 0.12, 0.78, 0.2, shade(cloth, 1.2), CFrame.Angles(0, 0, math.rad(s * -14)))
	end
	onLimb(p, "UpperTorso", "Oval", 0, -0.32, -0.42, 0.04, 0.05, 0.06, c3("#14161b"))
end
function works.chef(p)
	local white = c3("#fdfdfb")
	bodyOf(p, white, white, c3("#3a3f4a"), false, c3(DARKSHOE))
	for i = 0, 3 do
		for _, s in { -1, 1 } do
			onLimb(p, "UpperTorso", "Oval", s * 0.12, 0.3 - 0.17 * i, -0.44 - 0.02 * math.min(i, 1), 0.045, 0.055, 0.07, c3("#3a3f4a"))
		end
	end
	onLimb(p, "UpperTorso", "Oval", 0, 0.44, 0, 0.52, 0.16, 0.66, c3("#c9473c"))
	apron(p, white, false)
end
function works.doctor(p)
	local white = c3("#fdfdfd")
	bodyOf(p, white, white, c3("#4d8f93"), false, c3("#f2f1ec"))
	onLimb(p, "UpperTorso", "Oval", 0, 0.2, -0.36, 0.28, 0.7, 0.3, c3("#4d8f93"))
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.14, 0.2, -0.4, 0.1, 0.72, 0.2, c3("#eceff1"), CFrame.Angles(0, 0, math.rad(s * -12)))
		onLimb(p, "UpperTorso", "Oval", s * 0.15, 0.22, -0.46, 0.035, 0.5, 0.06, c3("#22262c"), CFrame.Angles(0, 0, math.rad(s * -8)))
	end
	robe(p, white, 0.52, c3("#4d8f93"))
	onLimb(p, "UpperTorso", "Oval", 0.1, -0.08, -0.48, 0.1, 0.1, 0.08, c3("#c9cdd3"), nil, M.Metal)
	onLimb(p, "UpperTorso", "Block", -0.24, 0.12, -0.43, 0.16, 0.13, 0.04, c3("#2fa39b"))
end
function works.fire(p)
	local suit, band = c3("#cf9a3a"), c3("#eef0c4")
	bodyOf(p, suit, suit, suit, false, c3(DARKSHOE))
	onLimb(p, "UpperTorso", "Oval", 0, -0.14, 0, 1.0, 0.16, 0.99, band)
	for _, side in SIDES do
		onLimb(p, side[1] .. "UpperArm", "Tube", 0, -0.2, 0, 0.62, 0.14, 0.62, band)
		onLimb(p, side[1] .. "LowerLeg", "Tube", 0, -0.18, 0, 0.6, 0.14, 0.6, band)
	end
	hairs.helmet(p, c3("#c9362f"))
end
function works.apron(p)
	works.plain(p)
	local c = c3(pick({ "#2f5f57", "#7a3f34", "#33415c", "#5f4a7a", "#3d3a38" }, p.look.shirt .. p.look.hairColour))
	apron(p, c, true)
end
function works.guard(p)
	local shirt, pants = c3(p.look.shirt), c3("#2b3242")
	bodyOf(p, shirt, nil, pants, false, c3(DARKSHOE), true)
	onLimb(p, "UpperTorso", "Oval", -0.2, 0.16, -0.42, 0.12, 0.17, 0.06, c3("#e0b04a"), nil, M.Metal)
	onLimb(p, "UpperTorso", "Block", 0.2, 0.17, -0.43, 0.2, 0.07, 0.04, c3("#f4f3ee"))
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.36, 0.45, 0, 0.26, 0.06, 0.3, pants)
	end
	hairs.peak(p, pants)
end
function works.pilot(p)
	bodyOf(p, c3("#f7f8fa"), nil, c3("#26304a"), false, c3(DARKSHOE), true)
	onLimb(p, "UpperTorso", "Oval", 0, 0.08, -0.47, 0.085, 0.74, 0.09, c3("#26304a"))
	onLimb(p, "UpperTorso", "Oval", -0.21, 0.2, -0.42, 0.2, 0.06, 0.05, c3("#e0b04a"), nil, M.Metal)
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.36, 0.45, 0, 0.28, 0.07, 0.32, c3("#26304a"))
		onLimb(p, "UpperTorso", "Block", s * 0.38, 0.475, 0, 0.03, 0.04, 0.3, c3("#e0b04a"))
	end
	hairs.peak(p, c3("#26304a"))
end
function works.overall(p)
	local blue = c3(pick({ "#3f5f8f", "#4a5b45", "#7a5238" }, p.look.shirt))
	bodyOf(p, c3(p.look.shirt), nil, blue, false, c3(LEATHER))
	onLimb(p, "UpperTorso", "Oval", 0, -0.2, 0, 0.88, 0.9, 0.93, blue)
	onLimb(p, "UpperTorso", "Oval", 0, 0.02, -0.26, 0.52, 0.62, 0.48, blue)
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.2, 0.1, 0, 0.12, 0.98, 0.91, blue)
		onLimb(p, "UpperTorso", "Oval", s * 0.2, 0.1, -0.5, 0.05, 0.06, 0.05, c3("#e0b04a"), nil, M.Metal)
	end
	onLimb(p, "UpperTorso", "Oval", 0, -0.06, -0.49, 0.26, 0.2, 0.06, blue:Lerp(Color3.new(0, 0, 0), 0.15))
end
function works.sport(p)
	local shirt = c3(p.look.shirt)
	bodyOf(p, shirt, nil, c3(pick({ "#ffffff", "#26304a", "#1f2125" }, p.look.shirt)), true, c3(pick({ "#ff7a2f", "#f2f1ec", "#2fa39b" }, p.look.hairColour)))
	for _, s in { -1, 1 } do
		onLimb(p, "UpperTorso", "Oval", s * 0.4, -0.05, 0, 0.12, 0.86, 0.34, c3("#f7f8fa"))
	end
	onLimb(p, "UpperTorso", "Oval", 0, 0.08, -0.45, 0.4, 0.1, 0.08, c3("#f7f8fa"))
end

-- Dress a plain fifteen-part body. Returns the folder with everything that was added.
function Folk.dress(model: Model, look: Look): Folder?
	local head = model:FindFirstChild("Head")
	if not head or not head:IsA("BasePart") then
		return nil
	end
	local folder = Instance.new("Folder")
	folder.Name = "Dressed"
	local pen: Pen = {
		add = maker(folder),
		look = look,
		limb = function(name)
			local part = model:FindFirstChild(name)
			return if part and part:IsA("BasePart") then part else nil
		end,
		u = head.Size.Y,
		head = head,
		skin = Color3.fromHex(look.skin),
	}
	local hat = look.outfit
	face(pen)
	works[look.outfit](pen)
	if hat == "thobe" then
		hairs.ghutra(pen, c3("#f6f3ee"))
	elseif hat == "chef" then
		hairs.cap(pen, c3(look.hairColour))
		hairs.chef(pen, c3("#ffffff"))
	elseif look.hair == "hijab" then
		hairs.hijab(pen, c3(look.hairColour))
	elseif hat == "guard" or hat == "pilot" or hat == "fire" then
		-- under a cap: only the hair that sticks out
		onHead(pen, "Oval", 0, -0.02, 0.34, 0.74, 0.5, 0.34, c3(look.hairColour))
		for _, s in { -1, 1 } do
			onHead(pen, "Oval", s * 0.4, 0.06, 0.04, 0.09, 0.32, 0.26, c3(look.hairColour))
		end
	else
		(hairs[look.hair] or hairs.short)(pen, c3(look.hairColour))
	end
	-- the plain body stays, but nobody sees it
	for _, part in model:GetChildren() do
		if part:IsA("BasePart") and part.Name ~= "HumanoidRootPart" then
			part.Transparency = 1
			for _, thing in part:GetChildren() do
				if thing:IsA("Decal") then
					thing.Transparency = 1
				end
			end
		end
	end
	folder.Parent = model
	return folder
end

function Folk.undress(model: Model)
	local folder = model:FindFirstChild("Dressed")
	if folder then
		folder:Destroy()
	end
	for _, part in model:GetChildren() do
		if part:IsA("BasePart") and part.Name ~= "HumanoidRootPart" then
			part.Transparency = 0
			for _, thing in part:GetChildren() do
				if thing:IsA("Decal") then
					thing.Transparency = 0
				end
			end
		end
	end
end

return Folk
