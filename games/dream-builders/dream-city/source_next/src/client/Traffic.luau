--!strict
-- DREAM CITY: draws the cars that drive by themselves. The server says when a car goes or stops, this device works out where it is.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Roads = require(city.Roads)
local Fx = require(script.Parent.Fx)
local Quality = require(script.Parent.Quality)

local Traffic = {}

type Wheel = { weld: Weld, base: CFrame, radius: number }
type Body = { kind: string, model: Model, root: BasePart, high: number, wheels: { Wheel }, lamp: SpotLight? }
type Auto = { route: Roads.Route, kind: string, colour: Color3, motion: Roads.Motion?, coming: { Roads.Motion }, slip: number, body: Body?, far: number, turned: number, lean: number }

local LATE = 0.25 -- a quarter of a second behind the server, so a message is nearly always there in time
local AXLES = { Saloon = 10.9, Taxi = 10.9, Small = 7.8, Family = 10.8, Van = 13.2, Pickup = 12.6 }

local autos: { [Instance]: Auto } = {}
local garage: { [string]: { Body } } = {}
local folder: Folder

-- one car, ready to drive: all parts hang on one root, so only the root has to be moved
local function build(kind: string): Body?
	local plan = city:FindFirstChild("TrafficCars")
	local model = if plan then plan:FindFirstChild(kind) else nil
	if not (model and model:IsA("Model")) then
		return nil
	end
	local copy = model:Clone()
	local root = copy:FindFirstChild("Root")
	if not (root and root:IsA("BasePart")) then
		return nil
	end
	local high = root.Position.Y -- the plan stands on the height 0
	local wheels: { Wheel } = {}
	for _, part in copy:GetChildren() do
		if part:IsA("BasePart") and part ~= root then
			local weld = Instance.new("Weld")
			weld.Part0, weld.Part1 = root, part
			weld.C0 = root.CFrame:ToObjectSpace(part.CFrame)
			weld.Parent = part
			part.Anchored, part.Massless = false, true
			part.CanCollide, part.CanTouch, part.CanQuery = false, false, false
			local corner = part.Name:match("^Hub_(%a%a)$") or part.Name:match("^Wheel_(%a%a)$")
			local tyre = if corner then copy:FindFirstChild("Wheel_" .. corner) else nil
			if tyre == part then
				-- the tyre turns around its middle
				local middle = root.CFrame:ToObjectSpace(CFrame.new(part.Position) * root.CFrame.Rotation)
				table.insert(wheels, { weld = weld, base = middle, radius = part.Size.Y / 2 })
				weld.C0 = middle
				weld.C1 = (root.CFrame * middle):ToObjectSpace(part.CFrame):Inverse()
			elseif tyre and tyre:IsA("BasePart") then
				-- and everything else on this wheel hangs on the tyre
				weld.Part0, weld.C0 = tyre, tyre.CFrame:ToObjectSpace(part.CFrame)
			end
		end
	end
	root.Anchored, root.CanCollide, root.CanQuery, root.CanTouch = true, true, true, false
	local lamp = Instance.new("SpotLight")
	lamp.Face, lamp.Angle, lamp.Range, lamp.Brightness, lamp.Shadows, lamp.Enabled = Enum.NormalId.Front, 62, 44, 2.4, false, false
	lamp.Color = Color3.fromRGB(255, 240, 214)
	lamp.Parent = root
	copy.Name = "City Car"
	return { kind = kind, model = copy, root = root, high = high, wheels = wheels, lamp = lamp }
end

local function take(auto: Auto): Body?
	local list = garage[auto.kind]
	local body = if list then table.remove(list) else nil
	body = body or build(auto.kind)
	if body then
		for _, part in body.model:GetChildren() do
			if part.Name == "Paint" and part:IsA("BasePart") then
				part.Color = auto.colour
			end
		end
	end
	return body
end

local function away(auto: Auto)
	local body = auto.body
	if body then
		auto.body = nil
		body.model.Parent = nil
		garage[body.kind] = garage[body.kind] or {}
		table.insert(garage[body.kind], body)
	end
end

-- a message says what a car does from a certain moment on. Until then it goes on as before
local function follow(auto: Auto, now: number)
	while auto.coming[1] and now >= auto.coming[1].t do
		local new = table.remove(auto.coming, 1) :: Roads.Motion
		local old = auto.motion
		if old then
			-- the message was late: do not jump, catch up slowly
			local by = Roads.motion(old, now) + auto.slip - Roads.motion(new, now)
			by = (by + auto.route.length / 2) % auto.route.length - auto.route.length / 2
			auto.slip = if math.abs(by) < 12 then by else 0
		end
		auto.motion = new
	end
end

local function draw(auto: Auto, now: number, step: number)
	follow(auto, now)
	local motion, body = auto.motion, auto.body
	if not (motion and body) then
		return
	end
	auto.slip *= math.max(0, 1 - 2.5 * step)
	local s, v = Roads.motion(motion, now)
	local place = Roads.place(auto.route, s + auto.slip, (AXLES :: any)[auto.kind] or 10)
	-- the nose goes down a little when it brakes and up when it drives off
	local push = if v == motion.goal then 0 elseif motion.goal > v then motion.a else -motion.a
	auto.lean += (math.clamp(push * 0.0011, -0.022, 0.014) - auto.lean) * math.min(1, step * 5)
	body.root.CFrame = place * CFrame.new(0, body.high, 0) * CFrame.Angles(auto.lean, 0, 0)
	if auto.far < 150 and #body.wheels > 0 then
		auto.turned += v * step
		for _, wheel in body.wheels do
			wheel.weld.C0 = wheel.base * CFrame.Angles(-(auto.turned / wheel.radius) % (2 * math.pi), 0, 0)
		end
	end
end

-- which cars are close enough to be drawn
local function choose(now: number)
	local camera = Workspace.CurrentCamera
	if not camera then
		return
	end
	local eye = camera.CFrame.Position
	local most, reach = 12, 430
	if not Quality.full() then
		most, reach = 5, 260
	end
	local list = {}
	for _, auto in autos do
		if auto.motion then
			follow(auto, now)
			local s = Roads.motion(auto.motion, now)
			local x, z = Roads.at(auto.route, s)
			auto.far = (Vector3.new(x, 0, z) - eye).Magnitude
			table.insert(list, auto)
		end
	end
	table.sort(list, function(a, b)
		return a.far < b.far
	end)
	local night = Clock.isNight(Clock.hour())
	for i, auto in list do
		-- a car that is drawn already may be a little further away, so it does not come and go at the border
		if i <= most and auto.far < reach + (if auto.body then 40 else 0) then
			if not auto.body then
				local body = take(auto)
				if body then
					auto.body = body
					draw(auto, now, 0)
					body.model.Parent = folder
				end
			end
			if auto.body and auto.body.lamp then
				auto.body.lamp.Enabled = night and i <= 4
			end
		elseif auto.body then
			away(auto)
		end
	end
end

function Traffic.start()
	if not Config.Traffic then
		return
	end
	local new = Instance.new("Folder")
	new.Name = "DreamTraffic"
	new.Parent = Workspace
	folder = new
	local states = city:WaitForChild("TrafficNow", 60)
	if not states then
		return
	end
	local function add(state: Instance)
		local r, kind = state:GetAttribute("Route"), state:GetAttribute("Kind")
		local route = if type(r) == "number" then Roads.routes[r] else nil
		if not route or type(kind) ~= "string" then
			return
		end
		local auto: Auto = { route = route, kind = kind, colour = Color3.fromHex(tostring(state:GetAttribute("Colour") or "ffffff")), motion = Roads.read(state:GetAttribute("Motion")), coming = {}, slip = 0, body = nil, far = 0, turned = 0, lean = 0 }
		autos[state] = auto
		state:GetAttributeChangedSignal("Motion"):Connect(function()
			local fresh = Roads.read(state:GetAttribute("Motion"))
			if fresh then
				table.insert(auto.coming, fresh)
			end
		end)
		-- somebody stands in the way
		state:GetAttributeChangedSignal("Beep"):Connect(function()
			if auto.body and auto.far < 200 then
				Fx.run("horn", auto.body.root)
			end
		end)
	end
	for _, state in states:GetChildren() do
		add(state)
	end
	states.ChildAdded:Connect(add)
	task.spawn(function()
		while true do
			choose(Clock.elapsed() - LATE)
			task.wait(0.4)
		end
	end)
	RunService.PreRender:Connect(function(step: number)
		local now = Clock.elapsed() - LATE
		for _, auto in autos do
			if auto.body then
				draw(auto, now, step)
			end
		end
	end)
end

return Traffic
