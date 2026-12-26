--!strict
-- DREAM CITY: Dream Bay Airport and the Sea Breeze Hotel. Checking in a suitcase, the scanner gate, and a room with your name on the door.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local RideMath = require(city.RideMath)
local Items = require(script.Parent.Items)
local Kit = require(script.Parent.Kit)
local Trips = require(script.Parent.Trips)

local uses = Kit.uses
local Airport = {}

-- Check-in ---------------------------------------------------------------------------------------------------
type Desk = { parts: { BasePart }, homes: { CFrame }, belt: BasePart?, busy: boolean }
local desks: { [BasePart]: Desk } = {}

-- "The plane leaves in 40 seconds."
local function planeNews(): string
	local trip = Trips.find("DreamPlane")
	if not trip then
		return ""
	end
	local now = Clock.now()
	local stop, stays = RideMath.tripStop(trip, now)
	if stop == 1 and stays > 6 then
		return " The plane is at gate 1 and leaves in " .. math.floor(stays) .. " seconds!"
	end
	return " The next plane is at gate 1 in " .. math.ceil(RideMath.tripDue(trip, 1, now)) .. " seconds."
end

uses.checkin = {
	action = "Check in",
	object = "Check-in desk",
	distance = 9,
	wait = 3,
	start = function(button)
		local group = button.Parent
		local case = if group then group:FindFirstChild("Suitcase") else nil
		local desk: Desk = { parts = {}, homes = {}, belt = Kit.nearest(button, "BagBelt"), busy = false }
		if case then
			for _, part in case:GetDescendants() do
				if part:IsA("BasePart") then
					table.insert(desk.parts, part)
					table.insert(desk.homes, part.CFrame)
				end
			end
		end
		desks[button] = desk
	end,
	run = function(player, button)
		local desk = desks[button]
		local belt = if desk then desk.belt else nil
		if not desk or not belt then
			return
		end
		if desk.busy then
			Kit.toast(player, "One moment, the last suitcase is still on the belt.")
			return
		end
		desk.busy = true
		-- your suitcase stands at the front, rides along the belt and goes away through the flaps
		local way = belt.CFrame.LookVector
		for i, part in desk.parts do
			part.CFrame = desk.homes[i] + way * 3.4
			part.Transparency = 0
		end
		Kit.fx("thud", belt, nil, 50)
		Items.give(player, "Boarding pass")
		Kit.toast(player, "Have a nice flight!" .. planeNews())
		task.wait(0.6)
		for i, part in desk.parts do
			Kit.move(part, desk.homes[i] - way * 1.4, 3, nil, true)
		end
		task.wait(3.1)
		for _, part in desk.parts do
			part.Transparency = 1
		end
		task.wait(1.5)
		for i, part in desk.parts do
			part.CFrame = desk.homes[i]
			part.Transparency = 0
		end
		desk.busy = false
	end,
}

-- The scanner gate ----------------------------------------------------------------------------------------------
-- You only have to walk through it.
local FUNNY = { "Beep! It was only your keys.", "Beep! It was only a spoon.", "Beep! It was only a robot toy.", "Beep! It was only a tin of cookies.", "Beep! It was only your lucky coin." }
uses.scanner = {
	start = function(lamp)
		local floor = Kit.nearest(lamp, "ScanFloor")
		if not floor then
			return
		end
		local green = lamp.Color
		local sides: { [Player]: number } = {}
		local lit = 0
		task.spawn(function()
			while lamp.Parent do
				local close = Kit.around(floor.Position, 16)
				local now: { [Player]: number } = {}
				for _, player in close do
					local root = Kit.root(player)
					if root then
						local at = floor.CFrame:PointToObjectSpace(root.Position)
						if math.abs(at.X) < 2.4 and math.abs(at.Y) < 7 then
							now[player] = at.Z
							local before = sides[player]
							if before and before * at.Z < 0 and Kit.ready(player, lamp, 2) then
								local beep = math.random(4) == 1
								lit += 1
								local this = lit
								lamp.Color = if beep then Color3.fromRGB(255, 84, 72) else Color3.fromRGB(255, 255, 255)
								Kit.fx("ding", lamp, if beep then 0 else 12, 50)
								Kit.toast(player, if beep then FUNNY[math.random(#FUNNY)] else "All good. Have a nice trip!")
								task.delay(0.8, function()
									if lit == this then
										lamp.Color = green
									end
								end)
							end
						end
					end
				end
				sides = now
				task.wait(if #close > 0 then 0.1 else 0.6)
			end
		end)
	end,
}

-- The hotel --------------------------------------------------------------------------------------------------------
type Room = { sign: BasePart, label: TextLabel?, number: number, guest: Player? }
local rooms: { Room } = {}

local function roomOf(player: Player): Room?
	for _, room in rooms do
		if room.guest == player then
			return room
		end
	end
	return nil
end

local function setGuest(room: Room, player: Player?)
	room.guest = player
	local label = room.label
	if label then
		label.Text = if player then room.number .. "\n" .. player.DisplayName else tostring(room.number)
	end
end

-- puts you in the corridor, right in front of your door
local function takeToRoom(player: Player, room: Room)
	local character, humanoid = player.Character, Kit.humanoid(player)
	if not character or not humanoid or humanoid.SeatPart then
		return
	end
	local out = room.sign.CFrame.LookVector
	local spot = room.sign.Position + out * 3 - Vector3.new(0, 5.8 - 3.2, 0)
	pcall(function()
		player:RequestStreamAroundAsync(spot, 3)
	end)
	if player.Character == character and humanoid.Health > 0 then
		character:PivotTo(CFrame.lookAt(spot, spot - out))
		Kit.toast(player, "Here is your room. Sweet dreams!")
	end
end

uses.hotel = {
	action = "Get a room",
	object = "Reception",
	distance = 9,
	wait = 1.5,
	start = function(bell)
		for _, sign in Kit.all(Kit.building(bell), "RoomSign") do
			if sign:GetAttribute("Hotel") then
				local label = sign:FindFirstChildWhichIsA("TextLabel", true)
				table.insert(rooms, { sign = sign, label = if label and label:IsA("TextLabel") then label else nil, number = sign:GetAttribute("Room") or 0, guest = nil })
			end
		end
		table.sort(rooms, function(a, b)
			return a.number < b.number
		end)
	end,
	run = function(player, bell)
		Kit.fx("ding", bell, 12, 60)
		local old = roomOf(player)
		local new = old == nil
		local mine: Room
		if old then
			mine = old
		else
			local free: { Room } = {}
			for _, one in rooms do
				if not one.guest then
					table.insert(free, one)
				end
			end
			if #free == 0 then
				Kit.toast(player, "We are full tonight. Please come back later!")
				return
			end
			mine = free[math.random(#free)]
			setGuest(mine, player)
			Items.lose(player, "Room key")
			Items.give(player, "Room key", { Room = mine.number })
		end
		local title = (if new then "Welcome! You have room " else "Your room is ") .. mine.number .. ", floor " .. math.floor(mine.number / 100) .. "."
		local options = { "Take me to my room", "I will walk there" }
		if not new then
			table.insert(options, "I am leaving. Thank you!")
		end
		Kit.ask(player, "choose", { title = title, options = options }, #options, bell, function(choice)
			if mine.guest ~= player then
				return
			end
			if choice == 1 then
				takeToRoom(player, mine)
			elseif choice == 2 then
				Kit.toast(player, "The lifts are here in the lobby. Your name is on the door.")
			else
				setGuest(mine, nil)
				Items.lose(player, "Room key")
				Kit.toast(player, "Goodbye! We hope you slept well.")
			end
		end)
	end,
}

Players.PlayerRemoving:Connect(function(player)
	local room = roomOf(player)
	if room then
		setGuest(room, nil)
	end
end)

return Airport
