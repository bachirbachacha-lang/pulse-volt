--!strict
-- DREAM CITY: food, drinks, flowers and toys that you can hold. Each one is built from a few simple parts.
-- The hand holds the point 0,0,0. Y is up and -Z is away from the player.
local Debris = game:GetService("Debris")
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("DreamCity").Config)
local Kit = require(script.Parent.Kit)
local Looks = require(script.Parent.Looks)

local Items = {}

type Bit = { any } -- shape, x, y, z, width, height, depth, colour, extra { mat, see, rx, ry, rz }
type Item = { kind: string, bits: { Bit }, note: string? }

local function box(x: number, y: number, z: number, w: number, h: number, d: number, colour: string, extra: { [string]: any }?): Bit
	return { "box", x, y, z, w, h, d, colour, extra or {} }
end
local function can(x: number, y: number, z: number, wide: number, tall: number, colour: string, extra: { [string]: any }?): Bit
	return { "can", x, y, z, wide, tall, wide, colour, extra or {} }
end
local function ball(x: number, y: number, z: number, w: number, colour: string, h: number?, d: number?, extra: { [string]: any }?): Bit
	return { "ball", x, y, z, w, h or w, d or w, colour, extra or {} }
end
local GLASS = { mat = Enum.Material.Glass, see = 0.6 }
local LEAF = "#4f9a4a"

local function join(...: { Bit }): { Bit }
	local all = {}
	for _, list in { ... } do
		for _, bit in list do
			table.insert(all, bit)
		end
	end
	return all
end

-- Shapes used by more than one thing ---------------------------------------------------
local function mug(drink: string, shell: string): { Bit }
	return { can(0, 0.12, -0.5, 0.62, 0.6, shell), can(0, 0.41, -0.5, 0.5, 0.06, drink), box(0, 0.12, -0.12, 0.1, 0.34, 0.2, shell) }
end
local function paperCup(shell: string, band: string, lid: string): { Bit }
	return { can(0, 0.15, -0.42, 0.5, 0.8, shell), can(0, 0.12, -0.42, 0.53, 0.34, band), can(0, 0.59, -0.42, 0.56, 0.1, lid) }
end
local function glass(drink: string, straw: string?): { Bit }
	local bits = { can(0, 0.15, -0.42, 0.48, 0.8, "#eef7fb", GLASS), can(0, 0.08, -0.42, 0.4, 0.62, drink) }
	if straw then
		table.insert(bits, box(0.08, 0.5, -0.42, 0.06, 0.8, 0.06, straw, { rz = -10 }))
	end
	return bits
end
local function shake(drink: string): { Bit }
	return join(glass(drink, "#ff5e7a"), { ball(0, 0.6, -0.42, 0.44, "#fffaf0", 0.34), ball(0, 0.8, -0.42, 0.14, "#d8432b") })
end
local function cone(...: string): { Bit }
	local bits = { can(0, 0.12, -0.4, 0.2, 0.26, "#d9a566"), can(0, 0.34, -0.4, 0.34, 0.2, "#d9a566"), can(0, 0.5, -0.4, 0.46, 0.14, "#c98f4e") }
	for i, scoop in { ... } do
		table.insert(bits, ball(0, 0.42 + 0.3 * i, -0.4, 0.58 - 0.05 * i, scoop))
	end
	return bits
end
local function tub(scoop: string): { Bit }
	return { can(0, 0.05, -0.45, 0.62, 0.4, "#ffffff"), can(0, 0.05, -0.45, 0.64, 0.14, "#7fc8d8"), ball(-0.1, 0.32, -0.45, 0.42, scoop), ball(0.12, 0.34, -0.42, 0.4, scoop), box(0.2, 0.55, -0.35, 0.06, 0.4, 0.12, "#f4c542", { rz = -20 }) }
end
local function fruit(colour: string, size: number?): { Bit }
	local s = size or 0.62
	return { ball(0, 0.2, -0.42, s, colour), box(0, 0.2 + s / 2 + 0.05, -0.42, 0.05, 0.16, 0.05, "#6b4a2f"), box(0.1, 0.24 + s / 2, -0.42, 0.2, 0.03, 0.12, LEAF, { rz = 20 }) }
end
local function plate(...: Bit): { Bit }
	return join({ can(0, -0.02, -0.72, 1.25, 0.08, "#fafafa"), can(0, 0.03, -0.72, 0.95, 0.04, "#eceff2") }, { ... })
end
local function bowl(colour: string, ...: Bit): { Bit }
	return join({ can(0, 0.05, -0.6, 0.95, 0.34, "#fafafa"), can(0, 0.21, -0.6, 0.86, 0.06, colour) }, { ... })
end
local function cakeSlice(sponge: string, cream: string): { Bit }
	return plate(box(0, 0.24, -0.72, 0.42, 0.4, 0.72, sponge), box(0, 0.25, -0.72, 0.44, 0.08, 0.74, cream), box(0, 0.47, -0.72, 0.44, 0.08, 0.74, cream), ball(0, 0.58, -0.55, 0.16, "#d8432b"))
end
local function pizza(...: string): { Bit }
	local bits = { can(0, 0.02, -0.75, 1.3, 0.08, "#d9a05a"), can(0, 0.07, -0.75, 1.12, 0.05, "#f3cf6b") }
	for i, colour in { ... } do
		local a = i * 2.1
		table.insert(bits, can(math.cos(a) * 0.32, 0.1, -0.75 + math.sin(a) * 0.32, 0.22, 0.04, colour))
	end
	return bits
end
local function bar(wrap: string, stripe: string): { Bit }
	return { box(0, 0.1, -0.45, 0.42, 0.14, 0.95, wrap), box(0, 0.11, -0.45, 0.43, 0.15, 0.3, stripe) }
end
local function flower(petal: string, x: number, z: number, tall: number, heart: string?): { Bit }
	local bits = { box(x, tall / 2 - 0.35, z, 0.06, tall, 0.06, LEAF), ball(x, tall - 0.33, z, 0.2, heart or "#ffd75e") }
	for i = 0, 5 do
		local a = i * math.pi / 3
		table.insert(bits, ball(x + math.cos(a) * 0.17, tall - 0.35, z + math.sin(a) * 0.17, 0.22, petal, 0.12))
	end
	return bits
end
local function rose(colour: string, x: number, z: number, tall: number): { Bit }
	return { box(x, tall / 2 - 0.35, z, 0.05, tall, 0.05, LEAF), ball(x, tall - 0.3, z, 0.34, colour), ball(x, tall - 0.18, z, 0.2, colour), box(x + 0.1, tall * 0.4, z, 0.2, 0.03, 0.12, LEAF, { rz = 25 }) }
end
local function bouquet(list: { { Bit } }): { Bit }
	local bits = { can(0, -0.15, -0.35, 0.3, 0.55, "#f6e9d6"), can(0, 0.1, -0.35, 0.5, 0.2, "#f6e9d6"), can(0, -0.08, -0.35, 0.34, 0.1, "#e57f9e") }
	for _, one in list do
		bits = join(bits, one)
	end
	return bits
end
local function book(cover: string, line: string): { Bit }
	return { box(0, 0.15, -0.55, 0.9, 1.15, 0.05, cover), box(0, 0.15, -0.46, 0.84, 1.08, 0.12, "#fbf7ec"), box(0, 0.15, -0.38, 0.9, 1.15, 0.05, cover), box(0, 0.42, -0.35, 0.62, 0.12, 0.02, line) }
end

-- Everything you can get in the city -------------------------------------------------------
local list: { [string]: Item } = {
	-- drinks
	["Coffee"] = { kind = "drink", bits = mug("#5b3a24", "#ffffff") },
	["Hot chocolate"] = { kind = "drink", bits = join(mug("#7a4a2c", "#d8574a"), { ball(0.08, 0.46, -0.5, 0.16, "#fffaf0"), ball(-0.08, 0.46, -0.45, 0.14, "#fffaf0") }) },
	["Green tea"] = { kind = "drink", bits = mug("#a9c46a", "#e9efe2") },
	["Latte"] = { kind = "drink", bits = mug("#c79a6d", "#7fa39a") },
	["Cappuccino"] = { kind = "drink", bits = join(mug("#a9744a", "#ffffff"), { can(0, 0.44, -0.5, 0.3, 0.04, "#fff6e6") }) },
	["Cloud latte"] = { kind = "drink", bits = join(paperCup("#ffffff", "#3f7fc4", "#3f7fc4"), { ball(0, 0.7, -0.42, 0.36, "#ffffff", 0.24) }) },
	["Arabic coffee"] = { kind = "drink", bits = { can(0, 0.08, -0.35, 0.36, 0.36, "#fdfdfb"), can(0, 0.1, -0.35, 0.38, 0.08, "#c9a35a"), can(0, 0.25, -0.35, 0.28, 0.04, "#b98a4a") } },
	["Mint tea"] = { kind = "drink", bits = join(glass("#c98a3a"), { box(0, 0.58, -0.42, 0.2, 0.2, 0.05, LEAF, { rz = 25 }) }) },
	["Orange juice"] = { kind = "drink", bits = glass("#ff9f2f", "#ffffff") },
	["Mango juice"] = { kind = "drink", bits = glass("#ffb52e", "#4fae5b") },
	["Berry smoothie"] = { kind = "drink", bits = glass("#b5447d", "#ffffff") },
	["Fruit juice"] = { kind = "drink", bits = glass("#e8564c", "#ffd75e") },
	["Lemonade"] = { kind = "drink", bits = join(glass("#f7ec8d", "#ff5e7a"), { can(0.2, 0.52, -0.42, 0.26, 0.05, "#ffe14d", { rx = 90 }) }) },
	["Iced tea"] = { kind = "drink", bits = join(glass("#b5672f", "#ffffff"), { box(0.05, 0.36, -0.42, 0.16, 0.16, 0.16, "#eaf7ff", { mat = Enum.Material.Glass, see = 0.35, ry = 20 }) }) },
	["Slush"] = { kind = "drink", bits = glass("#39b9e6", "#ff5e7a") },
	["Water"] = { kind = "drink", bits = { can(0, 0.1, -0.4, 0.4, 0.8, "#bfe6fb", { mat = Enum.Material.Glass, see = 0.45 }), can(0, 0.12, -0.4, 0.42, 0.26, "#3f8fd6"), can(0, 0.57, -0.4, 0.2, 0.14, "#ffffff") } },
	["Milk"] = { kind = "drink", bits = { box(0, 0.12, -0.42, 0.44, 0.72, 0.44, "#ffffff"), box(0, 0.05, -0.42, 0.46, 0.2, 0.46, "#4c8fd9"), box(0, 0.55, -0.42, 0.44, 0.16, 0.1, "#ffffff") } },
	["Juice box"] = { kind = "drink", bits = { box(0, 0.08, -0.4, 0.4, 0.6, 0.28, "#ff9f2f"), box(0, 0.08, -0.4, 0.41, 0.2, 0.29, "#4fae5b"), box(0.1, 0.48, -0.4, 0.05, 0.3, 0.05, "#ffffff", { rz = -15 }) } },
	["Mango shake"] = { kind = "drink", bits = shake("#ffc04a") },
	["Strawberry shake"] = { kind = "drink", bits = shake("#ff9fb5") },
	-- fruit and vegetables
	["Apple"] = { kind = "food", bits = fruit("#d8362f") },
	["Green apple"] = { kind = "food", bits = fruit("#8cc63f") },
	["Orange"] = { kind = "food", bits = fruit("#ff9427") },
	["Plum"] = { kind = "food", bits = fruit("#6a2f6f", 0.48) },
	["Tomato"] = { kind = "food", bits = fruit("#e0402f", 0.5) },
	["Banana"] = { kind = "food", bits = { box(0, 0.02, -0.4, 0.22, 0.42, 0.22, "#ffd93b", { rx = -20 }), box(0, 0.36, -0.53, 0.22, 0.42, 0.22, "#ffd93b", { rx = 15 }), box(0, 0.6, -0.47, 0.1, 0.16, 0.1, "#7a5a2f") } },
	["Grapes"] = { kind = "food", bits = { ball(0, 0.35, -0.4, 0.24, "#6f3f9e"), ball(0.15, 0.25, -0.4, 0.24, "#7d49ad"), ball(-0.15, 0.25, -0.4, 0.24, "#6f3f9e"), ball(0, 0.18, -0.28, 0.24, "#7d49ad"), ball(0, 0.16, -0.52, 0.24, "#6f3f9e"), ball(0.08, 0.02, -0.4, 0.22, "#7d49ad"), ball(-0.06, -0.1, -0.4, 0.2, "#6f3f9e"), box(0, 0.55, -0.4, 0.05, 0.2, 0.05, "#6b4a2f") } },
	["Watermelon"] = { kind = "food", bits = { box(0, 0.05, -0.55, 1, 0.14, 0.22, "#3f8f3f"), box(0, 0.15, -0.55, 0.9, 0.1, 0.22, "#f3f7e6"), box(0, 0.32, -0.55, 0.74, 0.26, 0.21, "#f0524f"), box(0, 0.52, -0.55, 0.4, 0.2, 0.2, "#f0524f") } },
	["Carrot"] = { kind = "food", bits = { can(0, 0.05, -0.42, 0.14, 0.3, "#f08a2c"), can(0, 0.3, -0.42, 0.24, 0.3, "#f08a2c"), box(0, 0.58, -0.42, 0.06, 0.34, 0.2, LEAF), box(0, 0.58, -0.42, 0.2, 0.3, 0.06, LEAF) } },
	["Corn"] = { kind = "food", bits = { can(0, 0.25, -0.42, 0.28, 0.8, "#ffd23f"), box(0.12, 0, -0.42, 0.08, 0.6, 0.24, LEAF, { rz = 10 }), box(-0.12, 0, -0.42, 0.08, 0.6, 0.24, LEAF, { rz = -10 }) } },
	["Grilled corn"] = { kind = "food", bits = { can(0, 0.3, -0.42, 0.28, 0.75, "#f0b32f"), can(0, 0.38, -0.42, 0.29, 0.06, "#8a5a24"), can(0, 0.2, -0.42, 0.29, 0.06, "#8a5a24"), can(0, -0.2, -0.42, 0.07, 0.4, "#d9b98a") } },
	["Fruit cup"] = { kind = "food", bits = { can(0, 0.08, -0.45, 0.56, 0.5, "#eef7fb", GLASS), ball(-0.1, 0.25, -0.45, 0.24, "#ff9427"), ball(0.12, 0.27, -0.42, 0.24, "#e0402f"), ball(0, 0.36, -0.5, 0.24, "#8cc63f"), ball(0, 0.08, -0.45, 0.36, "#ffd93b") } },
	["Olives"] = { kind = "food", bits = bowl("#e9efe2", ball(-0.16, 0.28, -0.6, 0.22, "#5e7a34"), ball(0.14, 0.28, -0.66, 0.22, "#5e7a34"), ball(0, 0.28, -0.45, 0.22, "#6f8d40"), ball(0.04, 0.38, -0.6, 0.22, "#6f8d40")) },
	["Dates"] = { kind = "food", bits = bowl("#6b4329", ball(-0.18, 0.28, -0.6, 0.2, "#5a3420", 0.18, 0.34), ball(0.12, 0.3, -0.62, 0.2, "#6b3f26", 0.18, 0.34), ball(0, 0.36, -0.55, 0.2, "#5a3420", 0.18, 0.34)) },
	-- from the oven
	["Bread"] = { kind = "food", bits = { ball(0, 0.14, -0.62, 0.62, "#c98f4e", 0.5, 1.1), box(0, 0.38, -0.8, 0.36, 0.04, 0.06, "#8f5f2c"), box(0, 0.4, -0.6, 0.36, 0.04, 0.06, "#8f5f2c"), box(0, 0.38, -0.4, 0.36, 0.04, 0.06, "#8f5f2c") } },
	["Baguette"] = { kind = "food", bits = { ball(0, 0.1, -0.7, 0.34, "#d29a52", 0.32, 2), box(0, 0.25, -1, 0.2, 0.03, 0.05, "#8f5f2c"), box(0, 0.26, -0.7, 0.2, 0.03, 0.05, "#8f5f2c"), box(0, 0.25, -0.4, 0.2, 0.03, 0.05, "#8f5f2c") } },
	["Garlic bread"] = { kind = "food", bits = { ball(0, 0.1, -0.6, 0.4, "#d29a52", 0.28, 1.2), box(0, 0.23, -0.6, 0.28, 0.05, 0.9, "#f6df8a"), box(0.05, 0.27, -0.75, 0.06, 0.02, 0.06, LEAF), box(-0.06, 0.27, -0.45, 0.06, 0.02, 0.06, LEAF) } },
	["Croissant"] = { kind = "food", bits = { ball(0, 0.15, -0.5, 0.42, "#d3954a", 0.4), ball(-0.28, 0.12, -0.42, 0.36, "#c98740", 0.32), ball(0.28, 0.12, -0.42, 0.36, "#c98740", 0.32), ball(-0.5, 0.1, -0.28, 0.24, "#b97732", 0.2), ball(0.5, 0.1, -0.28, 0.24, "#b97732", 0.2) } },
	["Cinnamon roll"] = { kind = "food", bits = { can(0, 0.08, -0.45, 0.66, 0.26, "#d8a05c"), can(0, 0.2, -0.45, 0.5, 0.06, "#8a5229"), can(0, 0.22, -0.45, 0.32, 0.06, "#fbf3e2") } },
	["Muffin"] = { kind = "food", bits = join({ can(0, 0, -0.42, 0.44, 0.32, "#8a5a34") }, { ball(0, 0.22, -0.42, 0.58, "#a86b3a", 0.4), ball(0.12, 0.36, -0.42, 0.1, "#4a2c18"), ball(-0.1, 0.38, -0.36, 0.1, "#4a2c18") }) },
	["Cupcake"] = { kind = "food", bits = { can(0, 0, -0.42, 0.44, 0.32, "#e57f9e"), ball(0, 0.22, -0.42, 0.52, "#fff1f5", 0.34), ball(0, 0.36, -0.42, 0.36, "#ffd1de", 0.28), ball(0, 0.52, -0.42, 0.14, "#d8432b") } },
	["Donut"] = { kind = "food", bits = { can(0, 0.12, -0.48, 0.7, 0.22, "#d29a52"), can(0, 0.22, -0.48, 0.66, 0.08, "#ff8fb0"), can(0, 0.235, -0.48, 0.2, 0.08, "#8f5f2c"), box(0.2, 0.28, -0.48, 0.1, 0.03, 0.04, "#ffffff", { ry = 30 }), box(-0.18, 0.28, -0.38, 0.1, 0.03, 0.04, "#ffd75e", { ry = -40 }), box(-0.05, 0.28, -0.68, 0.1, 0.03, 0.04, "#5ed0ff", { ry = 80 }) } },
	["Cookie"] = { kind = "food", bits = { can(0, 0.1, -0.42, 0.62, 0.12, "#c98f4e"), ball(0.12, 0.17, -0.42, 0.1, "#4a2c18"), ball(-0.12, 0.17, -0.36, 0.1, "#4a2c18"), ball(0, 0.17, -0.55, 0.1, "#4a2c18"), ball(0.02, 0.17, -0.3, 0.09, "#4a2c18") } },
	["Birthday cake"] = { kind = "food", bits = join(cakeSlice("#f3d08a", "#ffd1de"), { can(0, 0.68, -0.8, 0.06, 0.3, "#5ed0ff"), ball(0, 0.87, -0.8, 0.09, "#ffb52e", 0.14, 0.09, { mat = Enum.Material.Neon }) }) },
	["Cake"] = { kind = "food", bits = cakeSlice("#6b4129", "#fff6e6") },
	["Party cake"] = { kind = "food", bits = cakeSlice("#f3d08a", "#ffffff") },
	["Pizza"] = { kind = "food", bits = pizza("#d8432b", "#d8432b", "#d8432b") },
	["Pizza Margherita"] = { kind = "food", bits = pizza("#d8432b", LEAF, "#fffaf0", "#d8432b", LEAF) },
	["Veggie pizza"] = { kind = "food", bits = pizza(LEAF, "#7a3f8f", "#ffb52e", LEAF, "#d8432b") },
	["Mini pizza"] = { kind = "food", bits = { can(0, 0.05, -0.5, 0.8, 0.09, "#d9a05a"), can(0, 0.1, -0.5, 0.66, 0.05, "#f3cf6b"), can(0.12, 0.13, -0.5, 0.18, 0.04, "#d8432b"), can(-0.14, 0.13, -0.42, 0.18, 0.04, "#d8432b") } },
	["Calzone"] = { kind = "food", bits = plate(ball(0, 0.16, -0.72, 1, "#d9a05a", 0.36, 0.56), box(0, 0.33, -0.72, 0.4, 0.03, 0.06, "#8f5f2c")) },
	-- meals
	["Burger"] = { kind = "food", bits = { can(0, -0.02, -0.5, 0.72, 0.14, "#d29a52"), can(0, 0.09, -0.5, 0.76, 0.1, "#6b3d22"), can(0, 0.15, -0.5, 0.8, 0.04, "#ffc93b"), can(0, 0.19, -0.5, 0.82, 0.05, "#6fbf4a"), ball(0, 0.25, -0.5, 0.74, "#d29a52", 0.42) } },
	["Hot dog"] = { kind = "food", bits = { ball(0, 0.08, -0.55, 0.4, "#d8a05c", 0.32, 1.1), ball(0, 0.2, -0.55, 0.2, "#b5482f", 0.2, 1.2), box(0, 0.31, -0.55, 0.05, 0.03, 0.9, "#ffd23f") } },
	["Kebab"] = { kind = "food", bits = { box(0, 0.15, -0.55, 0.05, 0.05, 1.5, "#d9b98a"), ball(0, 0.15, -0.35, 0.28, "#7a4326"), ball(0, 0.15, -0.6, 0.28, "#d8432b"), ball(0, 0.15, -0.85, 0.28, "#7a4326"), ball(0, 0.15, -1.1, 0.26, LEAF) } },
	["Fries"] = { kind = "food", bits = { box(0, 0, -0.42, 0.46, 0.5, 0.26, "#d8362f"), box(-0.14, 0.32, -0.42, 0.08, 0.42, 0.08, "#ffd23f", { rz = 8 }), box(-0.03, 0.36, -0.46, 0.08, 0.46, 0.08, "#f6c431"), box(0.08, 0.34, -0.38, 0.08, 0.42, 0.08, "#ffd23f"), box(0.16, 0.3, -0.44, 0.08, 0.38, 0.08, "#f6c431", { rz = -8 }) } },
	["Nachos"] = { kind = "food", bits = bowl("#ffc93b", box(0.15, 0.3, -0.6, 0.3, 0.05, 0.3, "#f0b32f", { rx = 25, ry = 20 }), box(-0.16, 0.3, -0.55, 0.3, 0.05, 0.3, "#f0b32f", { rx = -20, ry = 60 }), box(0, 0.36, -0.7, 0.3, 0.05, 0.3, "#f0b32f", { rx = 40 })) },
	["Popcorn"] = { kind = "food", bits = { box(0, 0, -0.45, 0.5, 0.6, 0.5, "#ffffff"), box(-0.13, 0, -0.45, 0.1, 0.61, 0.51, "#d8362f"), box(0.13, 0, -0.45, 0.1, 0.61, 0.51, "#d8362f"), ball(-0.12, 0.36, -0.5, 0.24, "#fff6d6"), ball(0.1, 0.38, -0.4, 0.24, "#fff0bf"), ball(0, 0.46, -0.5, 0.24, "#fff6d6"), ball(0.14, 0.36, -0.55, 0.2, "#fff0bf") } },
	["Pasta"] = { kind = "food", bits = bowl("#f0cf7d", ball(0, 0.26, -0.6, 0.6, "#f0cf7d", 0.24), ball(0, 0.36, -0.6, 0.32, "#c9402f", 0.18), box(0.1, 0.44, -0.6, 0.1, 0.02, 0.08, LEAF)) },
	["Salad bowl"] = { kind = "food", bits = bowl("#6fbf4a", ball(-0.18, 0.27, -0.6, 0.3, "#7fce58", 0.2), ball(0.16, 0.28, -0.68, 0.3, "#5fae3f", 0.2), ball(0.1, 0.32, -0.46, 0.18, "#e0402f"), ball(-0.1, 0.32, -0.76, 0.18, "#e0402f")) },
	["Cereal"] = { kind = "food", bits = bowl("#ffffff", can(0.1, 0.25, -0.6, 0.14, 0.05, "#e0a53f"), can(-0.14, 0.25, -0.52, 0.14, 0.05, "#d8574a"), can(-0.05, 0.25, -0.74, 0.14, 0.05, "#e0a53f"), can(0.2, 0.25, -0.76, 0.14, 0.05, "#6fbf4a")) },
	["Soup"] = { kind = "food", bits = bowl("#e08a3a", ball(0.1, 0.25, -0.6, 0.12, LEAF, 0.05), ball(-0.12, 0.25, -0.66, 0.12, LEAF, 0.05)) },
	["Pancakes"] = { kind = "food", bits = plate(can(0, 0.1, -0.72, 0.8, 0.12, "#d8a05c"), can(0.03, 0.22, -0.72, 0.78, 0.12, "#cf944c"), can(0, 0.34, -0.72, 0.78, 0.12, "#d8a05c"), box(0, 0.43, -0.72, 0.2, 0.08, 0.2, "#ffe98a")) },
	["Omelette"] = { kind = "food", bits = plate(ball(0, 0.12, -0.72, 0.9, "#ffd75e", 0.22, 0.56), box(0.1, 0.24, -0.72, 0.1, 0.02, 0.1, LEAF), box(-0.16, 0.24, -0.66, 0.1, 0.02, 0.1, "#d8432b")) },
	["Fresh fish"] = { kind = "food", bits = plate(ball(-0.06, 0.14, -0.72, 0.8, "#8fb3c9", 0.22, 0.36), box(0.42, 0.14, -0.72, 0.2, 0.06, 0.34, "#7ba0b8", { ry = 45 }), ball(-0.34, 0.2, -0.62, 0.07, "#1b1b1d")) },
	["Cheese"] = { kind = "food", bits = { box(0, 0.12, -0.5, 0.5, 0.36, 0.7, "#ffcf4a"), ball(0.24, 0.18, -0.6, 0.12, "#e8b230"), ball(0.24, 0.05, -0.36, 0.1, "#e8b230"), ball(0, 0.3, -0.5, 0.12, "#e8b230", 0.05) } },
	["Yogurt"] = { kind = "food", bits = { can(0, 0.05, -0.42, 0.44, 0.46, "#ffffff"), can(0, 0.05, -0.42, 0.46, 0.2, "#ff9fb5"), can(0, 0.3, -0.42, 0.48, 0.05, "#dfe5ea") } },
	-- ice cream and sweets
	["Strawberry cone"] = { kind = "food", bits = cone("#ff9fb5", "#ffd1de") },
	["Vanilla cone"] = { kind = "food", bits = cone("#fff3cf", "#fffaf0") },
	["Chocolate cone"] = { kind = "food", bits = cone("#6b4129", "#8a5a34") },
	["Mint cone"] = { kind = "food", bits = cone("#a8e6cf", "#c9f3e1") },
	["Ice cream"] = { kind = "food", bits = cone("#fff3cf", "#ff9fb5") },
	["Lemon ice"] = { kind = "food", bits = tub("#fff27a") },
	["Mango ice cream"] = { kind = "food", bits = tub("#ffb52e") },
	["Strawberry ice cream"] = { kind = "food", bits = tub("#ff9fb5") },
	["Chocolate"] = { kind = "food", bits = bar("#5a3420", "#ffd75e") },
	["Snack bar"] = { kind = "food", bits = bar("#4fae5b", "#ffffff") },
	["Snack"] = { kind = "food", bits = { box(0, 0.15, -0.42, 0.6, 0.8, 0.2, "#ff7a2f"), box(0, 0.2, -0.42, 0.61, 0.24, 0.21, "#ffe14d") } },
	["Candy"] = { kind = "food", bits = { ball(0, 0.4, -0.42, 0.46, "#ff5e9a"), can(0, 0.4, -0.42, 0.47, 0.08, "#ffffff"), box(0, 0, -0.42, 0.05, 0.6, 0.05, "#ffffff") } },
	-- flowers and presents
	["Flowers"] = { kind = "flower", bits = bouquet({ flower("#ff8fb0", 0, -0.35, 0.95), flower("#ffffff", -0.2, -0.3, 0.8), flower("#ffd75e", 0.2, -0.4, 0.82, "#c96f2f") }) },
	["Rose bouquet"] = { kind = "flower", bits = bouquet({ rose("#d3303f", 0, -0.35, 0.95), rose("#e0485a", -0.2, -0.28, 0.82), rose("#c12636", 0.2, -0.38, 0.84), rose("#d3303f", 0, -0.52, 0.8) }) },
	["Rose"] = { kind = "flower", bits = rose("#d3303f", 0, -0.35, 1.1) },
	["Daisy"] = { kind = "flower", bits = flower("#ffffff", 0, -0.35, 1.05) },
	["Sunflower"] = { kind = "flower", bits = flower("#ffc42e", 0, -0.35, 1.25, "#6b4129") },
	["Little plant"] = { kind = "flower", bits = { can(0, 0, -0.42, 0.44, 0.4, "#c96f4a"), can(0, 0.2, -0.42, 0.4, 0.04, "#4a3424"), ball(0, 0.42, -0.42, 0.42, LEAF), ball(0.14, 0.58, -0.42, 0.28, "#6fbf4a") } },
	["Balloon"] = { kind = "balloon", bits = { box(0, 0.9, -0.3, 0.03, 1.9, 0.03, "#f3f3f3"), ball(0, 2.4, -0.3, 1.25, "#ff4f6d", 1.45, 1.25), box(0, 1.72, -0.3, 0.14, 0.1, 0.14, "#d8324f") } },
	["Teddy bear"] = { kind = "toy", bits = { ball(0, 0, -0.55, 0.7, "#b98252", 0.8), ball(0, 0.55, -0.55, 0.58, "#b98252"), ball(-0.22, 0.82, -0.55, 0.22, "#a06b3e"), ball(0.22, 0.82, -0.55, 0.22, "#a06b3e"), ball(0, 0.48, -0.8, 0.24, "#e6c39a"), ball(0, 0.53, -0.92, 0.08, "#2a1a10"), ball(-0.1, 0.65, -0.8, 0.07, "#1b1b1d"), ball(0.1, 0.65, -0.8, 0.07, "#1b1b1d"), ball(-0.36, 0.1, -0.65, 0.26, "#b98252"), ball(0.36, 0.1, -0.65, 0.26, "#b98252"), ball(-0.2, -0.38, -0.7, 0.3, "#b98252"), ball(0.2, -0.38, -0.7, 0.3, "#b98252") } },
	["Toy car"] = { kind = "toy", bits = { box(0, 0.05, -0.6, 0.5, 0.24, 1, "#d8362f"), box(0, 0.26, -0.55, 0.42, 0.22, 0.5, "#ffffff"), can(-0.27, -0.06, -0.9, 0.24, 0.08, "#1b1b1d", { rz = 90 }), can(0.27, -0.06, -0.9, 0.24, 0.08, "#1b1b1d", { rz = 90 }), can(-0.27, -0.06, -0.3, 0.24, 0.08, "#1b1b1d", { rz = 90 }), can(0.27, -0.06, -0.3, 0.24, 0.08, "#1b1b1d", { rz = 90 }) } },
	["Toy star"] = { kind = "toy", bits = { box(0, 0.35, -0.42, 0.55, 0.55, 0.14, "#ffd23f", { mat = Enum.Material.Neon }), box(0, 0.35, -0.42, 0.55, 0.55, 0.13, "#ffd23f", { mat = Enum.Material.Neon, rz = 45 }), box(0, -0.15, -0.42, 0.07, 0.6, 0.07, "#ffffff") } },
	["Wooden toy"] = { kind = "toy", bits = { box(0, 0.15, -0.6, 0.24, 0.34, 0.8, "#c98f4e"), box(0, 0.45, -0.9, 0.22, 0.5, 0.24, "#c98f4e"), box(0, 0.62, -1.06, 0.2, 0.2, 0.34, "#b97732"), box(-0.08, -0.15, -0.35, 0.08, 0.34, 0.1, "#b97732"), box(0.08, -0.15, -0.35, 0.08, 0.34, 0.1, "#b97732"), box(-0.08, -0.15, -0.85, 0.08, 0.34, 0.1, "#b97732"), box(0.08, -0.15, -0.85, 0.08, 0.34, 0.1, "#b97732") } },
	["Adventure book"] = { kind = "book", bits = book("#2f6fa8", "#ffd75e") },
	["Comic"] = { kind = "book", bits = book("#d8362f", "#ffffff") },
	["Bookmark"] = { kind = "toy", bits = { box(0, 0.2, -0.35, 0.22, 0.9, 0.03, "#7a3f8f"), box(0, 0.7, -0.35, 0.05, 0.2, 0.03, "#ffd75e") } },
	["Bracelet"] = { kind = "toy", bits = { can(0, 0.12, -0.35, 0.5, 0.1, "#ffd23f"), can(0, 0.12, -0.35, 0.4, 0.11, "#3a2a1a"), ball(0.25, 0.12, -0.35, 0.14, "#5ed0ff"), ball(-0.25, 0.12, -0.35, 0.14, "#ff5e9a") } },
	["Scarf"] = { kind = "wear", bits = { box(0, 0.1, -0.4, 0.5, 0.3, 0.4, "#c4503f"), box(0.1, -0.35, -0.4, 0.24, 0.6, 0.1, "#c4503f") }, note = "scarf" },
	["Cap"] = { kind = "wear", bits = { ball(0, 0.15, -0.45, 0.72, "#2f7fd6", 0.56), box(0, 0.05, -0.95, 0.5, 0.05, 0.4, "#2f7fd6") }, note = "cap" },
	["T-shirt"] = { kind = "wear", bits = { box(0, 0.1, -0.42, 0.7, 0.8, 0.12, "#4fae5b"), box(-0.42, 0.36, -0.42, 0.3, 0.26, 0.12, "#4fae5b"), box(0.42, 0.36, -0.42, 0.3, 0.26, 0.12, "#4fae5b") }, note = "shirt" },
	["Basketball"] = { kind = "ball", bits = { ball(0, 0.35, -0.7, 1.2, "#e0742c"), box(0, 0.35, -0.7, 0.04, 1.21, 0.5, "#2a1a10"), box(0, 0.35, -0.7, 1.21, 0.04, 0.5, "#2a1a10") } },
	["Dumbbell"] = { kind = "weight", bits = { box(0, 0, 0, 1.1, 0.14, 0.14, "#b9bec6", { mat = Enum.Material.Metal }), can(-0.55, 0, 0, 0.56, 0.26, "#26282c", { rz = 90 }), can(0.55, 0, 0, 0.56, 0.26, "#26282c", { rz = 90 }) } },
}

Items.names = list :: { [string]: any }

local function build(name: string, item: Item): Tool
	local tool = Instance.new("Tool")
	tool.Name = name
	tool.ToolTip = name
	tool.CanBeDropped = false
	tool.RequiresHandle = true
	local handle = Instance.new("Part")
	handle.Name = "Handle"
	handle.Size = Vector3.new(0.3, 0.3, 0.3)
	handle.Transparency = 1
	handle.CanCollide, handle.CanTouch, handle.CanQuery, handle.Massless = false, false, false, true
	handle.Parent = tool
	for _, bit in item.bits do
		local shape, extra = bit[1], bit[9]
		local part = Instance.new("Part")
		part.Name = "Bit"
		local turn = CFrame.Angles(math.rad(extra.rx or 0), math.rad(extra.ry or 0), math.rad(extra.rz or 0))
		if shape == "can" then
			part.Shape = Enum.PartType.Cylinder
			part.Size = Vector3.new(bit[6], bit[5], bit[7])
			turn *= CFrame.Angles(0, 0, math.rad(90))
		else
			part.Size = Vector3.new(bit[5], bit[6], bit[7])
			if shape == "ball" then
				local round = Instance.new("SpecialMesh")
				round.MeshType = Enum.MeshType.Sphere
				round.Parent = part
			end
		end
		part.Color = Color3.fromHex(bit[8])
		part.Material = extra.mat or Enum.Material.SmoothPlastic
		part.Transparency = extra.see or 0
		part.CanCollide, part.CanTouch, part.CanQuery, part.Massless = false, false, false, true
		part.CastShadow = false
		local weld = Instance.new("Weld")
		weld.Part0, weld.Part1, weld.C0 = handle, part, CFrame.new(bit[2], bit[3], bit[4]) * turn
		weld.Parent = part
		part.CFrame = handle.CFrame * weld.C0
		part.Parent = tool
	end
	tool:SetAttribute("DreamItem", true)
	return tool
end

-- What happens when you click with it ---------------------------------------------------------
local function handleOf(tool: Tool): BasePart?
	local handle = tool:FindFirstChild("Handle")
	return if handle and handle:IsA("BasePart") then handle else nil
end

local acts: { [string]: (player: Player, tool: Tool, item: Item) -> () } = {}

local function eat(words: { string }, effect: string)
	return function(player: Player, tool: Tool)
		local humanoid, handle = Kit.humanoid(player), handleOf(tool)
		if not humanoid or not handle or not Kit.ready(player, "eat", 0.7) then
			return
		end
		local bites = (tool:GetAttribute("Bites") or 0) + 1
		tool:SetAttribute("Bites", bites)
		Kit.fx(effect, handle, bites, 50)
		humanoid.Health = math.min(humanoid.MaxHealth, humanoid.Health + 5)
		if bites >= 3 then
			Kit.toast(player, words[math.random(#words)])
			task.wait(0.25)
			tool:Destroy()
		end
	end
end
acts.food = eat({ "Yum!", "So good!", "Delicious!", "One more, please!" }, "bite")
acts.drink = eat({ "Ahh, that was nice!", "Refreshing!", "All gone!" }, "sip")

function acts.flower(player, tool)
	local handle = handleOf(tool)
	if handle and Kit.ready(player, "flower", 1) then
		Kit.fx("sparkle", handle, "hearts", 60)
		Kit.toast(player, "They smell lovely.")
	end
end
function acts.toy(player, tool)
	local handle = handleOf(tool)
	if handle and Kit.ready(player, "toy", 0.6) then
		Kit.fx("note", handle, math.random(0, 12), 50)
		Kit.fx("sparkle", handle, "sparkle", 50)
	end
end
function acts.balloon(player, tool)
	local handle = handleOf(tool)
	if handle and Kit.ready(player, "toy", 1.5) then
		Kit.fx("sparkle", handle, "sparkle", 50)
		Kit.toast(player, "Hold it and jump: you float down slowly.")
	end
end
function acts.book(player)
	if Kit.ready(player, "book", 1) then
		Kit.show(player, "book", { index = math.random(1, 8) })
	end
end
function acts.weight(player, tool)
	local handle = handleOf(tool)
	if handle and Kit.ready(player, "weight", 0.5) then
		local reps = (tool:GetAttribute("Reps") or 0) + 1
		tool:SetAttribute("Reps", reps)
		Kit.fx("click", handle, nil, 30)
		if reps % 10 == 0 then
			Kit.toast(player, reps .. " lifts! Strong arms!")
			Kit.fx("sparkle", handle, "sparkle", 50)
		end
	end
end
function acts.wear(player, tool, item)
	local character = player.Character
	if not character then
		return
	end
	local colours = { "#c4503f", "#2f7fd6", "#4fae5b", "#ffb52e", "#7a3f8f", "#e57f9e" }
	local colour = colours[math.random(#colours)]
	if item.note == "cap" then
		Looks.add(character, "cap", colour)
	elseif item.note == "scarf" then
		Looks.scarf(character, colour)
	else
		Looks.shirt(character, colour)
	end
	Kit.toast(player, "You put it on. A wardrobe takes it off again.")
	tool:Destroy()
end

-- throws a basketball. Close to a hoop and looking at it, the throw is helped towards the ring.
Items.hoops = {} :: { BasePart }
Items.scored = nil :: ((player: Player, hoop: BasePart) -> ())?
function acts.ball(player, tool)
	local root = Kit.root(player)
	if not root or not Kit.ready(player, "throw", 1) then
		return
	end
	local from = root.Position + root.CFrame.LookVector * 2 + Vector3.new(0, 2.5, 0)
	local target: BasePart?, best = nil, 52
	for _, hoop in Items.hoops do
		local to = hoop.Position - from
		local flat = Vector3.new(to.X, 0, to.Z)
		if flat.Magnitude > 3 and flat.Magnitude < best and flat.Unit:Dot(root.CFrame.LookVector) > 0.8 then
			target, best = hoop, flat.Magnitude
		end
	end
	local gravity = Workspace.Gravity
	local velocity = root.CFrame.LookVector * 38 + Vector3.new(0, 34, 0)
	if target then
		local aim = target.Position + Vector3.new(0, 0.9, 0)
		-- far shots miss more often
		local miss = if math.random() < 0.15 + best / 110 then 1.6 else 0.12
		aim += Vector3.new((math.random() - 0.5) * miss * 2, 0, (math.random() - 0.5) * miss * 2)
		local flight = 0.75 + best / 55
		velocity = (aim - from) / flight + Vector3.new(0, gravity * flight / 2, 0)
	end
	local thrown = Instance.new("Part")
	thrown.Name = "ThrownBall"
	thrown.Shape = Enum.PartType.Ball
	thrown.Size = Vector3.new(1.2, 1.2, 1.2)
	thrown.Color = Color3.fromHex("#e0742c")
	thrown.Material = Enum.Material.Rubber
	thrown.CustomPhysicalProperties = PhysicalProperties.new(0.4, 0.4, 0.75)
	thrown.CFrame = CFrame.new(from)
	thrown.Parent = Workspace
	thrown.AssemblyLinearVelocity = velocity
	thrown:SetNetworkOwner(nil)
	Kit.fx("hop", thrown, nil, 60)
	Debris:AddItem(thrown, 9)
	tool:Destroy()
	-- the player gets a new ball straight away
	task.delay(1.2, function()
		if player.Parent == Players then
			Items.give(player, "Basketball")
		end
	end)
	if target then
		local hoop = target
		local started = os.clock()
		local above = false
		while thrown.Parent and os.clock() - started < 4 do
			local p = hoop.CFrame:PointToObjectSpace(thrown.Position)
			if math.abs(p.X) < 1.2 and math.abs(p.Z) < 1.2 then
				if p.Y > 0.4 then
					above = true
				elseif above and p.Y < 0.3 then
					Kit.fx("sparkle", hoop, "confetti", 90)
					Kit.fx("ding", hoop, 9, 90)
					Kit.toast(player, "Swish! 2 points!")
					if Items.scored then
						Items.scored(player, hoop)
					end
					break
				end
			end
			task.wait()
		end
	end
end

-- Giving -----------------------------------------------------------------------------------------
local function carried(player: Player): { Tool }
	local found = {}
	for _, place in { player:FindFirstChildOfClass("Backpack") :: Instance?, player.Character } do
		if place then
			for _, thing in place:GetChildren() do
				if thing:IsA("Tool") and thing:GetAttribute("DreamItem") then
					table.insert(found, thing)
				end
			end
		end
	end
	return found
end

function Items.give(player: Player, name: string): boolean
	local item = list[name]
	local backpack, humanoid = player:FindFirstChildOfClass("Backpack"), Kit.humanoid(player)
	if not item or not backpack or not humanoid then
		return false
	end
	local mine = carried(player)
	for _, tool in mine do
		-- a second basketball would only be in the way
		if tool.Name == name and item.kind == "ball" then
			humanoid:EquipTool(tool)
			return true
		end
	end
	for i = 1, #mine - Config.MaxItems + 1 do
		mine[i]:Destroy()
	end
	local tool = build(name, item)
	tool.Activated:Connect(function()
		if tool.Parent == player.Character then
			acts[item.kind](player, tool, item)
		end
	end)
	local handle = handleOf(tool)
	if item.kind == "balloon" and handle then
		-- a gentle pull upwards while the balloon is in the hand
		local hook = Instance.new("Attachment")
		hook.Name = "BalloonHook"
		hook.Parent = handle
		local lift = Instance.new("VectorForce")
		lift.Name = "BalloonLift"
		lift.Attachment0 = hook
		lift.RelativeTo = Enum.ActuatorRelativeTo.World
		lift.ApplyAtCenterOfMass = true
		lift.Force = Vector3.zero
		lift.Parent = handle
		tool.Equipped:Connect(function()
			local root = Kit.root(player)
			if root then
				lift.Force = Vector3.new(0, root.AssemblyMass * Workspace.Gravity * 0.72, 0)
			end
		end)
	end
	tool.Parent = backpack
	humanoid:EquipTool(tool)
	return true
end

return Items
