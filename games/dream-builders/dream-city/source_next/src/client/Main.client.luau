--!strict
-- DREAM CITY: starts everything on the player's own device. All the work is done by the modules inside this script.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Remotes = city:WaitForChild("Remotes")

-- one broken thing must never stop the rest of the city
local parts: { [string]: any } = {}
local function try(what: string, run: () -> ())
	local ok, problem: any = pcall(run :: any)
	if not ok then
		warn("Dream City: " .. what .. " did not start. " .. tostring(problem))
	end
end
local NAMES = { "Ui", "Move", "Fx", "Body", "Play", "Night", "Prompts", "Rides", "Trips", "Machines", "Animals", "Drive", "PoolView", "Arcade", "Screens", "Dress", "Sky", "Lamps", "Traffic", "Wild" }
for _, name in NAMES do
	try(name, function()
		parts[name] = require(script:WaitForChild(name)) :: any
	end)
end

-- the server asks to show something: a window, a game, or a movement of your own character
Remotes.Show.OnClientEvent:Connect(function(name: string, data: any)
	if name == "pool" and parts.PoolView then
		parts.PoolView.open(data)
	elseif name == "arcade" and parts.Arcade then
		parts.Arcade.open(data.game)
	elseif parts.Body and parts.Body.windows[name] then
		parts.Body.windows[name](data)
	elseif parts.Ui then
		parts.Ui.show(name, data)
	end
end)

for _, name in NAMES do
	local part = parts[name]
	if part and part.start then
		try(name, part.start)
	end
end
