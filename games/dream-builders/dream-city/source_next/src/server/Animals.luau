--!strict
-- DREAM CITY: Happy Paws. Stroke and feed the animals, and take a pet home with you.
-- The animals move on every player's own device. The server only writes down what happened, and to whom a pet belongs.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Items = require(script.Parent.Items)
local Kit = require(script.Parent.Kit)
local Remotes = city.Remotes

local uses = Kit.uses
local Animals = {}

-- the food in the player's hand
local function foodOf(player: Player): Tool?
	local character = player.Character
	local tool = if character then character:FindFirstChildOfClass("Tool") else nil
	local item = if tool and tool:GetAttribute("DreamItem") then Items.names[tool.Name] else nil
	return if item and (item.kind == "food" or item.kind == "drink") then tool else nil
end

local HAPPY: { [string]: { string } } = {
	Giraffe = { "%s bends all the way down to you.", "%s bats her long eyelashes." },
	Elephant = { "%s says hello with a little shower!", "%s waves with those big ears." },
	Lion = { "%s says: ROAR! That means thank you.", "%s yawns. Look at those teeth!" },
	Penguin = { "%s does a happy penguin dance.", "%s flaps with both wings." },
	Tortoise = { "%s smiles. Very. Slowly.", "%s winks at you. It took a while." },
	Monkey = { "%s jumps up and down!", "%s copies everything you do." },
	Flamingo = { "%s stands on one leg, just for you." },
	Chicken = { "%s says: tok tok tok!" },
	Cow = { "%s says: moooo!" },
	Parrot = { "%s says: hello! Hello! Hello!" },
	Camel = { "%s bends the long neck down to you.", "%s chews, and chews, and smiles." },
	Falcon = { "%s opens both wings for you.", "%s looks at you with sharp eyes." },
}
local MANY: { [any]: string } = { Apple = "apples", Banana = "bananas", Carrot = "carrots", Dates = "dates", Snack = "snacks" }
local ANY = { "%s likes you!", "%s wants more of that.", "%s is so soft!" }

-- what the animal shows to everybody. The devices draw it (see the other Animals).
local function act(body: BasePart, what: string)
	body:SetAttribute("Act", what)
	body:SetAttribute("ActAt", Clock.now())
end

local function meet(player: Player, body: BasePart)
	local name, kind = body:GetAttribute("Name") or "It", body:GetAttribute("Kind") or ""
	local food = foodOf(player)
	if food then
		local what, likes = food.Name, body:GetAttribute("Likes")
		food:Destroy()
		act(body, "eat")
		Kit.fx("bite", body, nil, 60)
		if what == likes then
			Kit.fx("sparkle", body, "hearts", 80)
			Kit.toast(player, name .. " loves it! That is the best food of all.")
		else
			Kit.toast(player, "Yum! But " .. name .. " likes " .. (MANY[likes] or string.lower(likes or "snacks")) .. " even more.")
		end
		return
	end
	local words = HAPPY[kind] or ANY
	Kit.toast(player, string.format(words[math.random(#words)], name))
	if body:GetAttribute("Spray") then
		act(body, "spray")
	elseif body:GetAttribute("Roar") then
		act(body, "roar")
	else
		act(body, "happy")
		Kit.fx("sparkle", body, "hearts", 60)
	end
end

uses.animal = {
	action = "Say hello",
	object = "Animal",
	distance = 10,
	wait = 1.5,
	run = meet,
}

-- Pets --------------------------------------------------------------------------------------------------
-- A copy of every pet waits in ReplicatedStorage. While a pet is out, every device draws that copy next to its friend,
-- also far away from Happy Paws, and the pet in the pen is hidden.
type Pet = { body: BasePart, parts: { [BasePart]: number }, prompt: ProximityPrompt? }
local pets: { [Player]: Pet } = {}
local shelf: Folder?

local function copyOf(body: BasePart)
	local group = body.Parent
	if not group then
		return
	end
	if not shelf then
		local folder = Instance.new("Folder")
		folder.Name = "Pets"
		folder.Parent = city
		shelf = folder
	end
	local copy = group:Clone()
	copy.Name = body:GetAttribute("Name") or "Pet"
	for _, part in copy:GetDescendants() do
		if part:IsA("BasePart") then
			-- the copy is only something to look at
			for _, tag in CollectionService:GetTags(part) do
				CollectionService:RemoveTag(part, tag)
			end
			part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery = true, false, false, false
			part:SetAttribute("IsBody", if part:GetAttribute("Kind") then true else nil)
		end
	end
	copy.Parent = shelf
end

local function sendHome(player: Player)
	local pet = pets[player]
	pets[player] = nil
	player:SetAttribute("Pet", nil)
	if pet then
		pet.body:SetAttribute("Out", nil)
		for part, see in pet.parts do
			part.Transparency = see
		end
		if pet.prompt then
			pet.prompt.Enabled = true
		end
	end
end

local function takeAlong(player: Player, body: BasePart, prompt: ProximityPrompt)
	sendHome(player)
	local pet: Pet = { body = body, parts = {}, prompt = prompt }
	for _, part in (body.Parent :: Instance):GetDescendants() do
		if part:IsA("BasePart") then
			pet.parts[part] = part.Transparency
			part.Transparency = 1
		end
	end
	pets[player] = pet
	prompt.Enabled = false
	body:SetAttribute("Out", true)
	player:SetAttribute("Pet", body:GetAttribute("Name"))
end

uses.pet = {
	action = "Say hello",
	object = "Pet",
	distance = 8,
	wait = 1,
	start = copyOf,
	run = function(player, body, prompt)
		local name = body:GetAttribute("Name") or "It"
		if foodOf(player) then
			meet(player, body)
			return
		end
		Kit.ask(player, "choose", { title = "Hello " .. name .. "!", options = { "Come with me!", "Stroke " .. name } }, 2, body, function(choice)
			if choice == 2 then
				meet(player, body)
			elseif body:GetAttribute("Out") then
				Kit.toast(player, "Somebody was faster. " .. name .. " is out for a walk.")
			else
				Kit.fx("sparkle", body, "hearts", 60)
				takeAlong(player, body, prompt)
				Kit.toast(player, name .. " comes with you now!")
			end
		end)
	end,
}

Remotes.Ask.OnServerEvent:Connect(function(player: Player, what: unknown)
	if what == "pet home" and pets[player] and Kit.ready(player, "pet home", 1) then
		local name = pets[player].body:GetAttribute("Name") or "Your pet"
		sendHome(player)
		Kit.toast(player, name .. " went home to Happy Paws. Come and visit!")
	end
end)

Players.PlayerRemoving:Connect(sendHome)

return Animals
