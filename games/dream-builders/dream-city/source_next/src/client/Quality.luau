--!strict
-- DREAM CITY: how much this device has to draw. Phones start with "light", computers with "full". The player can change it with a button.
local UserInputService = game:GetService("UserInputService")

local Quality = {}

local full = not (UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled)
local listeners: { (full: boolean) -> () } = {}

function Quality.full(): boolean
	return full
end

function Quality.set(value: boolean)
	if value ~= full then
		full = value
		for _, tell in listeners do
			task.spawn(tell, full)
		end
	end
end

function Quality.changed(tell: (full: boolean) -> ())
	table.insert(listeners, tell)
end

return Quality
