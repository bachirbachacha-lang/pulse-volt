--!strict
-- DREAM CITY: doors, curtains and lifts move smoothly on every device. The server says where to, this draws the way.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local Remotes = ReplicatedStorage:WaitForChild("DreamCity").Remotes

local Move = {}
local going: { [BasePart]: Tween } = {}

function Move.start()
	Remotes.Move.OnClientEvent:Connect(function(part: BasePart?, goal: CFrame, seconds: number, size: Vector3?, even: boolean?)
		-- the part can be missing when it is too far away to be loaded
		if not part then
			return
		end
		local old = going[part]
		if old then
			old:Cancel()
		end
		local change: { [string]: any } = { CFrame = goal }
		if size then
			change.Size = size
		end
		local tween = TweenService:Create(part, TweenInfo.new(seconds, if even then Enum.EasingStyle.Linear else Enum.EasingStyle.Sine, Enum.EasingDirection.InOut), change)
		going[part] = tween
		tween:Play()
		tween.Completed:Once(function()
			if going[part] == tween then
				going[part] = nil
			end
		end)
	end)
end

return Move
