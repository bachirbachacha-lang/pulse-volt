--!strict
-- DREAM CITY: lying down. Beds, the dentist chair and the weight bench use this.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Kit = require(script.Parent.Kit)
local Remotes = ReplicatedStorage:WaitForChild("DreamCity").Remotes

local Rest = {}

type Sleeper = { exit: CFrame, left: (() -> ())? }
local sleepers: { [Player]: Sleeper } = {}

-- puts a player on their back. where: the middle of the body, head towards +Z of that CFrame.
function Rest.down(player: Player, where: CFrame, exit: CFrame, left: (() -> ())?): boolean
	local humanoid, root, character = Kit.humanoid(player), Kit.root(player), player.Character
	if not humanoid or not root or not character then
		return false
	end
	Rest.up(player)
	if humanoid.SeatPart then
		humanoid.Sit = false
		task.wait(0.2)
	end
	sleepers[player] = { exit = exit, left = left }
	humanoid.PlatformStand = true
	root.Anchored = true
	character:PivotTo(where * CFrame.Angles(math.rad(90), 0, 0))
	player:SetAttribute("Resting", true)
	return true
end

function Rest.up(player: Player)
	local sleeper = sleepers[player]
	if not sleeper then
		return
	end
	sleepers[player] = nil
	player:SetAttribute("Resting", nil)
	local humanoid, root, character = Kit.humanoid(player), Kit.root(player), player.Character
	if humanoid and root and character then
		character:PivotTo(sleeper.exit)
		root.Anchored = false
		humanoid.PlatformStand = false
	end
	if sleeper.left then
		sleeper.left()
	end
end

function Rest.isResting(player: Player): boolean
	return sleepers[player] ~= nil
end

Kit.standUp = Rest.up

-- the player pressed jump
Remotes.GetUp.OnServerEvent:Connect(function(player)
	Rest.up(player)
end)

local function forget(player: Player)
	local sleeper = sleepers[player]
	sleepers[player] = nil
	player:SetAttribute("Resting", nil)
	if sleeper and sleeper.left then
		sleeper.left()
	end
end
local function watch(player: Player)
	player.CharacterRemoving:Connect(function()
		forget(player)
	end)
end
Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	watch(player)
end
Players.PlayerRemoving:Connect(forget)

return Rest
