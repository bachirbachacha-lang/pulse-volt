--!strict
-- DREAM CITY: starts everything on the server. All the work is done by the modules inside this script.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("DreamCity").Config)
local Kit = require(script.Kit)

-- one broken thing must never stop the rest of the city
local function try(what: string, run: () -> ())
	local ok, problem: any = pcall(run :: any)
	if not ok then
		warn("Dream City: " .. what .. " did not start. " .. tostring(problem))
	end
end

local started: { [string]: { start: (() -> ())? } } = {}
for _, name in { "Town", "Rest", "Looks", "Items", "Doors", "Water", "Home", "Food", "Fun", "Trips", "Bay", "Mall", "Airport", "Sport", "Station", "Animals", "School", "People", "Party", "Cars", "Weather", "Traffic", "Land" } do
	try(name, function()
		started[name] = require(script:FindFirstChild(name)) :: any
	end)
end

local function begin(part: Instance)
	if part:IsA("BasePart") then
		try(part:GetFullName(), function()
			Kit.begin(part)
		end)
	end
end

for name, module in started do
	if name == "Town" and module.start then
		try(name, module.start)
	end
end
for _, part in CollectionService:GetTagged("DreamUse") do
	begin(part)
end
CollectionService:GetInstanceAddedSignal("DreamUse"):Connect(function(part)
	task.defer(begin, part)
end)
for name, module in started do
	if name ~= "Town" and module.start then
		try(name, module.start)
	end
end

local function welcome(player: Player)
	player.CharacterAdded:Wait()
	task.wait(3)
	if player.Parent and Config.Welcome ~= "" then
		Kit.toast(player, Config.Welcome)
	end
end
Players.PlayerAdded:Connect(welcome)
for _, player in Players:GetPlayers() do
	task.spawn(welcome, player)
end
ReplicatedStorage.DreamCity:SetAttribute("Ready", true)
