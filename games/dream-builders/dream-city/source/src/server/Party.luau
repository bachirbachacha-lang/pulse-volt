--!strict
-- DREAM CITY: Rose Hall. One golden board changes the party: colours, flowers, balloons and guests.
-- The people of the wedding party are made-up story characters. Players are guests and helpers.
-- To take the wedding party out completely, set WeddingParty to false in Config.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("DreamCity").Config)
local Kit = require(script.Parent.Kit)
local People = require(script.Parent.People)

local Party = {}

type Guest = { name: string, role: string, at: string, x: number, pose: string, shirt: string, lines: { string } }
type Style = { name: string, hello: string, flowers: { string }, balloons: { string }, drapes: { string }, guests: { Guest } }

local styles: { Style } = {
	{
		name = "Garden Party",
		hello = "Fresh juice, flowers and music in the garden.",
		flowers = { "#f7b6c8", "#fffaf5", "#d3485a" },
		balloons = { "#f7b6c8", "#fffaf5", "#d9b35a" },
		drapes = { "#fffaf5", "#f7b6c8" },
		guests = {},
	},
	{
		name = "Birthday Party",
		hello = "Balloons in every colour, and cake for everybody!",
		flowers = { "#ffd23f", "#4fc3f7", "#ff7aa8" },
		balloons = { "#ff5e7a", "#ffd23f", "#4fc3f7" },
		drapes = { "#4fc3f7", "#ffd23f" },
		guests = {
			{ name = "Badr", role = "Birthday star", at = "stage", x = 0, pose = "cheer", shirt = "#ff7a2f", lines = { "It is my birthday today!", "Did you taste the cake? There are three layers!", "Best party ever. Thank you for coming!" } },
			{ name = "Joud", role = "Party guest", at = "stage", x = 3.5, pose = "dance", shirt = "#4fae5b", lines = { "I hid the present behind the curtain. Shh!" } },
		},
	},
	{
		name = "Graduation Party",
		hello = "Congratulations to everybody who finished school!",
		flowers = { "#fffaf5", "#2f5fc4", "#e2b84e" },
		balloons = { "#2f5fc4", "#e2b84e", "#fffaf5" },
		drapes = { "#22386b", "#e2b84e" },
		guests = {
			{ name = "Wafa", role = "Graduate", at = "stage", x = 0, pose = "cheer", shirt = "#22386b", lines = { "Twelve years of homework, and I did it!", "Next stop: space engineer." } },
			{ name = "Teacher Adel", role = "Proud teacher", at = "stage", x = -3.5, pose = "stand", shirt = "#6b4f3a", lines = { "I still have Wafa's first drawing in my desk.", "Study a little every day. It really works." } },
		},
	},
}
if Config.WeddingParty then
	table.insert(styles, {
		name = "Wedding Party",
		hello = "Sultan and Amal celebrate in the garden. You are invited!",
		flowers = { "#fffaf5", "#fbe3ea", "#f3d9a4" },
		balloons = { "#fffaf5", "#f3d9a4", "#fbe3ea" },
		drapes = { "#fffaf5", "#f6ead2" },
		guests = {
			{ name = "Sultan", role = "Groom", at = "garden", x = -1.7, pose = "stand", shirt = "#fbfaf6", lines = { "Thank you for coming to our party!", "My mother chose all the flowers.", "Please, eat something! There is so much food." } },
			{ name = "Amal", role = "Bride", at = "garden", x = 1.7, pose = "stand", shirt = "#fffdf8", lines = { "Welcome! Is the garden not beautiful today?", "Could you throw some petals? Everybody loves that.", "The cake is inside, next to the dance floor." } },
			{ name = "Grandma Mariam", role = "Family", at = "garden", x = 5.4, pose = "cheer", shirt = "#7a5f8f", lines = { "I have waited for this day for years!", "Dance, children, dance!" } },
		},
	})
end
Party.styles = styles

local now = 0
local guests: { any } = {}
local hall: Instance?

-- where a guest of the party stands: on the stage inside, or under the flower arch in the garden
local function spotFor(guest: Guest): CFrame?
	if not hall then
		return nil
	end
	local floor = hall:FindFirstChild(if guest.at == "stage" then "StageFloor" else "Platform", true)
	local towards = hall:FindFirstChild(if guest.at == "stage" then "DanceSpot" else "AisleCarpet", true)
	if not floor or not towards or not floor:IsA("BasePart") or not towards:IsA("BasePart") then
		return nil
	end
	local top = floor.Position + Vector3.new(0, floor.Size.Y / 2, 0)
	local look = CFrame.lookAt(top, Vector3.new(towards.Position.X, top.Y, towards.Position.Z))
	return look * CFrame.new(guest.x, 0, if guest.at == "stage" then -1.5 else -0.5)
end

local function colour(names: string, palette: { string })
	for i, part in Kit.all(hall, names) do
		part.Color = Color3.fromHex(palette[(i - 1) % #palette + 1])
	end
end

function Party.choose(board: BasePart, index: number)
	local style = styles[index]
	hall = Kit.building(board)
	if not style or not hall or index == now then
		return
	end
	now = index
	colour("Flower", style.flowers)
	colour("Balloon", style.balloons)
	colour("Drape", style.drapes)
	for _, guest in guests do
		People.remove(guest)
	end
	guests = {}
	for _, guest in style.guests do
		local place = spotFor(guest)
		if place then
			table.insert(guests, People.add({ Name = guest.name, Role = guest.role, Lines = guest.lines, Shirt = guest.shirt, Pants = "#2f3237", Pose = guest.pose, Place = place }))
		end
	end
	local label = board:FindFirstChildWhichIsA("TextLabel", true)
	if label then
		label.Text = "TODAY'S PARTY\n" .. style.name .. "\n\nClick to change"
	end
	Kit.fx("sparkle", board, "confetti", 120)
	for _, player in Kit.around(board.Position, 160) do
		Kit.toast(player, style.name .. "! " .. style.hello)
	end
end

Kit.uses.style = {
	action = "Change the party",
	object = "Today's party",
	distance = 10,
	run = function(player, board)
		local names = {}
		for i, style in styles do
			names[i] = style.name
		end
		Kit.ask(player, "choose", { title = "Which party shall we have today?", options = names }, #names, board, function(choice)
			if Kit.ready(player, "party", 3) then
				Party.choose(board, choice)
			else
				Kit.toast(player, "One moment, the hall is still being decorated.")
			end
		end)
	end,
	start = function(board)
		now = 1
		hall = Kit.building(board)
		-- petals for the garden, whatever the party is
		local arch = if hall then hall:FindFirstChild("Platform", true) else nil
		if arch and arch:IsA("BasePart") then
			Kit.prompt(arch, "Throw petals", "Flower arch", function()
				Kit.fx("sparkle", arch, "petals", 90)
			end, { distance = 14, wait = 1.5 })
		end
	end,
}

return Party
