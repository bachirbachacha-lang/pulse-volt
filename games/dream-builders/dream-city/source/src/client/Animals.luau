--!strict
-- DREAM CITY: brings the animals to life. They walk around, eat, look at you, and a pet follows its friend.
-- Everything is worked out from the clock, so every player sees the same zebra in the same place.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Fx = require(script.Parent.Fx)
local Rides = require(script.Parent.Rides)
local Ui = require(script.Parent.Ui)
local Remotes = city.Remotes

local Animals = {}

local WALK = 8 -- seconds for one little walk and one rest

-- a number between 0 and 1 that looks random but is the same on every device
local function dice(seed: number, n: number): number
	local x = math.sin(seed * 12.9898 + (n % 4096) * 78.233) * 43758.5453
	return x - math.floor(x)
end

local function soft(u: number): number
	local x = math.clamp(u, 0, 1)
	return x * x * (3 - 2 * x)
end

type Part = { part: BasePart, home: CFrame, kind: string, pivot: Vector3, side: number }
type Animal = {
	body: BasePart,
	back: CFrame, -- turns the world so that the animal stands at 0,0,0 and looks along -Z
	home: CFrame,
	parts: { Part },
	neck: Vector3,
	leg: number,
	seed: number,
}

local KINDS: { [string]: string } = { LegA = "legA", LegB = "legB", Foot = "legA", AnimalHead = "head", AnimalTail = "tail", Flipper = "wing" }

local function animalOf(body: BasePart, group: Instance): Animal
	local home = Rides.homeOf(body)
	local ground = home.Position.Y - body.Size.Y / 2
	local found: { BasePart } = {}
	for _, part in group:GetDescendants() do
		if part:IsA("BasePart") then
			table.insert(found, part)
			local place = Rides.homeOf(part)
			-- the lowest point of the feet is the ground. A leg may lie on its side (a round one), so look at all three edges.
			local half = part.Size / 2
			local low = math.abs(place.XVector.Y) * half.X + math.abs(place.YVector.Y) * half.Y + math.abs(place.ZVector.Y) * half.Z
			ground = math.min(ground, place.Position.Y - low)
		end
	end
	local look = home.LookVector * Vector3.new(1, 0, 1)
	local foot = Vector3.new(home.Position.X, ground, home.Position.Z)
	local stand = CFrame.lookAt(foot, foot + (if look.Magnitude > 0.1 then look.Unit else Vector3.new(0, 0, -1)))
	local animal: Animal = { body = body, back = stand:Inverse(), home = stand, parts = {}, neck = Vector3.new(0, body:GetAttribute("NeckY") or 2, body:GetAttribute("NeckZ") or 0), leg = 1, seed = foot.X * 0.731 + foot.Z * 0.377 }
	-- the pieces of one leg (thigh, knee, shin, hoof), of the tail and of a wing turn together, around the top of the highest piece
	local function limb(kind: string, at: Vector3): string
		return kind .. (if kind == "tail" then "" else (if at.X < 0 then "-" else "+") .. (if kind == "wing" then "" elseif at.Z < 0 then "-" else "+"))
	end
	local tops: { [string]: Vector3 } = {}
	for _, part in found do
		local kind = KINDS[part.Name]
		if kind and kind ~= "head" then
			local place, half = animal.back * Rides.homeOf(part), part.Size / 2
			local high = place.Position.Y + math.abs(place.XVector.Y) * half.X + math.abs(place.YVector.Y) * half.Y + math.abs(place.ZVector.Y) * half.Z
			local key = limb(kind, place.Position)
			if not tops[key] or high > tops[key].Y then
				tops[key] = Vector3.new(place.Position.X, high, place.Position.Z)
			end
		end
	end
	for _, part in found do
		local place = animal.back * Rides.homeOf(part)
		local kind = KINDS[part.Name] or "body"
		local pivot = place.Position
		if kind ~= "body" and kind ~= "head" then
			pivot = tops[limb(kind, pivot)]
			if kind == "tail" then
				pivot = Vector3.new(0, pivot.Y, pivot.Z - 0.3)
			elseif kind ~= "wing" then
				animal.leg = math.max(animal.leg, pivot.Y)
			end
		end
		table.insert(animal.parts, { part = part, home = animal.back * Rides.homeOf(part), kind = kind, pivot = pivot, side = if place.Position.X < 0 then -1 else 1 })
	end
	return animal
end

type Pose = { place: CFrame, step: number, pace: number, nod: number, turn: number, wag: number, flap: number }
local function show(animal: Animal, pose: Pose, all: boolean)
	local parts, places = {}, {}
	for _, one in animal.parts do
		local moving = one.kind == "head" or one.kind == "tail" or one.kind == "wing"
		if all or moving then
			local turn: CFrame?
			local pivot = one.pivot
			if one.kind == "head" then
				turn = CFrame.Angles(0, pose.turn, 0) * CFrame.Angles(pose.nod, 0, 0)
				pivot = animal.neck
			elseif one.kind == "tail" then
				turn = CFrame.Angles(0, pose.wag, 0)
			elseif one.kind == "wing" then
				turn = CFrame.Angles(0, 0, one.side * pose.flap)
			elseif one.kind ~= "body" then
				turn = CFrame.Angles((if one.kind == "legA" then 1 else -1) * 0.55 * pose.pace * math.sin(pose.step), 0, 0)
			end
			table.insert(parts, one.part)
			if turn then
				table.insert(places, pose.place * CFrame.new(pivot) * turn * CFrame.new(-pivot) * one.home)
			else
				table.insert(places, pose.place * one.home)
			end
		end
	end
	workspace:BulkMoveTo(parts, places, Enum.BulkMoveMode.FireCFrameChanged)
end

-- which way to turn the head to look at you, when you are close and not behind it
local function lookAtMe(place: CFrame, reach: number): number
	local character = Players.LocalPlayer.Character
	local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
	if not root or not root:IsA("BasePart") then
		return 0
	end
	local to = place:PointToObjectSpace(root.Position)
	local far = math.sqrt(to.X * to.X + to.Z * to.Z)
	if far > reach or far < 0.5 then
		return 0
	end
	local angle = math.atan2(-to.X, -to.Z)
	return if math.abs(angle) < 2 then math.clamp(angle, -0.75, 0.75) else 0
end

-- what it does for a moment after you fed it or said hello
local function acting(animal: Animal, t: number): (string?, number)
	local at = animal.body:GetAttribute("ActAt")
	if type(at) ~= "number" or t - at > 2.2 or t < at then
		return nil, 0
	end
	return animal.body:GetAttribute("Act"), t - at
end

local GRAZE: { [string]: number } = { Cow = 0.55, Sheep = 0.6, Goat = 0.6, Zebra = 0.75, Pony = 0.75, Giraffe = 0.3, Flamingo = 0.8, Tortoise = 0.15, Elephant = 0.2, Camel = 0.35 }

function Rides.makers.animal(body, group)
	local animal = animalOf(body, group)
	local roam, kind = body:GetAttribute("Roam") or 0, body:GetAttribute("Kind") or ""
	local slow, hop, waddle, peck = body:GetAttribute("Slow") == true, body:GetAttribute("Hop") == true, body:GetAttribute("Waddle") == true, body:GetAttribute("Peck") == true
	local reach = math.max(16, (body:GetAttribute("Reach") or 8) + 6)
	local stride = 5 / math.max(0.6, animal.leg)
	local small = math.clamp(animal.neck.Y / 3, 0.35, 1.4)
	local turn, lastTime, stood = 0, 0, false
	local told: number?

	local function spot(k: number): Vector3
		local a, r = dice(animal.seed, k) * 2 * math.pi, roam * (0.35 + 0.65 * dice(animal.seed, k + 0.5))
		return Vector3.new(math.cos(a) * r, 0, math.sin(a) * r)
	end

	return {
		part = body,
		reach = 130,
		close = 70,
		move = function(t)
			local dt = math.clamp(t - lastTime, 0, 0.1)
			lastTime = t
			-- a little walk to the next spot, then a rest
			local k, u = math.floor(t / WALK), t % WALK
			local a, b = spot(k - 1), spot(k)
			local way = b - a
			local walkFor = if slow then 7.4 else math.min(5.2, 1.2 + way.Magnitude / 1.6)
			local walking = roam > 0 and u < walkFor
			local f = soft(u / walkFor)
			local offset = if roam > 0 then a:Lerp(b, f) else Vector3.zero
			local before = a - spot(k - 2)
			local old = math.atan2(-before.X, -before.Z)
			local new = math.atan2(-way.X, -way.Z)
			local head = if roam > 0 then old + ((new - old + math.pi) % (2 * math.pi) - math.pi) * soft(u / 0.9) else 0
			local pace = if walking then math.sin(math.pi * math.clamp(u / walkFor, 0, 1)) else 0
			local walked = way.Magnitude * f * stride

			local up, roll, nod, wag, flap = 0, 0, 0.05 * math.sin(t * 1.3 + animal.seed), 0.35 * math.sin(t * 2.6 + animal.seed) * math.max(0, math.sin(t * 0.5 + animal.seed)), 0
			if walking then
				if hop then
					up = math.abs(math.sin(walked)) * 0.55 * small
				elseif waddle then
					roll = 0.13 * pace * math.sin(walked)
				end
			else
				local rest = (u - walkFor) / math.max(0.5, WALK - walkFor)
				local graze = GRAZE[kind]
				if peck then
					nod = if math.floor(t * 2.6) % 5 < 2 then -0.9 * math.abs(math.sin(t * 2.6 * math.pi)) else nod
				elseif graze and dice(animal.seed, k + 0.25) < 0.55 then
					nod = -graze * soft(rest * 4) * soft((1 - rest) * 4) + 0.04 * math.sin(t * 5)
				end
			end
			local place = animal.home * CFrame.new(offset) * CFrame.Angles(0, head, 0)
			-- monkeys and rabbits that stay in one place jump up now and then
			if hop and roam == 0 and dice(animal.seed, math.floor(t / 1.1)) < 0.22 then
				up = math.sin(math.pi * (t / 1.1 % 1)) * 0.7 * small
			end

			local what, age = acting(animal, t)
			if what then
				local fade = 1 - soft((age - 1.4) / 0.8)
				if what == "eat" then
					nod = -0.35 * fade * math.abs(math.sin(age * 5))
				elseif what == "roar" then
					nod = 0.35 * fade
				elseif what == "spray" then
					nod = 0.5 * fade * soft(age / 0.4)
				else
					up = math.abs(math.sin(age * 5.2)) * 0.8 * small * fade
				end
				wag, flap = 0.6 * math.sin(t * 15), 0.9 * fade * math.abs(math.sin(age * 11))
				local when = body:GetAttribute("ActAt")
				if told ~= when and age > 0.35 then
					told = when
					local nose = (place * CFrame.new(animal.neck + Vector3.new(0, small, -3 * small))).Position
					if what == "spray" then
						Fx.at(nose + Vector3.new(0, 2, 0), "splash", 60)
					elseif what == "roar" then
						Fx.sound(body, "wind", 0.5, 4)
					end
				end
			end

			local want = lookAtMe(place, reach)
			turn += (want - turn) * math.min(1, 3 * dt)
			local all = walking or up > 0 or not stood
			stood = not walking and up == 0
			show(animal, { place = place * CFrame.new(0, up, 0) * CFrame.Angles(0, 0, roll), step = walked, pace = pace, nod = nod, turn = turn, wag = wag, flap = flap }, all)
		end,
	}
end

-- a pet at home does the same as the other animals
Rides.makers.pet = Rides.makers.animal

-- Pets that are out with somebody ------------------------------------------------------------------------
type Friend = { name: string, model: Instance, animal: Animal, kind: string, hop: boolean, waddle: boolean, stride: number, at: Vector3?, heading: number, ground: number, looked: number, step: number }
local friends: { [Player]: Friend } = {}

local function meetUp(name: string): Friend?
	local shelf = city:FindFirstChild("Pets")
	local copy = if shelf then shelf:FindFirstChild(name) else nil
	if not copy then
		return nil
	end
	local model = copy:Clone()
	local body: BasePart?
	for _, part in model:GetDescendants() do
		if part:IsA("BasePart") and part:GetAttribute("IsBody") then
			body = part
		end
	end
	if not body then
		return nil
	end
	local animal = animalOf(body, model)
	model.Parent = workspace
	return {
		name = name,
		model = model,
		animal = animal,
		kind = body:GetAttribute("Kind") or "",
		hop = body:GetAttribute("Hop") == true,
		waddle = body:GetAttribute("Waddle") == true,
		stride = 5 / math.max(0.6, animal.leg),
		at = nil,
		heading = 0,
		ground = 0,
		looked = 0,
		step = 0,
	}
end

-- walks a little behind its friend, on the right side
local function follow(one: Friend, root: BasePart, t: number, dt: number): Pose
	if one.kind == "Parrot" then
		-- a parrot sits on the shoulder
		return { place = root.CFrame * CFrame.new(1.35, 1.05, 0), step = 0, pace = 0, nod = 0.1 * math.sin(t * 3), turn = 0.4 * math.sin(t * 0.9), wag = 0, flap = 0 }
	end
	local goal = (root.CFrame * CFrame.new(3.2, 0, 2.6)).Position
	local from = one.at or Vector3.new(goal.X, goal.Y - 3, goal.Z)
	if (from - goal).Magnitude > 60 then
		from = Vector3.new(goal.X, goal.Y - 3, goal.Z)
	end
	local aim = Vector3.new(goal.X, from.Y, goal.Z)
	local now = if (aim - from).Magnitude > 1.2 then from:Lerp(aim, 1 - math.exp(-3.4 * dt)) else from
	if t - one.looked > 0.12 or t < one.looked or math.abs(now.Y - goal.Y) > 12 then
		one.looked = t
		local rays = RaycastParams.new()
		rays.FilterDescendantsInstances = { one.model, root.Parent :: any }
		local hit = workspace:Raycast(Vector3.new(now.X, goal.Y + 3, now.Z), Vector3.new(0, -16, 0), rays)
		-- in the water it swims next to you
		one.ground = if hit then hit.Position.Y - (if hit.Material == Enum.Material.Water then 0.8 else 0) else goal.Y - 3
	end
	local gone = (now - from) * Vector3.new(1, 0, 1)
	local pace = gone.Magnitude / math.max(dt, 1e-3)
	if pace > 1 then
		local want = math.atan2(-gone.X, -gone.Z)
		one.heading += ((want - one.heading + math.pi) % (2 * math.pi) - math.pi) * math.min(1, 9 * dt)
	end
	one.step += gone.Magnitude * one.stride
	local at = Vector3.new(now.X, now.Y + (one.ground - now.Y) * math.min(1, 14 * dt), now.Z)
	one.at = at
	local quick = math.min(1, pace / 7)
	local up = if one.hop then math.abs(math.sin(one.step * 0.5)) * 0.8 * quick else 0
	local place = CFrame.new(at) * CFrame.Angles(0, one.heading, 0) * CFrame.new(0, up, 0) * CFrame.Angles(0, 0, if one.waddle then 0.14 * quick * math.sin(one.step) else 0)
	return { place = place, step = one.step, pace = quick, nod = 0.05 * math.sin(t * 2), turn = lookAtMe(place, 20), wag = 0.5 * math.sin(t * 13), flap = if one.waddle then 0.5 * quick * math.abs(math.sin(one.step)) else 0 }
end

local function sayBye(player: Player)
	local one = friends[player]
	friends[player] = nil
	if one then
		one.model:Destroy()
	end
end

-- a button to send your pet back home
local button: TextButton?
local function showButton(name: string?)
	if button then
		button:Destroy()
		button = nil
	end
	if name then
		button = Ui.button(Ui.screen, name .. ": go home", UDim2.new(0, 12, 0.5, 34), UDim2.fromOffset(130, 40), function()
			Remotes.Ask:FireServer("pet home")
		end, { BackgroundColor3 = Ui.look.card })
	end
end

function Animals.start()
	local me = Players.LocalPlayer
	task.spawn(function()
		while true do
			for _, player in Players:GetPlayers() do
				local name: string? = player:GetAttribute("Pet")
				local one = friends[player]
				if (if one then one.name else nil) ~= name then
					sayBye(player)
					local fresh = if name then meetUp(name) else nil
					if fresh then
						friends[player] = fresh
					end
					if player == me then
						showButton(name)
					end
				end
			end
			task.wait(0.3)
		end
	end)
	Players.PlayerRemoving:Connect(sayBye)
	local last = 0
	RunService.PreSimulation:Connect(function()
		local t = Clock.now()
		local dt = math.clamp(t - last, 0, 0.1)
		last = t
		for player, one in friends do
			local character = player.Character
			local root = if character then character:FindFirstChild("HumanoidRootPart") else nil
			if root and root:IsA("BasePart") then
				show(one.animal, follow(one, root, t, dt), true)
			end
		end
	end)
end

return Animals
