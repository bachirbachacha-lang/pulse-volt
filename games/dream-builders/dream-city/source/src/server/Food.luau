--!strict
-- DREAM CITY: food. Fridges, stoves, shops, machines and everything you can pick up.
local Kit = require(script.Parent.Kit)
local Items = require(script.Parent.Items)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Particles = require(ReplicatedStorage:WaitForChild("DreamCity").Particles)

local uses = Kit.uses
local Food = {}

local function give(player: Player, part: BasePart, name: string)
	if Items.give(player, name) then
		Kit.fx("sparkle", part, "sparkle", 40)
		Kit.toast(player, name .. ". Click to use it.")
	end
end

local function split(text: any): { string }
	return if type(text) == "string" and text ~= "" then text:split("|") else {}
end

-- opens the list of what this part offers. The server keeps the list, the player only sends a number.
local function offer(player: Player, part: BasePart, title: string, names: { string }, chosen: (name: string) -> ())
	if #names == 1 then
		chosen(names[1])
		return
	end
	Kit.ask(player, "choose", { title = title, options = names }, #names, part, function(choice)
		chosen(names[choice])
	end)
end

uses.take = {
	action = "Take",
	distance = 8,
	wait = 1,
	start = function(part)
		part:SetAttribute("What", part:GetAttribute("Item"))
	end,
	run = function(player, part)
		give(player, part, part:GetAttribute("Item") or "")
	end,
}

uses.order = {
	action = "Order",
	object = "Order here",
	distance = 9,
	run = function(player, part)
		offer(player, part, part:GetAttribute("What") or "What would you like?", split(part:GetAttribute("Items")), function(name)
			-- a coffee machine pours first
			local stream = Kit.nearest(part, "Stream")
			if stream then
				stream.Transparency = 0.1
				Kit.fx("pour", part, nil, 40)
				task.wait(1.6)
				stream.Transparency = 1
			else
				Kit.fx("click", part, nil, 40)
				task.wait(0.4)
			end
			give(player, part, name)
		end)
	end,
}

local AT_HOME = { "Apple", "Milk", "Orange juice", "Yogurt", "Cheese", "Watermelon", "Chocolate", "Water" }
local insides: { [BasePart]: { BasePart } } = setmetatable({}, { __mode = "k" }) :: any

-- shelves with food that you only see while the door is open
local function fillFridge(door: BasePart): { BasePart }
	local made: { BasePart } = {}
	local w, h = door.Size.X, door.Size.Y
	local back = door.CFrame * CFrame.new(0, 0, door.Size.Z / 2 - 0.02)
	local function add(size: Vector3, offset: Vector3, colour: string, material: Enum.Material?)
		local part = Instance.new("Part")
		part.Name = "FridgeInside"
		part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
		part.Size = size
		part.CFrame = back * CFrame.new(offset)
		part.Color = Color3.fromHex(colour)
		part.Material = material or Enum.Material.SmoothPlastic
		part.Transparency = 1
		part.Parent = door.Parent
		table.insert(made, part)
	end
	add(Vector3.new(w - 0.1, h - 0.1, 0.04), Vector3.zero, "#f4fbff", Enum.Material.Neon)
	local colours = { "#d8362f", "#ffffff", "#ff9f2f", "#4fae5b", "#ffd23f", "#4c8fd9", "#8cc63f", "#e57f9e" }
	for shelf = 0, 3 do
		local y = -h / 2 + 0.7 + shelf * (h - 1) / 4
		add(Vector3.new(w - 0.2, 0.06, 0.5), Vector3.new(0, y, -0.27), "#dfe9ef")
		for i = 0, 3 do
			local tall = 0.45 + ((shelf * 3 + i * 5) % 4) * 0.16
			add(Vector3.new(0.42, tall, 0.34), Vector3.new(-w / 2 + 0.55 + i * (w - 1) / 3.2, y + 0.03 + tall / 2, -0.26), colours[(shelf * 3 + i) % #colours + 1])
		end
	end
	return made
end

local fridgeOpen: { [BasePart]: boolean } = {}
uses.fridge = {
	action = "Open",
	object = "Fridge",
	distance = 8,
	run = function(player, door)
		if not fridgeOpen[door] then
			fridgeOpen[door] = true
			local inside: { BasePart } = insides[door] or fillFridge(door)
			insides[door] = inside
			for _, part in inside do
				part.Transparency = 0
			end
			local closed = door.CFrame
			local handle = Kit.nearest(door, "FridgeHandle")
			local handleHome = if handle then handle.CFrame else closed
			local hinge = closed * CFrame.new(-door.Size.X / 2, 0, 0)
			local opened = hinge * CFrame.Angles(0, math.rad(-105), 0) * CFrame.new(door.Size.X / 2, 0, 0)
			Kit.move(door, opened, 0.5)
			if handle then
				Kit.move(handle, opened * closed:ToObjectSpace(handleHome), 0.5)
			end
			Kit.fx("door", door, true, 40)
			task.delay(4, function()
				Kit.move(door, closed, 0.5)
				if handle then
					Kit.move(handle, handleHome, 0.5)
				end
				task.wait(0.55)
				for _, part in inside do
					part.Transparency = 1
				end
				fridgeOpen[door] = nil
			end)
		end
		offer(player, door, "What is in the fridge?", AT_HOME, function(name)
			give(player, door, name)
		end)
	end,
}

local DISHES = { "Pasta", "Pancakes", "Soup", "Omelette", "Grilled corn" }
uses.cook = {
	action = "Cook",
	object = "Stove",
	distance = 8,
	run = function(player, hob, prompt)
		local dishes = split(hob:GetAttribute("Dishes"))
		if #dishes == 0 then
			dishes = DISHES
		end
		offer(player, hob, "What shall we cook?", dishes, function(name)
			if not prompt.Enabled then
				Kit.toast(player, "Something is already cooking.")
				return
			end
			prompt.Enabled = false
			local pot = Kit.nearest(hob, "Pot") or hob
			local steam: Instance = pot:FindFirstChild("Particles_steam", true) or Particles.at(pot, "steam", Vector3.new(0, 0.4, 0))
			if steam:IsA("ParticleEmitter") then
				steam.Enabled = true
			end
			Kit.fx("sizzle", pot, 4.5, 45)
			task.wait(4.5)
			if steam:IsA("ParticleEmitter") then
				steam.Enabled = false
			end
			prompt.Enabled = true
			Kit.fx("ding", hob, 7, 40)
			if Kit.near(player, hob.Position, 25) then
				give(player, hob, name)
			end
		end)
	end,
}

uses.cake = {
	action = "Take a slice",
	object = "Cake",
	distance = 9,
	wait = 2,
	run = function(player, part)
		Kit.fx("sparkle", part, "confetti", 80)
		give(player, part, "Party cake")
	end,
}

return Food
