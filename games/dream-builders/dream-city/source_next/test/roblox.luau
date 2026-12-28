--!nocheck
-- A pretend Roblox for testing without Studio. It loads a real place file and runs the real scripts in it.
-- * one server and any number of players, each with their own copy of the world: what a device changes stays on that device
-- * every class, property, function and event name is checked against Roblox's own official API list
-- * time is pretend too, so a whole day passes in seconds
-- What it cannot do: real physics, real graphics, real animations. Those need Studio.
local fs, serde, luau, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/luau"), require("@lune/roblox")
local V3, CF, C3, E = rb.Vector3, rb.CFrame, rb.Color3, rb.Enum
local api = serde.decode("json", fs.readFile("test/api.json"))
local NIL = table.freeze({})
local robloxTypeof = typeof

-- the official list, with everything a class inherits
local classes = {}
local function class(name)
	local c = classes[name]
	if c then
		return c
	end
	local raw = api[name]
	if not raw then
		return nil
	end
	local up = if raw.s ~= "<<<ROOT>>>" then class(raw.s) else nil
	c = { name = name, up = up, members = if up then table.clone(up.members) else {}, is = if up then table.clone(up.is) else {}, creatable = raw.nc == 0 and raw.sv == 0 }
	for k, v in raw.m do
		v.name, v.class = k, name
		c.members[k] = v
	end
	c.is[name] = true
	classes[name] = c
	return c
end

-- values a new thing has when a script reads something it never set
local D = {
	Instance = { Archivable = true },
	BasePart = { Anchored = false, CanCollide = true, CanTouch = true, CanQuery = true, CastShadow = true, Massless = false, Transparency = 0, Reflectance = 0, Size = V3.new(4, 1.2, 2), CFrame = CF.new(), Color = C3.fromRGB(163, 162, 165), Material = E.Material.Plastic, LocalTransparencyModifier = 0, AssemblyLinearVelocity = V3.zero, AssemblyAngularVelocity = V3.zero, CollisionGroup = "Default" },
	Part = { Shape = E.PartType.Block },
	Humanoid = { SeatPart = NIL, Health = 100, MaxHealth = 100, WalkSpeed = 16, JumpPower = 50, JumpHeight = 7.2, HipHeight = 2, Sit = false, PlatformStand = false, Jump = false, AutoRotate = true, MoveDirection = V3.zero, RigType = E.HumanoidRigType.R15, UseJumpPower = true, DisplayDistanceType = E.HumanoidDisplayDistanceType.Viewer, FloorMaterial = E.Material.Plastic, NameDisplayDistance = 100, HealthDisplayDistance = 100, DisplayName = "", EvaluateStateMachine = true, BreakJointsOnDeath = true, RequiresNeck = true },
	Light = { Enabled = true, Brightness = 1, Shadows = false, Color = C3.new(1, 1, 1) },
	PointLight = { Range = 8 },
	SpotLight = { Range = 16, Angle = 90, Face = E.NormalId.Front },
	Sound = { Volume = 0.5, PlaybackSpeed = 1, Looped = false, Playing = false, TimePosition = 0, IsPlaying = false, IsLoaded = true, SoundId = "", TimeLength = 1 },
	ParticleEmitter = { Enabled = true, Rate = 20 },
	ProximityPrompt = { Enabled = true, HoldDuration = 0, MaxActivationDistance = 10, RequiresLineOfSight = true, ActionText = "Interact", ObjectText = "", KeyboardKeyCode = E.KeyCode.E, GamepadKeyCode = E.KeyCode.ButtonX, Exclusivity = E.ProximityPromptExclusivity.OnePerButton },
	ClickDetector = { MaxActivationDistance = 32 },
	GuiObject = { Visible = true, Size = rb.UDim2.new(), Position = rb.UDim2.new(), AnchorPoint = rb.Vector2.zero, BackgroundTransparency = 0, BackgroundColor3 = C3.fromRGB(163, 162, 165), BorderSizePixel = 1, ZIndex = 1, LayoutOrder = 0, Rotation = 0, ClipsDescendants = false, Active = false, AutomaticSize = E.AutomaticSize.None, Interactable = true, SizeConstraint = E.SizeConstraint.RelativeXY },
	TextLabel = { Text = "Label", TextColor3 = C3.new(0, 0, 0), TextTransparency = 0, TextScaled = false, TextWrapped = false, TextSize = 8, TextXAlignment = E.TextXAlignment.Center, TextYAlignment = E.TextYAlignment.Center, RichText = false, TextStrokeTransparency = 1, MaxVisibleGraphemes = -1, LineHeight = 1 },
	TextButton = { Text = "Button", TextColor3 = C3.new(0, 0, 0), TextTransparency = 0, TextScaled = false, TextWrapped = false, TextSize = 8, AutoButtonColor = true, TextXAlignment = E.TextXAlignment.Center, TextYAlignment = E.TextYAlignment.Center, Modal = false, RichText = false, LineHeight = 1 },
	ImageLabel = { Image = "", ImageColor3 = C3.new(1, 1, 1), ImageTransparency = 0 },
	ScrollingFrame = { CanvasPosition = rb.Vector2.zero, CanvasSize = rb.UDim2.new(0, 0, 2, 0), ClipsDescendants = true },
	ScreenGui = { Enabled = true, IgnoreGuiInset = false, DisplayOrder = 0, ResetOnSpawn = true, ZIndexBehavior = E.ZIndexBehavior.Sibling },
	SurfaceGui = { Enabled = true, Face = E.NormalId.Front, PixelsPerStud = 50, SizingMode = E.SurfaceGuiSizingMode.FixedSize, CanvasSize = rb.Vector2.new(800, 600), LightInfluence = 0, ZIndexBehavior = E.ZIndexBehavior.Sibling, ClipsDescendants = true, AlwaysOnTop = false },
	BillboardGui = { Enabled = true, Size = rb.UDim2.new(), StudsOffset = V3.zero, MaxDistance = math.huge, AlwaysOnTop = false },
	UICorner = { CornerRadius = rb.UDim.new(0, 8) },
	UIGradient = { Enabled = true, Rotation = 0, Offset = rb.Vector2.zero },
	UIStroke = { Enabled = true, Thickness = 1, Transparency = 0, Color = C3.new(0, 0, 0) },
	UIPadding = { PaddingLeft = rb.UDim.new(), PaddingRight = rb.UDim.new(), PaddingTop = rb.UDim.new(), PaddingBottom = rb.UDim.new() },
	UIAspectRatioConstraint = { AspectRatio = 1, AspectType = E.AspectType.FitWithinMaxSize, DominantAxis = E.DominantAxis.Width },
	Model = { WorldPivot = CF.new(), PrimaryPart = NIL, Scale = 1, LevelOfDetail = E.ModelLevelOfDetail.Automatic, ModelStreamingMode = E.ModelStreamingMode.Default },
	Weld = { C0 = CF.new(), C1 = CF.new(), Enabled = true, Part0 = NIL, Part1 = NIL },
	Motor6D = { C0 = CF.new(), C1 = CF.new(), Enabled = true, Transform = CF.new(), Part0 = NIL, Part1 = NIL },
	WeldConstraint = { Enabled = true, Part0 = NIL, Part1 = NIL },
	Seat = { Occupant = NIL, Disabled = false },
	VehicleSeat = { Occupant = NIL, Disabled = false, Throttle = 0, Steer = 0, ThrottleFloat = 0, SteerFloat = 0, MaxSpeed = 25, HeadsUpDisplay = true },
	Tool = { Grip = CF.new(), CanBeDropped = true, RequiresHandle = true, Enabled = true, ManualActivationOnly = false, ToolTip = "" },
	Camera = { CFrame = CF.new(0, 10, 20), Focus = CF.new(), FieldOfView = 70, ViewportSize = rb.Vector2.new(1280, 720), CameraType = E.CameraType.Custom, CameraSubject = NIL },
	Attachment = { CFrame = CF.new(), Position = V3.zero, Visible = false },
	Lighting = { ClockTime = 14, Brightness = 2, ExposureCompensation = 0 },
	Workspace = { Gravity = 196.2, DistributedGameTime = 0 },
	IKControl = { Enabled = true, Weight = 1, SmoothTime = 0.05, Priority = 0 },
	SpecialMesh = { Scale = V3.one, Offset = V3.zero },
	Player = { ReplicationFocus = NIL },
	AnimationTrack = { Looped = false, Priority = E.AnimationPriority.Action, IsPlaying = false, Speed = 1, Length = 1 },
	UserInputService = { TouchEnabled = false, KeyboardEnabled = true, MouseEnabled = true, GamepadEnabled = false },
	GuiService = { MenuIsOpen = false, SelectedObject = NIL },
	VectorForce = { Enabled = true, Force = V3.zero },
	Terrain = { WaterTransparency = 0.3 },
	Player = { DisplayName = "", UserId = 1, Character = NIL },
}
local defaults = {}
local function default(name)
	local d = defaults[name]
	if not d then
		local c = class(name)
		d = if c.up then table.clone(default(c.up.name)) else {}
		for k, v in D[name] or {} do
			d[k] = v
		end
		defaults[name] = d
	end
	return d
end
local ZERO = { bool = false, float = 0, int = 0, int64 = 0, double = 0, string = "", Vector3 = V3.zero, Vector2 = rb.Vector2.zero, CFrame = CF.new(), Color3 = C3.new(), UDim = rb.UDim.new(), UDim2 = rb.UDim2.new(), ContentId = "", Content = "" }

local W = {}
W.__index = W
W.NIL = NIL

-- Nodes: one real thing each ------------------------------------------------------------------------
local ids = 0
local function newNode(cls, home)
	ids += 1
	return { id = ids, class = cls, props = { Name = cls }, attrs = {}, tags = {}, children = {}, parent = nil, home = home, over = nil, signals = {}, live = false }
end
local function get(realm, node, name)
	local o = node.over
	if o then
		o = o[realm]
		if o then
			local v = o.props[name]
			if v ~= nil then
				return if v == NIL then nil else v
			end
		end
	end
	local v = node.props[name]
	if v == nil then
		v = default(node.class)[name]
	end
	if v == NIL then
		return nil
	end
	return v
end
W.get = get
local function isA(node, name)
	return classes[node.class].is[name] == true
end
W.isA = isA
-- for the tests: a new thing on the server
function W.make(world, cls, parent, props)
	local node = newNode(cls, nil)
	for k, v in props or {} do
		node.props[k] = v
	end
	W.setParent(world, node, parent)
	return node
end
local function visible(realm, node)
	if realm.isServer then
		return node.home == nil
	end
	local hidden = realm.hidden
	local n = node
	while n do
		if hidden[n] or n.serverOnly or (n.home and n.home ~= realm) then
			return false
		end
		n = n.parent
	end
	return true
end
local function kids(realm, node)
	local list = {}
	if realm.isServer then
		for _, c in node.children do
			if not c.home then
				table.insert(list, c)
			end
		end
	else
		for _, c in node.children do
			if (not c.home or c.home == realm) and not realm.hidden[c] and not c.serverOnly then
				table.insert(list, c)
			end
		end
	end
	return list
end
W.kids = kids
local function descend(realm, node, list)
	list = list or {}
	for _, c in kids(realm, node) do
		table.insert(list, c)
		if #c.children > 0 then
			descend(realm, c, list)
		end
	end
	return list
end
W.descend = descend
local function fullName(node)
	local names = {}
	while node and node.class ~= "DataModel" do
		table.insert(names, 1, node.props.Name)
		node = node.parent
	end
	return table.concat(names, ".")
end
W.fullName = fullName

-- What scripts see -----------------------------------------------------------------------------------------
local nodeOf = setmetatable({}, { __mode = "k" }) -- proxy -> node
local other = setmetatable({}, { __mode = "k" }) -- signals and connections -> their type name
W.nodeOf = nodeOf
local function see(realm, node)
	if node == nil then
		return nil
	end
	local p = realm.proxies[node]
	if not p then
		p = setmetatable({}, realm.meta)
		nodeOf[p] = node
		realm.proxies[node] = p
	end
	return p
end
W.see = see
local function typeOf(v)
	if type(v) == "table" then
		if nodeOf[v] then
			return "Instance"
		end
		return other[v] or "table"
	end
	return robloxTypeof(v)
end
local TweenInfoType = { __index = function(_, k) error(k .. " is not a member of TweenInfo", 2) end }

-- Threads ------------------------------------------------------------------------------------------------------
function W:problem(text, thread)
	-- only the lines of the game's own scripts
	local lines = {}
	for line in (tostring(text) .. "\n" .. (if thread then debug.traceback(thread) else "")):gmatch("[^\n]+") do
		if not line:find("test/roblox") and not line:find("stack traceback") and not line:find("%[C%]") and not table.find(lines, line) then
			table.insert(lines, line)
		elseif #lines == 0 then
			table.insert(lines, (line:gsub("^.-test/roblox:%d+: ", "")))
		end
	end
	local all = table.concat(lines, "\n    ")
	self.count = self.count or {}
	if not self.count[all] then
		self.count[all] = 0
		table.insert(self.errors, all)
	end
	self.count[all] += 1
end
function W:resume(thread, ...)
	local ok, e = coroutine.resume(thread, ...)
	if not ok then
		self:problem(e, thread)
	end
end
function W:spawn(f, ...)
	local thread = if type(f) == "thread" then f else coroutine.create(f)
	local prof = self.prof
	if prof and type(f) == "function" then
		local k = debug.info(f, "s") .. ":" .. debug.info(f, "l")
		local t = os.clock()
		self:resume(thread, ...)
		prof[k] = (prof[k] or 0) + os.clock() - t
		return thread
	end
	self:resume(thread, ...)
	return thread
end
function W:at(when, f, ...)
	self.seq += 1
	local job = { when = when, seq = self.seq, f = f, args = table.pack(...) }
	-- a simple heap
	local h = self.heap
	local i = #h + 1
	h[i] = job
	while i > 1 do
		local up = i // 2
		if h[up].when > job.when or (h[up].when == job.when and h[up].seq > job.seq) then
			h[i], h[up] = h[up], h[i]
			i = up
		else
			break
		end
	end
	return job
end
local function pop(h)
	local top = h[1]
	local n = #h
	h[1] = h[n]
	h[n] = nil
	n -= 1
	local i = 1
	while true do
		local l, r, s = i * 2, i * 2 + 1, i
		if l <= n and (h[l].when < h[s].when or (h[l].when == h[s].when and h[l].seq < h[s].seq)) then
			s = l
		end
		if r <= n and (h[r].when < h[s].when or (h[r].when == h[s].when and h[r].seq < h[s].seq)) then
			s = r
		end
		if s == i then
			break
		end
		h[i], h[s] = h[s], h[i]
		i = s
	end
	return top
end
function W:flush()
	local n = 0
	while #self.later > 0 do
		local list = self.later
		self.later = {}
		for _, job in list do
			if not (type(job[1]) == "thread" and self.cancelled[job[1]]) then
				self:spawn(job[1], table.unpack(job[2], 1, job[2].n))
			end
		end
		n += 1
		if n > 200 then
			self:problem("things keep setting each other off without end")
			self.later = {}
		end
	end
end

-- Signals --------------------------------------------------------------------------------------------------------
local signalMeta = {}
signalMeta.__index = signalMeta
local connMeta = { __index = function(t, k)
	if k == "Connected" then
		return not rawget(t, "gone")
	elseif k == "Disconnect" then
		return function(self)
			self.gone = true
			local i = table.find(self.signal.conns, self)
			if i then
				table.remove(self.signal.conns, i)
			end
		end
	end
	error(tostring(k) .. " is not a member of RBXScriptConnection", 2)
end }
local function signal(world, name)
	local s = setmetatable({ conns = {}, world = world, name = name }, signalMeta)
	other[s] = "RBXScriptSignal"
	return s
end
function signalMeta:Connect(f)
	if type(f) ~= "function" then
		error("Attempt to connect to " .. self.name .. " without a function", 2)
	end
	local c = setmetatable({ f = f, signal = self }, connMeta)
	other[c] = "RBXScriptConnection"
	table.insert(self.conns, c)
	if self.queue then
		local q = self.queue
		self.queue = nil
		for _, args in q do
			self:fire(table.unpack(args, 1, args.n))
		end
	end
	return c
end
function signalMeta:Once(f)
	local c
	c = self:Connect(function(...)
		if not rawget(c, "gone") then
			c:Disconnect()
			f(...)
		end
	end)
	return c
end
function signalMeta:Wait()
	local co = coroutine.running()
	local c
	c = self:Connect(function(...)
		c:Disconnect()
		self.world:spawn(co, ...)
	end)
	return coroutine.yield()
end
function signalMeta:fire(...)
	if #self.conns == 0 then
		return
	end
	local world = self.world
	for _, c in table.clone(self.conns) do
		if world.deferred then
			table.insert(world.later, { function(...)
				if not rawget(c, "gone") then
					c.f(...)
				end
			end, table.pack(...) })
		elseif not rawget(c, "gone") then
			world:spawn(c.f, ...)
		end
	end
end
local function sig(realm, node, name)
	local mine = node.signals[realm]
	if not mine then
		mine = {}
		node.signals[realm] = mine
	end
	local s = mine[name]
	if not s then
		s = signal(realm.world, node.props.Name .. "." .. name)
		mine[name] = s
	end
	return s
end
W.sig = sig
local function fire(realm, node, name, ...)
	local mine = node.signals[realm]
	if mine and mine[name] then
		mine[name]:fire(...)
	end
end
W.fire = fire

-- Changing things -----------------------------------------------------------------------------------------------------
local function put(realm, node, name, value)
	local world = realm.world
	local old = get(realm, node, name)
	if realm.isServer then
		node.props[name] = if value == nil then NIL else value
		for _, c in world.clients do
			local o = node.over and node.over[c]
			local before = if o and o.props[name] ~= nil then o.props[name] else old
			if o then
				o.props[name] = nil
			end
			if before ~= value then
				fire(c, node, "changed:" .. name)
			end
		end
	elseif node.home == realm then
		node.props[name] = if value == nil then NIL else value
	else
		node.over = node.over or {}
		local o = node.over[realm]
		if not o then
			o = { props = {}, attrs = {} }
			node.over[realm] = o
		end
		o.props[name] = if value == nil then NIL else value
	end
	if old ~= value then
		fire(realm, node, "changed:" .. name)
		if (name == "CFrame" or name == "Size") and classes[node.class].is.BasePart then
			world:track(realm, node)
		end
	end
end
W.put = put
W.setProp = put

local WIDE = 32
function W:track(realm, node)
	self.moved[node] = true
	local p = get(realm, node, "CFrame").Position
	local key = p.X // WIDE .. "," .. p.Y // WIDE .. "," .. p.Z // WIDE
	node.cells = node.cells or {}
	local old = node.cells[realm]
	if old ~= key then
		local grid = self.dyn[realm]
		if not grid then
			grid = {}
			self.dyn[realm] = grid
		end
		if old then
			grid[old][node] = nil
		end
		node.cells[realm] = key
		grid[key] = grid[key] or {}
		grid[key][node] = true
	end
end
-- the moving parts near a place
function W:nearMoving(realm, low, high, f)
	for _, r in if realm.isServer then { realm } else { realm, self.server } do
		local grid = self.dyn[r]
		if grid then
			for x = low.X // WIDE - 1, high.X // WIDE + 1 do
				for y = low.Y // WIDE - 1, high.Y // WIDE + 1 do
					for z = low.Z // WIDE - 1, high.Z // WIDE + 1 do
						local set = grid[x .. "," .. y .. "," .. z]
						if set then
							for node in set do
								f(node)
							end
						end
					end
				end
			end
		end
	end
end

local function eachTag(world, node, f)
	for tag in node.tags do
		f(tag)
	end
	for _, c in node.children do
		eachTag(world, c, function(tag)
			f(tag, c)
		end)
	end
end
local function setLive(world, node, live)
	if node.live ~= live then
		node.live = live
		for tag in node.tags do
			local set = world.tagged[tag]
			if live then
				if not set then
					set = { list = {}, has = {} }
					world.tagged[tag] = set
				end
				if not set.has[node] then
					set.has[node] = true
					table.insert(set.list, node)
				end
			elseif set and set.has[node] then
				set.has[node] = nil
				table.remove(set.list, table.find(set.list, node))
			end
			for _, r in world.realms do
				if visible(r, node) then
					local s = r.tagSignals[(if live then "+" else "-") .. tag]
					if s then
						s:fire(see(r, node))
					end
				end
			end
		end
	end
	for _, c in node.children do
		setLive(world, c, live)
	end
end
local function setParent(world, node, parent)
	local old = node.parent
	if old == parent then
		return
	end
	if node.dead then
		error("The Parent property of " .. node.props.Name .. " is locked", 0)
	end
	local up = parent
	while up do
		if up == node then
			error("Attempt to set parent of " .. fullName(node) .. " to " .. fullName(parent) .. " would result in circular reference", 0)
		end
		up = up.parent
	end
	if old then
		if node.live and (not parent or not parent.live) then
			setLive(world, node, false)
		end
		table.remove(old.children, table.find(old.children, node))
		for _, r in world.realms do
			if not node.home or node.home == r then
				fire(r, old, "ChildRemoved", see(r, node))
			end
		end
	end
	node.parent = parent
	if parent then
		table.insert(parent.children, node)
		if parent.live then
			setLive(world, node, true)
		end
		if isA(node, "BasePart") then
			world:track(if node.home then node.home else world.server, node)
		end
		for _, r in world.realms do
			if (not node.home or node.home == r) and visible(r, node) then
				fire(r, parent, "ChildAdded", see(r, node))
				local up2 = parent
				while up2 do
					fire(r, up2, "DescendantAdded", see(r, node))
					up2 = up2.parent
				end
			end
		end
	end
	for _, r in world.realms do
		if not node.home or node.home == r then
			fire(r, node, "AncestryChanged", see(r, node), see(r, parent))
			fire(r, node, "changed:Parent")
		end
	end
end
W.setParent = setParent
local function destroy(world, node)
	if node.dead then
		return
	end
	for _, r in world.realms do
		fire(r, node, "Destroying")
	end
	if node.class == "SeatWeld" or (node.props.Name == "SeatWeld" and node.sitter) then
		world:leave(node.sitter)
	end
	if node.joint then
		for _, side in { "Part0", "Part1" } do
			local p = node.props[side]
			if p and p ~= NIL and p.joints then
				local i = table.find(p.joints, node)
				if i then
					table.remove(p.joints, i)
				end
			end
		end
	end
	setParent(world, node, nil)
	node.dead = true
	for _, c in table.clone(node.children) do
		destroy(world, c)
	end
	for _, r in world.realms do
		local mine = node.signals[r]
		if mine then
			for _, s in mine do
				for _, c in table.clone(s.conns) do
					c.gone = true
				end
				s.conns = {}
			end
		end
	end
end
W.destroy = destroy

-- parts that are fixed together move together
local function place(realm, node, cf, seen)
	seen = seen or { [node] = true }
	put(realm, node, "CFrame", cf)
	for _, j in node.joints or {} do
		local a, b = get(realm, j, "Part0"), get(realm, j, "Part1")
		if a and b and get(realm, j, "Enabled") and visible(realm, j) then
			local far = if a == node then b else a
			if not seen[far] and not get(realm, far, "Anchored") then
				seen[far] = true
				local new
				if j.class == "WeldConstraint" then
					new = if a == node then cf * j.offset else cf * j.offset:Inverse()
				else
					local turn = if j.class == "Motor6D" then get(realm, j, "Transform") else CF.new()
					local joint = get(realm, j, "C0") * turn * get(realm, j, "C1"):Inverse()
					new = if a == node then cf * joint else cf * joint:Inverse()
				end
				place(realm, far, new, seen)
			end
		end
	end
end
W.place = place
local function ownedBy(realm, node)
	local n = node
	while n do
		if n.owner == realm then
			return true
		end
		n = n.parent
	end
	return false
end

local function checkType(world, member, value, what)
	local kind, name = member.t:sub(1, 1), member.t:sub(3)
	local t = typeOf(value)
	if kind == "E" then
		if t == "EnumItem" then
			if tostring(value.EnumType):match("Enum%.(%w+)") ~= name then
				error(what .. " expects Enum." .. name .. ", got " .. tostring(value), 0)
			end
			return value
		elseif t == "string" then
			return (E :: any)[name][value]
		end
		error(what .. " expects Enum." .. name .. ", got " .. t, 0)
	elseif name == "Function" then
		if t ~= "function" then
			error(what .. " expects a function, got " .. t, 0)
		end
	elseif name == "Instances" or name == "Objects" then
		if t ~= "table" then
			error(what .. " expects a list of things, got " .. t, 0)
		end
	elseif kind == "C" then
		if value ~= nil and (t ~= "Instance" or not isA(nodeOf[value], name)) then
			error(what .. " expects " .. name .. ", got " .. (if t == "Instance" then nodeOf[value].class else t), 0)
		end
		return value
	elseif name == "bool" then
		if t ~= "boolean" then
			error(what .. " expects a boolean, got " .. t, 0)
		end
	elseif name == "float" or name == "int" or name == "int64" or name == "double" then
		if t ~= "number" then
			error(what .. " expects a number, got " .. t, 0)
		end
		if value ~= value then
			error(what .. " got nan", 0)
		end
		if name:sub(1, 3) == "int" then
			value = value // 1
		end
	elseif name == "string" or name == "ContentId" or name == "Content" then
		if t == "number" then
			value = tostring(value)
		elseif t ~= "string" then
			error(what .. " expects a string, got " .. t, 0)
		end
	elseif kind == "D" and t ~= name and not (value == nil and name == "PhysicalProperties") then
		if name == "Font" and t == "Font" then
			return value
		end
		error(what .. " expects " .. name .. ", got " .. t, 0)
	end
	return value
end

local ATTRIBUTE = { string = 1, boolean = 1, number = 1, UDim = 1, UDim2 = 1, BrickColor = 1, Color3 = 1, Vector2 = 1, Vector3 = 1, CFrame = 1, NumberSequence = 1, ColorSequence = 1, NumberRange = 1, Rect = 1, Font = 1, EnumItem = 1 }
local function setAttribute(realm, node, name, value)
	if type(name) ~= "string" or name:find("[^%w_]") or #name > 100 or name:sub(1, 3):upper() == "RBX" then
		error("Attribute name " .. tostring(name) .. " is not allowed", 0)
	end
	if value ~= nil and not ATTRIBUTE[typeOf(value)] then
		error(typeOf(value) .. " is not a supported attribute type", 0)
	end
	local function read(r)
		local o = node.over and node.over[r]
		local v = if o then o.attrs[name] else nil
		if v ~= nil then
			return if v == NIL then nil else v
		end
		return node.attrs[name]
	end
	local old = read(realm)
	if realm.isServer then
		local before = {}
		for _, c in realm.world.clients do
			before[c] = read(c)
		end
		node.attrs[name] = value
		for _, c in realm.world.clients do
			local o = node.over and node.over[c]
			if o then
				o.attrs[name] = nil
			end
			if before[c] ~= value then
				fire(c, node, "attribute:" .. name)
				fire(c, node, "AttributeChanged", name)
			end
		end
	elseif node.home == realm then
		node.attrs[name] = value
	else
		node.over = node.over or {}
		node.over[realm] = node.over[realm] or { props = {}, attrs = {} }
		node.over[realm].attrs[name] = if value == nil then NIL else value
	end
	if old ~= value then
		fire(realm, node, "attribute:" .. name)
		fire(realm, node, "AttributeChanged", name)
	end
end
W.setAttribute = setAttribute
local function attribute(realm, node, name)
	local o = node.over and node.over[realm]
	if o and o.attrs[name] ~= nil then
		local v = o.attrs[name]
		return if v == NIL then nil else v
	end
	return node.attrs[name]
end
W.attribute = attribute

-- Sitting --------------------------------------------------------------------------------------------------------------
function W:leave(humanoid)
	local seat = humanoid.seat
	if not seat then
		return
	end
	humanoid.seat = nil
	local s = self.server
	put(s, seat, "Occupant", nil)
	put(s, humanoid, "SeatPart", nil)
	put(s, humanoid, "Sit", false)
	local weld = seat.weld
	seat.weld = nil
	if weld and not weld.dead then
		destroy(self, weld)
	end
	for _, r in self.realms do
		fire(r, humanoid, "Seated", false, nil)
	end
end
function W:sit(seat, humanoid)
	local s = self.server
	if get(s, seat, "Occupant") or get(s, seat, "Disabled") then
		return
	end
	if humanoid.seat then
		self:leave(humanoid)
	end
	local root
	for _, c in humanoid.parent.children do
		if c.props.Name == "HumanoidRootPart" then
			root = c
		end
	end
	if get(s, root, "Anchored") then
		table.insert(self.notes, "somebody sits down while their body is anchored: " .. fullName(seat))
	end
	humanoid.seat = seat
	put(s, seat, "Occupant", humanoid)
	put(s, humanoid, "SeatPart", seat)
	put(s, humanoid, "Sit", true)
	local weld = newNode("Weld", nil)
	weld.props.Name, weld.joint, weld.sitter = "SeatWeld", true, humanoid
	weld.props.Part0, weld.props.Part1 = seat, root
	weld.props.C0, weld.props.C1 = CF.new(0, get(s, seat, "Size").Y / 2, 0), CF.new(0, -1.5, 0)
	seat.joints, root.joints = seat.joints or {}, root.joints or {}
	table.insert(seat.joints, weld)
	table.insert(root.joints, weld)
	seat.weld = weld
	setParent(self, weld, seat)
	place(s, seat, get(s, seat, "CFrame"))
	for _, r in self.realms do
		fire(r, humanoid, "Seated", true, see(r, seat))
	end
end

-- Finding things with rays -------------------------------------------------------------------------------------------------
local CELL = 16
local function box(realm, node)
	local cf, s = get(realm, node, "CFrame"), get(realm, node, "Size")
	local x, y, z, a, b, c, d, e, f, g, h, i = cf:GetComponents()
	return { x, y, z, a, b, c, d, e, f, g, h, i, s.X / 2, s.Y / 2, s.Z / 2, node.class == "Part" and get(realm, node, "Shape") == E.PartType.Ball }
end
local function reach(b)
	return math.abs(b[4]) * b[13] + math.abs(b[5]) * b[14] + math.abs(b[6]) * b[15], math.abs(b[7]) * b[13] + math.abs(b[8]) * b[14] + math.abs(b[9]) * b[15], math.abs(b[10]) * b[13] + math.abs(b[11]) * b[14] + math.abs(b[12]) * b[15]
end
function W:index()
	if self.grid then
		return
	end
	local grid = {}
	self.grid, self.boxes = grid, {}
	self.moved, self.dyn = {}, {}
	for _, node in descend(self.server, self.workspace) do
		if isA(node, "BasePart") and node.class ~= "Terrain" then
			local b = box(self.server, node)
			self.boxes[node] = b
			local ex, ey, ez = reach(b)
			for x = (b[1] - ex) // CELL, (b[1] + ex) // CELL do
				for y = (b[2] - ey) // CELL, (b[2] + ey) // CELL do
					for z = (b[3] - ez) // CELL, (b[3] + ez) // CELL do
						local k = V3.new(x, y, z)
						local key = x .. "," .. y .. "," .. z
						local L = grid[key]
						if not L then
							L = {}
							grid[key] = L
						end
						table.insert(L, node)
					end
				end
			end
		end
	end
end
-- how far along the ray the box is hit (nil when missed). Inside a box counts as a miss, like in Roblox.
local function hitBox(b, ox, oy, oz, dx, dy, dz)
	local px, py, pz = ox - b[1], oy - b[2], oz - b[3]
	if b[16] then
		-- a round ball
		local r = b[13]
		local aa, bb, cc = dx * dx + dy * dy + dz * dz, px * dx + py * dy + pz * dz, px * px + py * py + pz * pz - r * r
		local q = bb * bb - aa * cc
		if q < 0 or cc < 0 then
			return nil
		end
		local t = (-bb - math.sqrt(q)) / aa
		if t < 0 or t > 1 then
			return nil
		end
		return t, V3.new(px + dx * t, py + dy * t, pz + dz * t) / r
	end
	local near, far, axis, sign = -math.huge, math.huge, 0, 0
	for k = 0, 2 do
		local r1, r2, r3 = b[4 + k], b[7 + k], b[10 + k]
		local o, d, h = px * r1 + py * r2 + pz * r3, dx * r1 + dy * r2 + dz * r3, b[13 + k]
		if math.abs(d) < 1e-9 then
			if math.abs(o) > h then
				return nil
			end
		else
			local t1, t2 = (-h - o) / d, (h - o) / d
			if t1 > t2 then
				t1, t2 = t2, t1
			end
			if t1 > near then
				near, axis, sign = t1, k, if d > 0 then -1 else 1
			end
			far = math.min(far, t2)
			if near > far then
				return nil
			end
		end
	end
	if near < 0 or near > 1 then
		return nil
	end
	return near, V3.new(b[4 + axis], b[7 + axis], b[10 + axis]) * sign
end
function W:raycast(realm, origin, direction, params)
	self.rays = (self.rays or 0) + 1
	self:index()
	local ox, oy, oz, dx, dy, dz = origin.X, origin.Y, origin.Z, direction.X, direction.Y, direction.Z
	local best, bestT, bestN = nil, math.huge, nil
	local seen = {}
	local filter, include = if params then params.FilterDescendantsInstances else {}, params and params.FilterType == E.RaycastFilterType.Include
	local roots = {}
	for _, p in filter or {} do
		roots[nodeOf[p]] = true
	end
	local function allowed(node)
		if not get(realm, node, "CanQuery") or (params and params.RespectCanCollide and not get(realm, node, "CanCollide")) or not visible(realm, node) or not node.live then
			return false
		end
		if next(roots) then
			local n, inside = node, false
			while n do
				if roots[n] then
					inside = true
					break
				end
				n = n.parent
			end
			return inside == (include == true)
		end
		return not include
	end
	local function try(node, b)
		if seen[node] then
			return
		end
		seen[node] = true
		local t, n = hitBox(b, ox, oy, oz, dx, dy, dz)
		if t and t < bestT and allowed(node) then
			best, bestT, bestN = node, t, n
		end
	end
	local to = origin + direction
	self:nearMoving(realm, origin:Min(to), origin:Max(to), function(node)
		if node.live and not seen[node] then
			try(node, box(realm, node))
		end
	end)
	local steps = math.max(1, math.ceil(direction.Magnitude / (CELL / 4)))
	local last
	for i = 0, steps do
		local t = i / steps
		local cx, cy, cz = (ox + dx * t) // CELL, (oy + dy * t) // CELL, (oz + dz * t) // CELL
		local key = cx .. "," .. cy .. "," .. cz
		if key ~= last then
			last = key
			for _, node in self.grid[key] or {} do
				if not self.moved[node] then
					try(node, self.boxes[node])
				end
			end
		end
	end
	-- the real ground and the water: a height for every square of 4 studs. Water counts too, unless the script says that it does not
	if not include then
		local n = if math.abs(dx) + math.abs(dz) < 0.5 then 1 else math.ceil(direction.Magnitude / 1.5)
		local water = not (params and params.IgnoreWater)
		for i = 0, n do
			local t = i / n
			local x, z = ox + dx * t, oz + dz * t
			local h, m = self:groundAt(x, z)
			local s, bed
			if water then
				s, bed = self:waterAt(x, z)
			end
			if n == 1 then
				if h then
					local u = (h - oy) / dy
					if dy < 0 and u >= 0 and u <= 1 and u < bestT then
						bestT, bestN, best = u, V3.yAxis, "ground"
						self.groundMaterial = m
					end
				end
				if s then
					local u = (s - oy) / dy
					if dy < 0 and u >= 0 and u <= 1 and u < bestT then
						bestT, bestN, best = u, V3.yAxis, "water"
					end
				end
				break
			elseif i > 0 and t < bestT then
				local y = oy + dy * t
				if h and y < h then
					bestT, bestN, best = t, V3.yAxis, "ground"
					self.groundMaterial = m
					break
				elseif s and y < s and y > bed and dy < 0 then
					bestT, bestN, best = t, V3.yAxis, "water"
					break
				end
			end
		end
	end
	if not best then
		return nil
	end
	if best == "ground" then
		local result = { Instance = see(realm, self.terrain), Position = origin + direction * bestT, Distance = direction.Magnitude * bestT, Normal = bestN, Material = self.groundMaterial }
		other[result] = "RaycastResult"
		return result
	end
	if best == "water" then
		local result = { Instance = see(realm, self.terrain), Position = origin + direction * bestT, Distance = direction.Magnitude * bestT, Normal = bestN, Material = E.Material.Water }
		other[result] = "RaycastResult"
		return result
	end
	local result = { Instance = see(realm, best), Position = origin + direction * bestT, Distance = direction.Magnitude * bestT, Normal = bestN, Material = get(realm, best, "Material") }
	other[result] = "RaycastResult"
	return result
end
function W:inRadius(realm, centre, radius)
	self:index()
	local found, seen = {}, {}
	local function try(node, b)
		if seen[node] then
			return
		end
		seen[node] = true
		-- how far the point is outside the (turned) box, along each of its three edges
		local px, py, pz = centre.X - b[1], centre.Y - b[2], centre.Z - b[3]
		local x = math.max(0, math.abs(px * b[4] + py * b[7] + pz * b[10]) - b[13])
		local y = math.max(0, math.abs(px * b[5] + py * b[8] + pz * b[11]) - b[14])
		local z = math.max(0, math.abs(px * b[6] + py * b[9] + pz * b[12]) - b[15])
		if b[16] then
			local far = math.max(0, (centre - V3.new(b[1], b[2], b[3])).Magnitude - b[13])
			x, y, z = far, 0, 0
		end
		if x * x + y * y + z * z <= radius * radius and node.live and get(realm, node, "CanQuery") and visible(realm, node) then
			table.insert(found, node)
		end
	end
	self:nearMoving(realm, centre - V3.one * radius, centre + V3.one * radius, function(node)
		if node.live then
			try(node, box(realm, node))
		end
	end)
	for x = (centre.X - radius) // CELL, (centre.X + radius) // CELL do
		for y = (centre.Y - radius) // CELL, (centre.Y + radius) // CELL do
			for z = (centre.Z - radius) // CELL, (centre.Z + radius) // CELL do
				for _, node in self.grid[x .. "," .. y .. "," .. z] or {} do
					if not self.moved[node] then
						try(node, self.boxes[node])
					end
				end
			end
		end
	end
	return found
end

-- Sizes on the screen ----------------------------------------------------------------------------------------------------------
local view = { 1280, 720 } -- the player's screen
local function layout(realm, node)
	-- returns the corner and size in pixels
	if node.class == "ScreenGui" then
		if get(realm, node, "IgnoreGuiInset") then
			return 0, -58, view[1], view[2]
		end
		return 0, 0, view[1], view[2] - 58
	elseif node.class == "SurfaceGui" then
		if get(realm, node, "SizingMode") == E.SurfaceGuiSizingMode.FixedSize then
			local c = get(realm, node, "CanvasSize")
			return 0, 0, c.X, c.Y
		end
		local part = get(realm, node, "Adornee") or node.parent
		local s, k, f = get(realm, part, "Size"), get(realm, node, "PixelsPerStud"), get(realm, node, "Face").Name
		if f == "Top" or f == "Bottom" then
			return 0, 0, s.X * k, s.Z * k
		elseif f == "Left" or f == "Right" then
			return 0, 0, s.Z * k, s.Y * k
		end
		return 0, 0, s.X * k, s.Y * k
	elseif node.class == "BillboardGui" then
		local s = get(realm, node, "Size")
		return 0, 0, s.X.Offset + s.X.Scale * 40, s.Y.Offset + s.Y.Scale * 40
	elseif not isA(node, "GuiObject") or not node.parent then
		return 0, 0, 0, 0
	end
	local px, py, pw, ph = layout(realm, node.parent)
	for _, c in node.parent.children do
		if c.class == "UIPadding" and (not c.home or c.home == realm) then
			local l, r, t, b = get(realm, c, "PaddingLeft"), get(realm, c, "PaddingRight"), get(realm, c, "PaddingTop"), get(realm, c, "PaddingBottom")
			local left, top = l.Scale * pw + l.Offset, t.Scale * ph + t.Offset
			px, py, pw, ph = px + left, py + top, pw - left - r.Scale * pw - r.Offset, ph - top - b.Scale * ph - b.Offset
		end
	end
	if node.parent.class == "ScrollingFrame" then
		py -= get(realm, node.parent, "CanvasPosition").Y
	end
	local s, p, a = get(realm, node, "Size"), get(realm, node, "Position"), get(realm, node, "AnchorPoint")
	local w, h = s.X.Scale * pw + s.X.Offset, s.Y.Scale * ph + s.Y.Offset
	local way = get(realm, node, "SizeConstraint").Name
	if way == "RelativeYY" then
		w = s.X.Scale * ph + s.X.Offset
	elseif way == "RelativeXX" then
		h = s.Y.Scale * pw + s.Y.Offset
	end
	for _, c in node.children do
		if c.class == "UIAspectRatioConstraint" and (not c.home or c.home == realm) then
			local k = get(realm, c, "AspectRatio")
			if w / h > k then
				w = h * k
			else
				h = w / k
			end
		elseif c.class == "UISizeConstraint" and (not c.home or c.home == realm) then
			local m = get(realm, c, "MaxSize") or rb.Vector2.new(math.huge, math.huge)
			w, h = math.min(w, m.X), math.min(h, m.Y)
		end
	end
	-- lists and grids put their things in order
	for _, c in node.parent.children do
		if (c.class == "UIGridLayout" or c.class == "UIListLayout") and (not c.home or c.home == realm) then
			local all = {}
			for i, k in node.parent.children do
				if isA(k, "GuiObject") and get(realm, k, "Visible") then
					table.insert(all, { get(realm, k, "LayoutOrder"), i, k })
				end
			end
			table.sort(all, function(u, v)
				return if u[1] ~= v[1] then u[1] < v[1] else u[2] < v[2]
			end)
			local at = 0
			for i, k in all do
				if k[3] == node then
					at = i
				end
			end
			if c.class == "UIGridLayout" then
				local cell, gap = get(realm, c, "CellSize"), get(realm, c, "CellPadding") or rb.UDim2.fromOffset(5, 5)
				w, h = cell.X.Scale * pw + cell.X.Offset, cell.Y.Scale * ph + cell.Y.Offset
				local gx, gy = gap.X.Scale * pw + gap.X.Offset, gap.Y.Scale * ph + gap.Y.Offset
				local columns = math.max(1, (pw + gx + 0.5) // (w + gx))
				return px + ((at - 1) % columns) * (w + gx), py + ((at - 1) // columns) * (h + gy), w, h
			end
			local gap = get(realm, c, "Padding")
			local step = if gap then gap.Offset + gap.Scale * ph else 0
			local y = py
			for i = 1, at - 1 do
				local k = get(realm, all[i][3], "Size")
				y += k.Y.Scale * ph + k.Y.Offset + step
			end
			local side = get(realm, c, "HorizontalAlignment")
			local x = if side and side.Name == "Center" then px + (pw - w) / 2 elseif side and side.Name == "Right" then px + pw - w else px
			return x, y, w, h
		end
	end
	return px + p.X.Scale * pw + p.X.Offset - a.X * w, py + p.Y.Scale * ph + p.Y.Offset - a.Y * h, w, h
end
W.layout = layout
W.view = view

-- Functions of every class ------------------------------------------------------------------------------------------------------------
local M = {}
function M.IsA(realm, node, name)
	return isA(node, name)
end
local function search(realm, node, name, deep)
	local isServer, hidden = realm.isServer, realm.hidden
	for _, c in node.children do
		if (isServer and not c.home) or (not isServer and (not c.home or c.home == realm) and not hidden[c] and not c.serverOnly) then
			if (if c.over then get(realm, c, "Name") else c.props.Name) == name then
				return c
			end
		end
	end
	if deep then
		for _, c in node.children do
			if #c.children > 0 and ((isServer and not c.home) or (not isServer and (not c.home or c.home == realm) and not hidden[c] and not c.serverOnly)) then
				local found = search(realm, c, name, true)
				if found then
					return found
				end
			end
		end
	end
	return nil
end
function M.FindFirstChild(realm, node, name, deep)
	if type(name) ~= "string" then
		error("Argument 1 missing or nil in FindFirstChild", 0)
	end
	return see(realm, search(realm, node, name, deep))
end
function M.FindFirstChildOfClass(realm, node, name)
	if not class(name) then
		error("no class called " .. tostring(name), 0)
	end
	for _, c in kids(realm, node) do
		if c.class == name then
			return see(realm, c)
		end
	end
	return nil
end
function M.FindFirstChildWhichIsA(realm, node, name, deep)
	if not class(name) then
		error("no class called " .. tostring(name), 0)
	end
	for _, c in if deep then descend(realm, node) else kids(realm, node) do
		if isA(c, name) then
			return see(realm, c)
		end
	end
	return nil
end
function M.FindFirstAncestorOfClass(realm, node, name)
	local n = node.parent
	while n do
		if n.class == name then
			return see(realm, n)
		end
		n = n.parent
	end
	return nil
end
function M.FindFirstAncestorWhichIsA(realm, node, name)
	local n = node.parent
	while n do
		if isA(n, name) then
			return see(realm, n)
		end
		n = n.parent
	end
	return nil
end
function M.FindFirstAncestor(realm, node, name)
	local n = node.parent
	while n do
		if get(realm, n, "Name") == name then
			return see(realm, n)
		end
		n = n.parent
	end
	return nil
end
function M.WaitForChild(realm, node, name, seconds)
	local world = realm.world
	local began, warned = world.time, false
	while true do
		local found = M.FindFirstChild(realm, node, name)
		if found then
			return found
		end
		if seconds and world.time - began >= seconds then
			return nil
		end
		if not warned and world.time - began > 5 then
			warned = true
			table.insert(world.warnings, "Infinite yield possible on " .. fullName(node) .. ":WaitForChild(" .. tostring(name) .. ")")
		end
		world.wait(0)
	end
end
function M.GetChildren(realm, node)
	local list = {}
	for i, c in kids(realm, node) do
		list[i] = see(realm, c)
	end
	return list
end
function M.GetDescendants(realm, node)
	local list = descend(realm, node)
	for i, c in list do
		list[i] = see(realm, c)
	end
	return list
end
M.GetAttribute = attribute
M.SetAttribute = setAttribute
function M.GetAttributes(realm, node)
	local all = table.clone(node.attrs)
	local o = node.over and node.over[realm]
	for k, v in if o then o.attrs else {} do
		all[k] = if v == NIL then nil else v
	end
	return all
end
function M.GetPropertyChangedSignal(realm, node, name)
	local m = classes[node.class].members[name]
	if not m or m.k ~= "P" then
		error(name .. " is not a valid property name.", 0)
	end
	return sig(realm, node, "changed:" .. name)
end
function M.GetAttributeChangedSignal(realm, node, name)
	return sig(realm, node, "attribute:" .. name)
end
function M.IsDescendantOf(realm, node, up)
	local n = node.parent
	local target = up and nodeOf[up]
	while n do
		if n == target then
			return visible(realm, node)
		end
		n = n.parent
	end
	return false
end
function M.IsAncestorOf(realm, node, down)
	return M.IsDescendantOf(realm, nodeOf[down], see(realm, node))
end
function M.GetFullName(_, node)
	return fullName(node)
end
function M.Destroy(realm, node)
	if not realm.isServer and node.home ~= realm then
		table.insert(realm.world.notes, "a device destroys something of the server: " .. fullName(node))
		realm.hidden[node] = true
		return
	end
	destroy(realm.world, node)
end
function M.ClearAllChildren(realm, node)
	for _, c in kids(realm, node) do
		M.Destroy(realm, c)
	end
end
local function copy(realm, node, map)
	local new = newNode(node.class, if realm.isServer then nil else realm)
	map[node] = new
	for k, v in node.props do
		new.props[k] = v
	end
	local o = node.over and node.over[realm]
	if o then
		for k, v in o.props do
			new.props[k] = v
		end
	end
	new.attrs, new.source, new.tags = M.GetAttributes(realm, node), node.source, table.clone(node.tags)
	for _, c in kids(realm, node) do
		local child = copy(realm, c, map)
		child.parent = new
		table.insert(new.children, child)
	end
	return new
end
local function linkJoints(map)
	for _, new in map do
		for k, v in new.props do
			if type(v) == "table" and map[v] then
				new.props[k] = map[v]
			end
		end
		if isA(new, "JointInstance") or new.class == "WeldConstraint" then
			new.joint = true
			for _, side in { "Part0", "Part1" } do
				local p = new.props[side]
				if p and p ~= NIL then
					p.joints = p.joints or {}
					table.insert(p.joints, new)
				end
			end
		end
	end
end
W.copy = function(realm, node)
	local map = {}
	local new = copy(realm, node, map)
	linkJoints(map)
	return new
end
function M.Clone(realm, node)
	if get(realm, node, "Archivable") == false then
		return nil
	end
	return see(realm, W.copy(realm, node))
end
local function tagSignal(realm, key)
	realm.tagSignals[key] = realm.tagSignals[key] or signal(realm.world, key)
	return realm.tagSignals[key]
end
local function addTag(realm, node, tag)
	if type(tag) ~= "string" then
		error("a tag must be a string", 0)
	end
	if node.tags[tag] then
		return
	end
	if not realm.isServer and node.home ~= realm then
		table.insert(realm.world.notes, "a device adds a tag to something of the server: " .. tag)
	end
	node.tags[tag] = true
	if node.live then
		node.live = false
		local all = node.tags
		node.tags = { [tag] = true }
		local children = node.children
		node.children = {}
		setLive(realm.world, node, true)
		node.tags, node.children = all, children
	end
end
function M.AddTag(realm, node, tag)
	addTag(realm, node, tag)
end
function M.HasTag(_, node, tag)
	return node.tags[tag] == true
end
function M.GetTags(_, node)
	local list = {}
	for tag in node.tags do
		table.insert(list, tag)
	end
	return list
end
M["CollectionService.AddTag"] = function(realm, _, thing, tag)
	addTag(realm, nodeOf[thing], tag)
end
M["CollectionService.HasTag"] = function(_, _, thing, tag)
	return nodeOf[thing].tags[tag] == true
end
M["CollectionService.GetTagged"] = function(realm, _, tag)
	local list = {}
	for _, node in if realm.world.tagged[tag] then realm.world.tagged[tag].list else {} do
		if visible(realm, node) then
			table.insert(list, see(realm, node))
		end
	end
	return list
end
M["CollectionService.GetInstanceAddedSignal"] = function(realm, _, tag)
	return tagSignal(realm, "+" .. tag)
end
M["CollectionService.GetInstanceRemovedSignal"] = function(realm, _, tag)
	return tagSignal(realm, "-" .. tag)
end

-- models and parts
local function partsOf(realm, node)
	local list = {}
	for _, c in descend(realm, node) do
		if isA(c, "BasePart") then
			table.insert(list, c)
		end
	end
	return list
end
local function pivot(realm, node)
	if isA(node, "BasePart") then
		return get(realm, node, "CFrame")
	end
	local main = get(realm, node, "PrimaryPart")
	if main then
		return get(realm, main, "CFrame")
	end
	local low, high = V3.one * math.huge, V3.one * -math.huge
	local parts = partsOf(realm, node)
	if #parts == 0 then
		return get(realm, node, "WorldPivot")
	end
	for _, p in parts do
		local b = box(realm, p)
		local ex, ey, ez = reach(b)
		low, high = low:Min(V3.new(b[1] - ex, b[2] - ey, b[3] - ez)), high:Max(V3.new(b[1] + ex, b[2] + ey, b[3] + ez))
	end
	return CF.new((low + high) / 2), high - low
end
function M.GetPivot(realm, node)
	return (pivot(realm, node))
end
function M.GetExtentsSize(realm, node)
	local list = partsOf(realm, node)
	local low, high = V3.one * math.huge, V3.one * -math.huge
	for _, p in list do
		local b = box(realm, p)
		local ex, ey, ez = reach(b)
		low, high = low:Min(V3.new(b[1] - ex, b[2] - ey, b[3] - ez)), high:Max(V3.new(b[1] + ex, b[2] + ey, b[3] + ez))
	end
	return high - low
end
function M.PivotTo(realm, node, cf)
	-- a character that sits cannot be moved away without its seat
	local humanoid
	for _, c in node.children do
		if c.class == "Humanoid" then
			humanoid = c
		end
	end
	if humanoid and humanoid.seat then
		table.insert(realm.world.notes, "a sitting character is moved: " .. fullName(node))
		realm.world:leave(humanoid)
	end
	local to = if realm.isServer or not ownedBy(realm, node) then realm else realm.world.server
	if isA(node, "BasePart") then
		place(to, node, cf)
		return
	end
	local change = cf * pivot(realm, node):Inverse()
	for _, p in partsOf(realm, node) do
		put(to, p, "CFrame", change * get(realm, p, "CFrame"))
	end
	if not get(realm, node, "PrimaryPart") then
		put(to, node, "WorldPivot", cf)
	end
end
function M.SetNetworkOwner(realm, node, player)
	if not realm.isServer then
		error("SetNetworkOwner can only be called from the server", 0)
	end
	if get(realm, node, "Anchored") then
		error("Network Ownership API cannot be called on Anchored parts or parts welded to Anchored parts.", 0)
	end
	for _, j in node.joints or {} do
		local a, b = get(realm, j, "Part0"), get(realm, j, "Part1")
		local far = if a == node then b else a
		if far and get(realm, far, "Anchored") then
			error("Network Ownership API cannot be called on Anchored parts or parts welded to Anchored parts.", 0)
		end
	end
	if not node.live then
		error("Can only call Network Ownership API on a part that is descendent of Workspace", 0)
	end
	node.netOwner = if player then nodeOf[player] else nil
end
function M.Sit(realm, node, humanoid)
	realm.world:sit(node, nodeOf[humanoid])
end

-- humanoids
function M.MoveTo(realm, node, where, part)
	if node.class ~= "Humanoid" then
		error("the checker has no Model:MoveTo", 0)
	end
	node.goal, node.goalUntil = where, realm.world.time + 8
	realm.world.walkers[node] = true
end
function M.Move(realm, node, way)
	put(realm, node, "MoveDirection", way)
end
function M.EquipTool(realm, node, tool)
	local t = nodeOf[tool]
	local character = node.parent
	M.UnequipTools(realm, node)
	setParent(realm.world, t, character)
end
function M.UnequipTools(realm, node)
	for _, c in table.clone(node.parent.children) do
		if c.class == "Tool" then
			setParent(realm.world, c, node.player and node.player.backpack)
		end
	end
end
function M.ChangeState(realm, node, state)
	realm.world.states = realm.world.states or {}
	table.insert(realm.world.states, state.Name)
	if state == E.HumanoidStateType.Jumping and node.seat then
		realm.world:leave(node)
	end
end
function M.GetState(_, node)
	return if node.seat then E.HumanoidStateType.Seated elseif node.swims then E.HumanoidStateType.Swimming else E.HumanoidStateType.Running
end
function M.LoadAnimation(realm, node, animation)
	if not node.live then
		error("Cannot load the AnimationClipProvider Service. LoadAnimation requires the Animator object to be a descendant of the game object", 0)
	end
	local a = nodeOf[animation]
	if not tostring(get(realm, a, "AnimationId")):match("^rbxassetid://%d+$") then
		error("bad AnimationId " .. tostring(get(realm, a, "AnimationId")), 0)
	end
	local t = newNode("AnimationTrack", if realm.isServer then nil else realm)
	t.props.Animation, t.props.Name = a, get(realm, a, "Name")
	t.animator = node
	return see(realm, t)
end
M["AnimationTrack.Play"] = function(realm, node)
	put(realm, node, "IsPlaying", true)
	node.animator.playing = node.animator.playing or {}
	node.animator.playing[node] = true
end
M["AnimationTrack.Stop"] = function(realm, node)
	put(realm, node, "IsPlaying", false)
	if node.animator.playing then
		node.animator.playing[node] = nil
	end
end
M["AnimationTrack.AdjustSpeed"] = function(realm, node, speed)
	put(realm, node, "Speed", speed)
end
M["AnimationTrack.AdjustWeight"] = function() end

-- sounds, sparkles
M["Sound.Play"] = function(realm, node)
	if not visible(realm, node) and node.live then
		return
	end
	put(realm, node, "Playing", true)
	realm.world.played = realm.world.played or {}
	table.insert(realm.world.played, { realm = realm, id = get(realm, node, "SoundId"), at = node.parent, volume = get(realm, node, "Volume"), speed = get(realm, node, "PlaybackSpeed"), live = node.live })
end
M["Sound.Stop"] = function(realm, node)
	put(realm, node, "Playing", false)
end
M["ParticleEmitter.Emit"] = function(realm, node, n)
	realm.world.emitted = (realm.world.emitted or 0) + (n or 16)
end

-- services
M["Players.GetPlayers"] = function(realm, node)
	local list = {}
	for _, c in node.children do
		if c.class == "Player" then
			table.insert(list, see(realm, c))
		end
	end
	return list
end
M["Players.GetPlayerFromCharacter"] = function(realm, node, model)
	for _, c in node.children do
		if c.class == "Player" and model and get(realm, c, "Character") == nodeOf[model] then
			return see(realm, c)
		end
	end
	return nil
end
M["Players.CreateHumanoidModelFromDescriptionAsync"] = function(realm, _, description, rig)
	if typeOf(description) ~= "Instance" or nodeOf[description].class ~= "HumanoidDescription" then
		error("needs a HumanoidDescription", 0)
	end
	realm.world.wait(0.2)
	local model = realm.world:rig("NPC")
	return see(realm, model)
end
M["Player.RequestStreamAroundAsync"] = function(realm, _, where, seconds)
	if typeOf(where) ~= "Vector3" then
		error("RequestStreamAroundAsync needs a Vector3", 0)
	end
	realm.world.wait(0.1)
end
M["Debris.AddItem"] = function(realm, _, thing, seconds)
	local node = nodeOf[thing]
	realm.world:at(realm.world.time + (seconds or 10), function()
		if not node.dead then
			destroy(realm.world, node)
		end
	end)
end
M["RunService.IsClient"] = function(realm)
	return not realm.isServer
end
M["RunService.IsServer"] = function(realm)
	return realm.isServer
end
M["RunService.IsStudio"] = function()
	return true
end
M["RunService.BindToRenderStep"] = function(realm, _, name, priority, f)
	realm.bound[name] = { priority = priority, f = f }
end
M["RunService.UnbindFromRenderStep"] = function(realm, _, name)
	if not realm.bound[name] then
		error("nothing is bound to " .. name, 0)
	end
	realm.bound[name] = nil
end
M["ContextActionService.BindActionAtPriority"] = function(realm, _, name, f, touch, priority, ...)
	realm.actions[name] = { f = f, priority = priority, keys = { ... } }
end
M["ContextActionService.BindAction"] = function(realm, _, name, f, touch, ...)
	realm.actions[name] = { f = f, priority = 2000, keys = { ... } }
end
M["ContextActionService.UnbindAction"] = function(realm, _, name)
	realm.actions[name] = nil
end
M["UserInputService.IsKeyDown"] = function(realm, _, key)
	return realm.keys[key] == true
end
M["UserInputService.IsMouseButtonPressed"] = function(realm, _, button)
	return realm.keys[button] == true
end
M["UserInputService.IsGamepadButtonDown"] = function(realm, _, pad, key)
	return realm.keys[key] == true
end
M["UserInputService.GetGamepadState"] = function()
	return {}
end
M["UserInputService.GetMouseLocation"] = function(realm)
	return realm.mouse or rb.Vector2.new(640, 360)
end
M["GuiService.GetGuiInset"] = function()
	return rb.Vector2.new(0, 58), rb.Vector2.zero
end
-- where the sun stands: it rises in the east at 6 and sets in the west at 18 (a simple circle, good enough for the rainbow)
M["Lighting.GetSunDirection"] = function(_, node)
	local clock = node.props.ClockTime or 14
	local a = (clock - 6) / 12 * math.pi
	return rb.Vector3.new(math.cos(a), math.sin(a), 0.25).Unit
end
M["Lighting.GetMoonDirection"] = function(_, node)
	local clock = node.props.ClockTime or 14
	local a = (clock - 18) / 12 * math.pi
	return rb.Vector3.new(math.cos(a), math.sin(a), 0.25).Unit
end
M["Workspace.GetServerTimeNow"] = function(realm)
	return 1.75e9 + realm.world.time
end
M["Workspace.Raycast"] = function(realm, _, origin, direction, params)
	return realm.world:raycast(realm, origin, direction, params)
end
M["Workspace.GetPartBoundsInRadius"] = function(realm, _, centre, radius)
	local list = realm.world:inRadius(realm, centre, radius)
	for i, n in list do
		list[i] = see(realm, n)
	end
	return list
end
M["Workspace.BulkMoveTo"] = function(realm, _, parts, cframes, mode)
	if #parts ~= #cframes then
		error("Part List and CFrame List must be the same length", 0)
	end
	if mode ~= E.BulkMoveMode.FireCFrameChanged and mode ~= E.BulkMoveMode.FireAllEvents and mode ~= nil then
		error("bad BulkMoveMode", 0)
	end
	for i, p in parts do
		if typeOf(cframes[i]) ~= "CFrame" then
			error("BulkMoveTo needs CFrames", 0)
		end
		place(realm, nodeOf[p], cframes[i])
	end
end
-- the real ground: for every square of 4 studs the height of the highest solid cube, what it is made of, and where water stands
local GX, GZ, GN = -1152, -1024, 2048
W.NONE = -10000
local materials, materialNumber = {}, {}
local function work(world, seconds)
	if world.busyAt ~= world.time then
		world.busyAt, world.busy = world.time, 0
	end
	world.busy += seconds
end
local function materialIndex(m)
	if not materialNumber[m] then
		table.insert(materials, m)
		materialNumber[m] = #materials
	end
	return materialNumber[m]
end
local function newGround()
	local g = { top = buffer.create(GN * GN * 4), kind = buffer.create(GN * GN), wet = buffer.create(GN * GN * 4), bed = buffer.create(GN * GN * 4), some = false }
	for i = 0, GN * GN - 1 do
		buffer.writef32(g.top, i * 4, W.NONE)
		buffer.writef32(g.wet, i * 4, W.NONE)
	end
	return g
end
local function groundIndex(x, z)
	local i, k = x // 4 - GX, z // 4 - GZ
	if i < 0 or i >= GN or k < 0 or k >= GN then
		return nil
	end
	return i * GN + k
end
-- height and material of the real ground here, or nil
function W:groundAt(x, z)
	local at = groundIndex(x, z)
	local h = at and buffer.readf32(self.ground.top, at * 4)
	if not h or h == W.NONE then
		return nil
	end
	return h, materials[buffer.readu8(self.ground.kind, at)]
end
-- how high the water stands here and how deep it goes, or nil
function W:waterAt(x, z)
	local at = groundIndex(x, z)
	local h = at and buffer.readf32(self.ground.wet, at * 4)
	if not h or h == W.NONE then
		return nil
	end
	return h, buffer.readf32(self.ground.bed, at * 4)
end
M["Terrain.FillBlock"] = function(realm, _, cf, size, material)
	local world, low, high = realm.world, cf.Position - size / 2, cf.Position + size / 2
	world.fills = (world.fills or 0) + 1
	work(world, 0.0003)
	if low.X % 4 ~= 0 or low.Z % 4 ~= 0 or low.Y % 4 ~= 0 or high.Y % 4 ~= 0 then
		error("this fill does not fit the grid", 0)
	end
	-- it may never come up through the ground or the water that was written before
	local g = world.ground
	for x = low.X + 2, high.X, 16 do
		for z = low.Z + 2, high.Z, 16 do
			local at = groundIndex(x, z)
			local top = at and buffer.readf32(g.top, at * 4)
			if top and (top ~= W.NONE and top < high.Y or buffer.readf32(g.wet, at * 4) ~= W.NONE and buffer.readf32(g.bed, at * 4) < high.Y) then
				table.insert(world.notes, string.format("a fill comes up through the ground at %.0f %.0f", x, z))
				return
			end
		end
	end
	assert(material ~= nil, "a fill without a material")
end
M["Terrain.WriteVoxelChannels"] = function(realm, _, region, grid, channels)
	local size = region.Size / grid
	local nx, ny, nz = size.X, size.Y, size.Z
	if grid ~= 4 or nx % 1 ~= 0 or ny % 1 ~= 0 or nz % 1 ~= 0 then
		error("Region has to be aligned to the grid (use Region3:ExpandToGrid)", 0)
	end
	for name, block in channels do
		if #block ~= nx or #block[1] ~= ny or #block[1][1] ~= nz then
			error("the " .. name .. " block has the wrong size", 0)
		end
	end
	local world, low = realm.world, region.CFrame.Position - region.Size / 2
	local high = low + region.Size
	if low.X % 4 ~= 0 or low.Y % 4 ~= 0 or low.Z % 4 ~= 0 then
		error("Region has to be aligned to the grid (use Region3:ExpandToGrid)", 0)
	end
	if nx * ny * nz > 4194304 then
		error("Region is too large", 0)
	end
	work(world, nx * ny * nz * 4e-7)
	local solid, amount, liquid = channels.SolidMaterial, channels.SolidOccupancy, channels.LiquidOccupancy
	local g, some, drowned = world.ground, false, false
	local lowX, lowY, lowZ, highY = low.X, low.Y, low.Z, high.Y
	for i = 1, nx do
		local a, l, m = amount[i], liquid[i], solid[i]
		for k = 1, nz do
			local at = groundIndex(lowX + (i - 1) * 4, lowZ + (k - 1) * 4)
			if at then
				local top, wet, bed
				for j = ny, 1, -1 do
					if not top and a[j][k] > 0 then
						if m[j][k] == E.Material.Air then
							table.insert(world.notes, "ground without a material")
						end
						top = lowY + (j - 1 + a[j][k]) * 4
						buffer.writeu8(g.kind, at, materialIndex(m[j][k]))
					end
					if l[j][k] > 0 then
						wet = wet or lowY + (j - 1 + l[j][k]) * 4
						bed = lowY + (j - 1) * 4
					end
				end
				local old = buffer.readf32(g.top, at * 4)
				if top then
					buffer.writef32(g.top, at * 4, top)
					some = true
				elseif old ~= W.NONE and highY >= old and lowY < old then
					buffer.writef32(g.top, at * 4, W.NONE)
				end
				local before = buffer.readf32(g.wet, at * 4)
				if wet then
					buffer.writef32(g.wet, at * 4, wet)
					buffer.writef32(g.bed, at * 4, bed)
				elseif before ~= W.NONE and lowY < before and highY > buffer.readf32(g.bed, at * 4) then
					-- ground written over water takes the water away, unless the same call writes it again
					if top and top < before - 0.5 then
						drowned = true
					end
					buffer.writef32(g.wet, at * 4, W.NONE)
				end
			end
		end
	end
	g.some = g.some or some
	world.groundWrites = (world.groundWrites or 0) + 1
	if drowned then
		world.drowned = (world.drowned or 0) + 1
		table.insert(world.notes, string.format("ground was written over water at %.0f %.0f %.0f", low.X, low.Y, low.Z))
	end
end
M["Terrain.SetMaterialColor"] = function(realm, _, material, colour)
	realm.world.materialColours = realm.world.materialColours or {}
	realm.world.materialColours[material.Name] = colour
end
M["Camera.ScreenPointToRay"] = function(realm, node, x, y, depth)
	-- the screen starts below the top bar (58 pixels)
	return M["Camera.ViewportPointToRay"](realm, node, x, y + 58, depth)
end
M["Camera.ViewportPointToRay"] = function(realm, node, x, y, depth)
	local cf, view = get(realm, node, "CFrame"), get(realm, node, "ViewportSize")
	local k = math.tan(math.rad(get(realm, node, "FieldOfView")) / 2)
	local way = cf:VectorToWorldSpace(V3.new((x / view.X * 2 - 1) * k * view.X / view.Y, (1 - y / view.Y * 2) * k, -1)).Unit
	local ray = { Origin = cf.Position + way * (depth or 0), Direction = way }
	other[ray] = "Ray"
	return ray
end
M["Camera.WorldToScreenPoint"] = function(realm, node, where)
	local v, on = M["Camera.WorldToViewportPoint"](realm, node, where)
	return v - V3.new(0, 58, 0), on
end
M["Camera.WorldToViewportPoint"] = function(realm, node, where)
	local cf, view = get(realm, node, "CFrame"), get(realm, node, "ViewportSize")
	local p = cf:PointToObjectSpace(where)
	local k = math.tan(math.rad(get(realm, node, "FieldOfView")) / 2)
	local d = -p.Z
	local x, y = (p.X / (d * k * view.X / view.Y) + 1) / 2 * view.X, (1 - p.Y / (d * k)) / 2 * view.Y
	return V3.new(x, y, d), d > 0 and x >= 0 and y >= 0 and x <= view.X and y <= view.Y
end

-- smooth changes
local function mix(a, b, u)
	local t = typeOf(a)
	if t == "number" then
		return a + (b - a) * u
	elseif t == "boolean" or t == "string" or t == "EnumItem" then
		return if u >= 1 then b else a
	end
	return a:Lerp(b, u)
end
M["TweenService.Create"] = function(realm, _, thing, info, goals)
	if typeOf(info) ~= "TweenInfo" then
		error("TweenService:Create needs a TweenInfo", 0)
	end
	local target = nodeOf[thing]
	if not target then
		error("Unable to cast value to Object", 0)
	end
	for k, v in goals do
		local m = classes[target.class].members[k]
		if not m or m.k ~= "P" or m.ro or m.w then
			error("TweenService:Create no property named '" .. k .. "' for object '" .. fullName(target) .. "'", 0)
		end
		checkType(realm.world, m, v, target.class .. "." .. k)
	end
	local t = newNode("Tween", if realm.isServer then nil else realm)
	t.target, t.info, t.goals, t.realm = target, info, goals, realm
	return see(realm, t)
end
M["Tween.Play"] = function(realm, node)
	node.began, node.from = realm.world.time + node.info.DelayTime, nil
	realm.world.tweens[node] = true
end
M["Tween.Cancel"] = function(realm, node)
	realm.world.tweens[node] = nil
	fire(realm, node, "Completed", E.PlaybackState.Cancelled)
end
M["Tween.Pause"] = M["Tween.Cancel"]

-- messages between the server and the devices
local function carry(world, value, from, to, depth, where)
	local t = typeOf(value)
	if t == "Instance" then
		local node = nodeOf[value]
		if (node.home and not to.isServer and node.home ~= to) or (node.home and to.isServer) then
			table.insert(world.notes, "a message carries a thing the other side does not have (" .. fullName(node) .. ") in " .. where)
			return nil
		end
		return if not node.dead and visible(to, node) then see(to, node) else nil
	elseif t == "table" then
		if depth > 20 then
			error("tables cannot be cyclic", 0)
		end
		local new, count, n = {}, 0, #value
		for k, v in value do
			count += 1
			new[k] = carry(world, v, from, to, depth + 1, where)
		end
		if n > 0 and count ~= n then
			error("Cannot send mixed or sparse tables through " .. where, 0)
		end
		if n == 0 then
			for k in value do
				if type(k) ~= "string" then
					error("a table sent through " .. where .. " has a key that is not text", 0)
				end
			end
		end
		return new
	elseif t == "function" or t == "thread" then
		table.insert(world.notes, "a " .. t .. " cannot be sent through " .. where)
		return nil
	end
	return value
end
local function deliver(world, from, to, node, event, args, extra)
	world:at(world.time + 0.03, function()
		if node.dead or to.gone then
			return
		end
		local list = { n = args.n }
		for i = 1, args.n do
			list[i] = carry(world, args[i], from, to, 0, node.props.Name)
		end
		table.insert(world.messages, { to = to, name = node.props.Name, args = list, time = world.time })
		local s = sig(to, node, event)
		if #s.conns == 0 then
			s.queue = s.queue or {}
			table.insert(s.queue, if extra then table.pack(extra, table.unpack(list, 1, list.n)) else list)
			return
		end
		if extra then
			s:fire(extra, table.unpack(list, 1, list.n))
		else
			s:fire(table.unpack(list, 1, list.n))
		end
	end)
end
M["RemoteEvent.FireClient"] = function(realm, node, player, ...)
	if not realm.isServer then
		error("FireClient can only be called from the server", 0)
	end
	local p = nodeOf[player]
	if not p or p.class ~= "Player" then
		error("FireClient: player argument must be a Player object", 0)
	end
	-- check at once, so the mistake shows where it was made
	for _, v in { ... } do
		carry(realm.world, v, realm, p.realm, 0, node.props.Name)
	end
	deliver(realm.world, realm, p.realm, node, "OnClientEvent", table.pack(...))
end
M["RemoteEvent.FireAllClients"] = function(realm, node, ...)
	for _, c in realm.world.clients do
		deliver(realm.world, realm, c, node, "OnClientEvent", table.pack(...))
	end
end
M["RemoteEvent.FireServer"] = function(realm, node, ...)
	if realm.isServer then
		error("FireServer can only be called from the client", 0)
	end
	deliver(realm.world, realm, realm.world.server, node, "OnServerEvent", table.pack(...), see(realm.world.server, realm.player))
end
M["BindableFunction.Invoke"] = function(realm, node, ...)
	if not node.invoke then
		error("nobody answers " .. fullName(node), 0)
	end
	return node.invoke(...)
end
M["GuiObject.TweenPosition"] = nil

-- Reading and writing by scripts ----------------------------------------------------------------------------------------------------------
local services = { "Workspace", "Players", "Lighting", "ReplicatedStorage", "ServerScriptService", "ServerStorage", "StarterPlayer", "StarterGui", "StarterPack", "SoundService", "CollectionService", "RunService", "TweenService", "Debris", "UserInputService", "ContextActionService", "GuiService", "TextService", "HttpService", "ProximityPromptService", "PathfindingService", "PhysicsService", "MarketplaceService", "ReplicatedFirst", "Chat", "TextChatService", "HapticService", "ContentProvider", "InsertService" }
local function methodFor(name, member)
	local c = classes[name]
	while c do
		local f = M[c.name .. "." .. member]
		if f then
			return f
		end
		c = c.up
	end
	return M[member]
end
local function readMember(realm, node, key, member)
	local world = realm.world
	if member.r then
		error(key .. " is locked for scripts (" .. member.r .. ")", 0)
	end
	if member.old then
		world.old[node.class .. "." .. key] = true
	end
	if member.k == "F" then
		local cache = realm.methods[node.class .. "." .. key]
		if cache then
			return cache
		end
		local f = methodFor(node.class, key)
		if not f then
			error("the checker does not know " .. node.class .. ":" .. key .. " yet", 0)
		end
		local need = 0
		for _, a in member.a do
			if not a[3] then
				need += 1
			end
		end
		cache = function(self, ...)
			local n = nodeOf[self]
			if not n then
				error("Expected ':' not '.' calling member function " .. key, 0)
			end
			local got = select("#", ...)
			for i, a in member.a do
				local v = select(i, ...)
				if i <= got and v ~= nil and a[2] ~= "G:Variant" and a[2]:sub(1, 2) ~= "G:" then
					checkType(world, { t = a[2] }, v, node.class .. ":" .. key .. " (" .. a[1] .. ")")
				end
			end
			return f(realm, n, ...)
		end
		realm.methods[node.class .. "." .. key] = cache
		return cache
	elseif member.k == "E" then
		return sig(realm, node, key)
	elseif member.k == "C" then
		error(key .. " can only be set", 0)
	end
	-- properties
	if key == "Parent" then
		return see(realm, node.parent)
	elseif key == "ClassName" then
		return node.class
	elseif key == "Position" and node.class ~= "Attachment" and isA(node, "BasePart") then
		return get(realm, node, "CFrame").Position
	elseif key == "Position" and node.class == "Attachment" then
		return get(realm, node, "CFrame").Position
	elseif key == "WorldPosition" then
		return (get(realm, node.parent, "CFrame") * get(realm, node, "CFrame")).Position
	elseif key == "WorldCFrame" then
		return get(realm, node.parent, "CFrame") * get(realm, node, "CFrame")
	elseif key == "Orientation" then
		local x, y, z = get(realm, node, "CFrame"):ToOrientation()
		return V3.new(math.deg(x), math.deg(y), math.deg(z))
	elseif key == "AbsoluteSize" then
		local _, _, w, h = layout(realm, node)
		return rb.Vector2.new(w, h)
	elseif key == "AbsolutePosition" then
		local x, y = layout(realm, node)
		return rb.Vector2.new(x, y)
	elseif key == "LocalPlayer" then
		return see(realm, realm.player)
	elseif key == "CurrentCamera" then
		return see(realm, realm.camera)
	elseif key == "AssemblyRootPart" then
		return see(realm, node)
	elseif key == "IsPlaying" and node.class == "Sound" then
		return get(realm, node, "Playing")
	elseif key == "Terrain" then
		return see(realm, world.terrain)
	elseif key == "TotalPlayTime" then
		return world.time
	end
	local v = get(realm, node, key)
	if v == nil then
		if node.props[key] == nil and default(node.class)[key] == nil and not (node.over and node.over[realm] and node.over[realm].props[key]) then
			world.guessed[node.class .. "." .. key] = true
			v = if member.t:sub(1, 1) == "C" then nil else ZERO[member.t:sub(3)]
			if v == nil and member.t:sub(1, 1) ~= "C" then
				error("the checker has no value for " .. node.class .. "." .. key, 0)
			end
		end
		return v
	end
	if type(v) == "table" and v.children then
		return if visible(realm, v) or v.home == realm then see(realm, v) else nil
	end
	return v
end

local function write(realm, node, key, value)
	local world = realm.world
	local member = classes[node.class].members[key]
	if member and member.k == "C" then
		node[if key == "OnInvoke" then "invoke" else key] = value
		return
	end
	if not member or member.k ~= "P" then
		error(key .. " is not a valid member of " .. node.class .. ' "' .. fullName(node) .. '"', 0)
	end
	if member.w or member.ro then
		error(key .. " of " .. node.class .. " cannot be changed by a script", 0)
	end
	if member.ns then
		error(key .. " of " .. node.class .. " is not scriptable", 0)
	end
	if member.old then
		world.old[node.class .. "." .. key] = true
	end
	value = checkType(world, member, value, node.class .. "." .. key)
	if key == "Parent" then
		if not realm.isServer and node.home ~= realm then
			error("the checker does not let a device move a thing of the server: " .. fullName(node), 0)
		end
		if node.dead then
			error("The Parent property of " .. node.props.Name .. " is locked", 0)
		end
		local parent = if value then nodeOf[value] else nil
		if parent and realm.isServer and parent.home then
			error("the server puts something into a device-only thing", 0)
		end
		setParent(world, node, parent)
		return
	end
	if value ~= nil and typeOf(value) == "Instance" then
		value = nodeOf[value]
	end
	local to = realm
	if not realm.isServer and (key == "CFrame" or key == "AssemblyLinearVelocity" or key == "Sit" or key == "Jump" or key == "AssemblyAngularVelocity") and node.home ~= realm and ownedBy(realm, node) then
		to = world.server
	end
	if key == "Part0" or key == "Part1" then
		local old = get(realm, node, key)
		if old and old.joints then
			local i = table.find(old.joints, node)
			if i then
				table.remove(old.joints, i)
			end
		end
		put(realm, node, key, value)
		node.joint = true
		if value then
			value.joints = value.joints or {}
			table.insert(value.joints, node)
		end
		local a, b = get(realm, node, "Part0"), get(realm, node, "Part1")
		if a and b then
			node.offset = get(realm, a, "CFrame"):ToObjectSpace(get(realm, b, "CFrame"))
			if node.class ~= "WeldConstraint" then
				place(realm, a, get(realm, a, "CFrame"))
			end
		end
	elseif (key == "C0" or key == "C1") and node.joint then
		put(realm, node, key, value)
		local a = get(realm, node, "Part0")
		if a then
			place(realm, a, get(realm, a, "CFrame"))
		end
	elseif key == "CFrame" and isA(node, "BasePart") then
		if value ~= value or value.Position.X ~= value.Position.X then
			error("a part is moved to nowhere (nan)", 0)
		end
		place(to, node, value)
	elseif key == "Position" and isA(node, "BasePart") then
		put(to, node, "CFrame", CF.new(value) * get(realm, node, "CFrame").Rotation)
	elseif key == "Position" and node.class == "Attachment" then
		put(to, node, "CFrame", CF.new(value) * get(realm, node, "CFrame").Rotation)
	elseif key == "Orientation" and isA(node, "BasePart") then
		put(to, node, "CFrame", CF.new(get(realm, node, "CFrame").Position) * CF.fromOrientation(math.rad(value.X), math.rad(value.Y), math.rad(value.Z)))
	elseif key == "Size" and isA(node, "BasePart") then
		put(to, node, "Size", V3.new(math.clamp(value.X, 0.05, 2048), math.clamp(value.Y, 0.05, 2048), math.clamp(value.Z, 0.05, 2048)))
	elseif key == "Sit" or (key == "Jump" and value) then
		if (key == "Jump" or not value) and node.seat then
			world:leave(node)
		else
			put(to, node, key, value)
		end
	elseif key == "AssemblyLinearVelocity" then
		put(to, node, key, value)
		if to.isServer or node.home == realm then
			world.flying[node] = to
		end
	elseif key == "Playing" and node.class == "Sound" then
		put(to, node, "Playing", value)
	else
		put(to, node, key, value)
	end
end

local function newRealm(world, name, isServer)
	local realm = { world = world, name = name, isServer = isServer, proxies = {}, hidden = {}, tagSignals = {}, methods = {}, modules = {}, bound = {}, actions = {}, keys = {} }
	realm.meta = {
		__index = function(p, key)
			local node = nodeOf[p]
			local member = classes[node.class].members[key]
			if member then
				if node.class == "DataModel" and key == "Workspace" then
					return see(realm, world.workspace)
				end
				return readMember(realm, node, key, member)
			end
			for _, c in kids(realm, node) do
				if get(realm, c, "Name") == key then
					return see(realm, c)
				end
			end
			error(tostring(key) .. " is not a valid member of " .. node.class .. ' "' .. fullName(node) .. '"', 2)
		end,
		__newindex = function(p, key, value)
			write(realm, nodeOf[p], key, value)
		end,
		__tostring = function(p)
			return get(realm, nodeOf[p], "Name")
		end,
		__metatable = "The metatable is locked",
	}
	return realm
end

-- what every script finds around it
local function environment(realm, scriptNode)
	local world = realm.world
	local env = {}
	env.game, env.workspace, env.script = see(realm, world.game), see(realm, world.workspace), see(realm, scriptNode)
	env.Vector3 = setmetatable({ FromNormalId = V3.fromNormalId, FromAxis = V3.fromAxis }, { __index = V3 })
	env.CFrame, env.Color3, env.Vector2, env.UDim, env.UDim2, env.Enum = CF, C3, rb.Vector2, rb.UDim, rb.UDim2, E
	env.NumberSequence, env.ColorSequence, env.NumberRange, env.NumberSequenceKeypoint, env.ColorSequenceKeypoint = rb.NumberSequence, rb.ColorSequence, rb.NumberRange, rb.NumberSequenceKeypoint, rb.ColorSequenceKeypoint
	env.PhysicalProperties, env.Region3, env.Rect, env.Font, env.BrickColor = rb.PhysicalProperties, rb.Region3, rb.Rect, rb.Font, rb.BrickColor
	env.TweenInfo = { new = function(time, style, way, count, back, delay)
		local t = { Time = time or 1, EasingStyle = style or E.EasingStyle.Quad, EasingDirection = way or E.EasingDirection.Out, RepeatCount = count or 0, Reverses = back == true, DelayTime = delay or 0 }
		other[t] = "TweenInfo"
		return setmetatable(t, TweenInfoType)
	end }
	local function params(kind, fields)
		return { new = function()
			local t = setmetatable({}, { __index = fields, __newindex = function(self, k, v)
				if fields[k] == nil then
					error(k .. " is not a member of " .. kind, 2)
				end
				rawset(self, k, v)
			end })
			other[t] = kind
			return t
		end }
	end
	env.RaycastParams = params("RaycastParams", { FilterDescendantsInstances = {}, FilterType = E.RaycastFilterType.Exclude, IgnoreWater = false, RespectCanCollide = false, CollisionGroup = "Default", BruteForceAllSlow = false })
	env.OverlapParams = params("OverlapParams", { FilterDescendantsInstances = {}, FilterType = E.RaycastFilterType.Exclude, MaxParts = 0, RespectCanCollide = false, CollisionGroup = "Default" })
	env.Instance = { new = function(name, parent)
		local c = if type(name) == "string" then class(name) else nil
		if not c or not c.creatable then
			error("Unable to create an Instance of type \"" .. tostring(name) .. '"', 2)
		end
		local node = newNode(name, if realm.isServer then nil else realm)
		if parent then
			setParent(world, node, nodeOf[parent])
		end
		return see(realm, node)
	end }
	realm.make = env.Instance.new
	env.typeof = typeOf
	env.type = function(v)
		return if type(v) == "table" and nodeOf[v] then "userdata" else type(v)
	end
	env.tostring = function(v)
		return if type(v) == "table" and nodeOf[v] then get(realm, nodeOf[v], "Name") else tostring(v)
	end
	env.print = function(...)
		table.insert(world.prints, table.concat({ ... }, " "))
	end
	env.warn = function(...)
		table.insert(world.warnings, table.concat({ ... }, " "))
	end
	env.task = {
		wait = world.wait,
		spawn = function(f, ...)
			return world:spawn(f, ...)
		end,
		defer = function(f, ...)
			local thread = if type(f) == "thread" then f else coroutine.create(f)
			table.insert(world.later, { thread, table.pack(...) })
			return thread
		end,
		delay = function(seconds, f, ...)
			if type(seconds) ~= "number" then
				error("task.delay needs a number", 2)
			end
			local thread = if type(f) == "thread" then f else coroutine.create(f)
			world:at(world.time + seconds, thread, ...)
			return thread
		end,
		cancel = function(thread)
			world.cancelled[thread] = true
			if coroutine.status(thread) == "suspended" then
				coroutine.close(thread)
			end
		end,
	}
	env.os = setmetatable({ clock = function()
		-- work on the ground takes time, so a script that watches the clock can take its little rests
		return 5000 + world.time + (if world.busyAt == world.time then world.busy else 0)
	end, time = function()
		return 1.75e9 + world.time // 1
	end }, { __index = os })
	env.require = function(module)
		local node = nodeOf[module]
		if not node or node.class ~= "ModuleScript" then
			error("Attempted to call require with invalid argument(s).", 2)
		end
		local mine = realm.modules[node]
		if not mine then
			mine = { state = "loading" }
			realm.modules[node] = mine
			if node.answer then
				mine.result = node.answer
			else
				local f = luau.load(luau.compile(node.source, { optimizationLevel = 1, debugLevel = 1 }), { debugName = fullName(node):gsub("^.*%.(%w+%.%w+)$", "%1"), environment = environment(realm, node) })
				mine.result = f()
			end
			mine.state = "ready"
		elseif mine.state == "loading" then
			error("Requested module was required recursively: " .. fullName(node), 2)
		end
		return mine.result
	end
	env._G = {}
	env.shared = {}
	-- the ordinary Luau functions
	for _, k in { "assert", "error", "getmetatable", "ipairs", "next", "pairs", "pcall", "rawequal", "rawget", "rawlen", "rawset", "select", "setmetatable", "tonumber", "unpack", "xpcall", "math", "string", "table", "coroutine", "utf8", "bit32", "buffer", "debug", "vector" } do
		env[k] = getfenv(0)[k] or _G[k]
	end
	env.assert, env.error, env.getmetatable, env.ipairs, env.next, env.pairs, env.pcall, env.rawequal, env.rawget, env.rawset, env.select, env.setmetatable, env.tonumber, env.xpcall = assert, error, getmetatable, ipairs, next, pairs, pcall, rawequal, rawget, rawset, select, setmetatable, tonumber, xpcall
	env.math, env.string, env.table, env.coroutine, env.utf8, env.bit32, env.debug = math, string, table, coroutine, utf8, bit32, debug
	return env
end
function W:run(realm, node)
	local name = fullName(node)
	local f = luau.load(luau.compile(node.source, { optimizationLevel = 1, debugLevel = 1 }), { debugName = get(realm, node, "Name"), environment = environment(realm, node) })
	self:spawn(f)
	self:flush()
end

-- A character with fifteen parts -------------------------------------------------------------------------------------------------------------
local BODY = {
	{ "HumanoidRootPart", 2, 2, 1, 0, 0 }, { "LowerTorso", 2, 0.4, 1, 0, -0.8 }, { "UpperTorso", 2, 1.6, 1, 0, 0.2 }, { "Head", 1.2, 1.2, 1.2, 0, 1.6 },
	{ "LeftUpperArm", 1, 1.17, 1, -1.5, 0.45 }, { "LeftLowerArm", 1, 1.05, 1, -1.5, -0.2 }, { "LeftHand", 1, 0.3, 1, -1.5, -0.85 },
	{ "RightUpperArm", 1, 1.17, 1, 1.5, 0.45 }, { "RightLowerArm", 1, 1.05, 1, 1.5, -0.2 }, { "RightHand", 1, 0.3, 1, 1.5, -0.85 },
	{ "LeftUpperLeg", 1, 1.22, 1, -0.5, -1.2 }, { "LeftLowerLeg", 1, 1.19, 1, -0.5, -2.1 }, { "LeftFoot", 1, 0.3, 1, -0.5, -2.85 },
	{ "RightUpperLeg", 1, 1.22, 1, 0.5, -1.2 }, { "RightLowerLeg", 1, 1.19, 1, 0.5, -2.1 }, { "RightFoot", 1, 0.3, 1, 0.5, -2.85 },
}
function W:rig(name)
	local model = newNode("Model", nil)
	model.props.Name = name
	local root
	for _, b in BODY do
		local p = newNode(if b[1] == "Head" then "MeshPart" else "MeshPart", nil)
		if b[1] == "HumanoidRootPart" then
			p = newNode("Part", nil)
			p.props.Transparency = 1
		end
		p.props.Name, p.props.Size, p.props.CFrame = b[1], V3.new(b[2], b[3], b[4]), CF.new(b[5], b[6], 0)
		p.props.CanCollide = b[1] == "HumanoidRootPart" or b[1] == "Head" or b[1]:find("Torso") ~= nil
		setParent(self, p, model)
		if not root then
			root = p
			model.props.PrimaryPart = p
		else
			local j = newNode("Motor6D", nil)
			j.props.Name, j.props.Part0, j.props.Part1, j.props.C0, j.joint = b[1], root, p, CF.new(b[5], b[6], 0), true
			root.joints, p.joints = root.joints or {}, p.joints or {}
			table.insert(root.joints, j)
			table.insert(p.joints, j)
			setParent(self, j, p)
		end
	end
	local h = newNode("Humanoid", nil)
	setParent(self, h, model)
	local a = newNode("Animator", nil)
	setParent(self, a, h)
	return model, root, h
end

-- The world ----------------------------------------------------------------------------------------------------------------------------------------
local READ = {
	BasePart = { "CFrame", "Size", "Color", "Material", "Transparency", "Reflectance", "Anchored", "CanCollide", "CanTouch", "CanQuery", "CastShadow", "Massless" },
	Part = { "Shape" },
	Weld = { "C0", "C1", "Part0", "Part1" },
	Light = { "Brightness", "Color", "Shadows" },
	PointLight = { "Range" },
	SurfaceGui = { "Face", "PixelsPerStud", "SizingMode", "LightInfluence", "ClipsDescendants" },
	TextLabel = { "Text", "TextColor3", "TextScaled", "TextWrapped", "FontFace", "Size", "BackgroundTransparency" },
	LuaSourceContainer = { "Source" },
	Model = { "LevelOfDetail", "ModelStreamingMode" },
	SpawnLocation = { "Neutral", "Duration" },
}
local readList = {}
function W.new(file, options)
	options = options or {}
	local self = setmetatable({ time = 0, seq = 0, heap = {}, later = {}, cancelled = setmetatable({}, { __mode = "k" }), errors = {}, warnings = {}, prints = {}, notes = {}, old = {}, guessed = {}, tagged = {}, clients = {}, realms = {}, moved = {}, dyn = {}, walkers = {}, flying = {}, tweens = {}, ground = newGround(), messages = {}, deferred = options.deferred == true }, W)
	for name in api do
		class(name)
	end
	self.wait = function(seconds)
		if seconds ~= nil and type(seconds) ~= "number" then
			error("task.wait needs a number", 2)
		end
		local co = coroutine.running()
		local began = self.time
		self:at(self.time + math.max(seconds or 0, 1e-4), co)
		coroutine.yield()
		return self.time - began
	end
	self.server = newRealm(self, "server", true)
	self.realms = { self.server }
	local place: any = rb.deserializePlace(fs.readFile(file))
	local map: any = {}
	local function load(x, parent)
		local cls = x.ClassName
		local list = readList[cls]
		if not list then
			list = {}
			for k, names in READ do
				if class(cls).is[k] then
					for _, n in names do
						table.insert(list, n)
					end
				end
			end
			readList[cls] = list
		end
		local node = newNode(cls, nil)
		node.props.Name = x.Name
		for _, n in list do
			local v = x[n]
			if n == "Source" then
				-- the whole huge land takes long, so most tests only have the land near the cities
				node.source = if x.Name == "Config" then v:gsub("WorldReach = %d+", "WorldReach = " .. (options.reach or 420)) else v
				-- a small piece of the game (test/cut.luau) also gets the land around its own towns
				if x.Name == "Land" and options.around then
					local more = ""
					for _, q in options.around do
						more ..= string.format(" or (x > %d and x < %d and z > %d and z < %d)", q[1], q[2], q[3], q[4])
					end
					local count
					node.source, count = v:gsub("if far <= Config.WorldReach then", function()
						return "if far <= Config.WorldReach" .. more .. " then"
					end)
					assert(count == 1, "the land has no WorldReach any more")
				end
			elseif robloxTypeof(v) == "Instance" then
				node.props[n] = v
			else
				node.props[n] = v
			end
		end
		node.attrs = x:GetAttributes()
		for _, t in x:GetTags() do
			node.tags[t] = true
		end
		node.parent = parent
		if parent then
			table.insert(parent.children, node)
		end
		if cls == "Weld" then
			node.joint = true
			local a = x.Part0
			node.refs = { x.Part0, x.Part1 }
		end
		table.insert(map, { x, node })
		for _, c in x:GetChildren() do
			load(c, node)
		end
		return node
	end
	self.game = load(place, nil)
	self.game.props.Name = "Game"
	-- welds: find both parts again (a handle and the door next to it)
	for _, pair in map do
		local node = pair[2]
		if node.class == "Weld" then
			local handle = node.parent
			local target
			for _, c in handle.parent.children do
				if c ~= handle and isA(c, "BasePart") and c.props.Name == node.refs[1].Name and (c.props.CFrame.Position - node.refs[1].CFrame.Position).Magnitude < 0.01 then
					target = c
				end
			end
			node.props.Part0, node.props.Part1 = target, handle
			for _, p in { target, handle } do
				p.joints = p.joints or {}
				table.insert(p.joints, node)
			end
			node.refs = nil
		end
	end
	-- the file itself is not needed any more: gives a lot of memory back
	map = nil
	for _, x in place:GetChildren() do
		x:Destroy()
	end
	place = nil
	local byName = {}
	for _, c in self.game.children do
		byName[c.class] = c
	end
	for _, name in services do
		if not byName[name] then
			local s = newNode(name, nil)
			s.parent = self.game
			table.insert(self.game.children, s)
			byName[name] = s
		end
	end
	self.services = byName
	self.workspace, self.players = byName.Workspace, byName.Players
	byName.ServerScriptService.serverOnly, byName.ServerStorage.serverOnly = true, true
	self.terrain = newNode("Terrain", nil)
	setParent(self, self.terrain, self.workspace)
	setLive(self, self.game, true)
	M.GetService = function(realm, _, name)
		local s = byName[name]
		if not s then
			error("'" .. tostring(name) .. "' is not a valid Service name", 0)
		end
		return see(realm, s)
	end
	self:index()
	return self
end

-- a new player joins
function W:join(name, options)
	options = options or {}
	local player = newNode("Player", nil)
	player.props.Name, player.props.DisplayName, player.props.UserId = name, name, 1000 + #self.clients
	local realm = newRealm(self, name, false)
	realm.player, player.realm = player, realm
	realm.camera = newNode("Camera", realm)
	realm.camera.live = true
	table.insert(self.clients, realm)
	table.insert(self.realms, realm)
	player.backpack = newNode("Backpack", nil)
	setParent(self, player.backpack, player)
	local gui, scripts = newNode("PlayerGui", nil), newNode("PlayerScripts", realm)
	setParent(self, gui, player)
	setParent(self, scripts, player)
	setParent(self, player, self.players)
	setParent(self, realm.camera, self.workspace)
	fire(self.server, self.players, "PlayerAdded", see(self.server, player))
	for _, r in self.clients do
		if r ~= realm then
			fire(r, self.players, "PlayerAdded", see(r, player))
		end
	end
	self:flush()
	-- the player module of Roblox, which knows where the player steers
	local module = newNode("ModuleScript", realm)
	module.props.Name = "PlayerModule"
	realm.steer = V3.zero
	module.answer = { GetControls = function()
		return { GetMoveVector = function()
			return realm.steer
		end, Disable = function() end, Enable = function() end }
	end }
	setParent(self, module, scripts)
	self:spawnCharacter(player, options.at)
	if options.scripts ~= false then
		for _, c in self.services.StarterPlayer.children do
			if c.class == "StarterPlayerScripts" then
				for _, s in c.children do
					local mine = W.copy(realm, s)
					setParent(self, mine, scripts)
					if mine.class == "LocalScript" then
						self:run(realm, mine)
					end
				end
			end
		end
	end
	return realm
end
function W:spawnCharacter(player, at)
	local s = self.server
	local model, root, humanoid = self:rig(player.props.Name)
	model.owner = player.realm
	humanoid.player = player
	player.humanoid, player.root = humanoid, root
	local animate = newNode("LocalScript", nil)
	animate.props.Name = "Animate"
	local emote = newNode("BindableFunction", nil)
	emote.props.Name = "PlayEmote"
	emote.invoke = function(name)
		table.insert(self.notes, "emote " .. tostring(name))
		return true
	end
	setParent(self, emote, animate)
	setParent(self, animate, model)
	place(s, root, at or CF.new(0, 3, -68))
	put(s, player, "Character", model)
	setParent(self, model, self.workspace)
	fire(s, player, "CharacterAdded", see(s, model))
	fire(player.realm, player, "CharacterAdded", see(player.realm, model))
	put(player.realm, player.realm.camera, "CameraSubject", humanoid)
	self:flush()
end
function W:leaveGame(realm)
	local player = realm.player
	fire(self.server, self.players, "PlayerRemoving", see(self.server, player))
	self:flush()
	local model = get(self.server, player, "Character")
	if player.humanoid.seat then
		self:leave(player.humanoid)
	end
	fire(self.server, player, "CharacterRemoving", see(self.server, model))
	destroy(self, model)
	setParent(self, player, nil)
	realm.gone = true
	table.remove(self.clients, table.find(self.clients, realm))
	table.remove(self.realms, table.find(self.realms, realm))
	self:flush()
end
function W:respawn(realm, at)
	local player = realm.player
	local model = get(self.server, player, "Character")
	fire(self.server, player, "CharacterRemoving", see(self.server, model))
	fire(realm, player, "CharacterRemoving", see(realm, model))
	if player.humanoid.seat then
		self:leave(player.humanoid)
	end
	put(self.server, player, "Character", nil)
	destroy(self, model)
	self:flush()
	self:spawnCharacter(player, at)
end
-- things far away disappear from one device and come back later
function W:stream(realm, node, here)
	if here and realm.hidden[node] then
		realm.hidden[node] = nil
		-- the device forgets what it had changed
		for _, n in descend(realm, node) do
			if n.over then
				n.over[realm] = nil
			end
		end
	elseif not here and not realm.hidden[node] then
		for _, n in descend(realm, node) do
			for tag in n.tags do
				local s = realm.tagSignals["-" .. tag]
				if s then
					s:fire(see(realm, n))
				end
			end
		end
		self:flush()
		realm.hidden[node] = true
		return
	end
	for _, n in descend(realm, node) do
		for tag in n.tags do
			local s = realm.tagSignals["+" .. tag]
			if s then
				s:fire(see(realm, n))
			end
		end
	end
	self:flush()
end

-- Time goes on --------------------------------------------------------------------------------------------------------------------------------------------
function W:step(dt)
	self.time += dt
	local run = self.services.RunService
	for _, r in table.clone(self.clients) do
		-- the normal camera of Roblox stays behind the player
		local root = r.player.root
		if root and root.live then
			local here = get(r, root, "CFrame").Position
			local by = here - (r.lastSeen or here)
			r.lastSeen = here
			if get(r, r.camera, "CameraType") ~= E.CameraType.Scriptable then
				if by.Magnitude > 1e-4 then
					put(r, r.camera, "CFrame", get(r, r.camera, "CFrame") + by)
				end
				put(r, r.camera, "Focus", CF.new(here + V3.new(0, 1.5, 0)))
			end
		end
		local list = {}
		for _, b in r.bound do
			table.insert(list, b)
		end
		table.sort(list, function(a, b)
			return a.priority < b.priority
		end)
		for _, b in list do
			self:spawn(b.f, dt)
		end
		fire(r, run, "RenderStepped", dt)
		fire(r, run, "PreRender", dt)
	end
	self:flush()
	for _, r in table.clone(self.realms) do
		fire(r, run, "Stepped", self.time, dt)
		fire(r, run, "PreSimulation", dt)
	end
	self:flush()
	-- walking
	for h in self.walkers do
		if h.dead or not h.goal or not h.parent then
			self.walkers[h] = nil
		else
			local root = nil
			for _, c in h.parent.children do
				if c.props.Name == "HumanoidRootPart" then
					root = c
				end
			end
			if root and not get(self.server, root, "Anchored") then
				local cf = get(self.server, root, "CFrame")
				local way = (h.goal - cf.Position) * V3.new(1, 0, 1)
				local far = get(self.server, h, "WalkSpeed") * dt
				if way.Magnitude <= far + 0.6 or self.time > h.goalUntil then
					h.goal = nil
					self.walkers[h] = nil
					fire(self.server, h, "MoveToFinished", way.Magnitude <= far + 0.6)
				else
					local to = cf.Position + way.Unit * far
					place(self.server, root, CF.lookAt(to, to + way.Unit))
				end
			end
		end
	end
	-- thrown things
	for node, r in self.flying do
		if node.dead or not node.live or get(r, node, "Anchored") or node.props.Name == "Chassis" then
			self.flying[node] = nil -- a car stands on its wheels
		else
			local v = get(r, node, "AssemblyLinearVelocity") - V3.new(0, get(r, self.workspace, "Gravity") * dt, 0)
			local cf = get(r, node, "CFrame")
			local to = cf.Position + v * dt
			if to.Y < 0.5 then
				self.flying[node] = nil
			elseif node.parent and node.props.Name ~= "HumanoidRootPart" then
				put(r, node, "AssemblyLinearVelocity", v)
				place(r, node, cf + v * dt)
			end
		end
	end
	-- smooth changes
	for t in table.clone(self.tweens) do
		if self.time >= t.began then
			if t.target.dead then
				self.tweens[t] = nil
				continue
			end
			local first = not t.from
			t.from = t.from or {}
			local one = math.max(t.info.Time, 1e-3)
			local rounds = if t.info.RepeatCount < 0 then math.huge else t.info.RepeatCount + 1
			local u = (self.time - t.began) / one
			if t.info.Reverses then
				u /= 2
			end
			local done = u >= rounds
			local at = if done then (if t.info.Reverses then 0 else 1) else u % 1
			if t.info.Reverses and not done then
				at = 1 - math.abs(at * 2 - 1)
			end
			for k, goal in t.goals do
				if first then
					t.from[k] = readMember(t.realm, t.target, k, classes[t.target.class].members[k])
				end
				local v = mix(t.from[k], goal, at)
				if k == "CFrame" then
					place(t.realm, t.target, v)
				elseif k == "Position" and isA(t.target, "BasePart") then
					put(t.realm, t.target, "CFrame", CF.new(v) * get(t.realm, t.target, "CFrame").Rotation)
				else
					put(t.realm, t.target, k, v)
				end
			end
			if done then
				self.tweens[t] = nil
				fire(t.realm, t, "Completed", E.PlaybackState.Completed)
			end
		end
	end
	-- everything that was waiting
	local h = self.heap
	while h[1] and h[1].when <= self.time + 1e-9 do
		local job = pop(h)
		if type(job.f) == "thread" then
			if not self.cancelled[job.f] then
				if self.prof then
					local k = "?"
					for level = 0, 8 do
						local s, l = debug.info(job.f, level, "sl")
						if s and s:find("DreamCity") then
							k = s .. ":" .. l
							break
						end
					end
					local t0 = os.clock()
					self:resume(job.f, table.unpack(job.args, 1, job.args.n))
					self.prof[k] = (self.prof[k] or 0) + os.clock() - t0
				else
					self:resume(job.f, table.unpack(job.args, 1, job.args.n))
				end
			end
		else
			self:spawn(job.f, table.unpack(job.args, 1, job.args.n))
		end
	end
	self:flush()
	for _, r in table.clone(self.realms) do
		fire(r, run, "Heartbeat", dt)
		fire(r, run, "PostSimulation", dt)
	end
	self:flush()
end
function W:advance(seconds, dt)
	dt = dt or 1 / 30
	local stop = self.time + seconds - 1e-9
	while self.time < stop do
		self:step(math.min(dt, stop - self.time + 1e-6))
	end
end

-- what a player does --------------------------------------------------------------------------------------------------------------------------------------------
function W:put(realm, cf)
	local p = realm.player
	if p.humanoid.seat then
		self:leave(p.humanoid)
	end
	place(self.server, p.root, cf)
	realm.lastSeen = cf.Position
	put(realm, realm.camera, "CFrame", CF.lookAt((cf * CF.new(0, 3.5, 9)).Position, cf.Position + V3.new(0, 1.5, 0)))
end
function W:where(realm)
	return get(self.server, realm.player.root, "CFrame").Position
end
-- where a prompt hangs: on a part, or on an attachment of a part
function W.placeOf(realm, node)
	return if node.class == "Attachment" then (get(realm, node.parent, "CFrame") * get(realm, node, "CFrame")).Position else get(realm, node, "CFrame").Position
end
-- presses the key of a prompt. The device must show the prompt, and the server checks everything again.
function W:press(realm, prompt)
	local part = prompt.parent
	local far = (W.placeOf(realm, part) - get(realm, realm.player.root, "CFrame").Position).Magnitude
	if not visible(realm, prompt) then
		return false, "not on this device"
	elseif not get(realm, prompt, "Enabled") then
		return false, "switched off"
	elseif far > get(realm, prompt, "MaxActivationDistance") then
		return false, "too far: " .. math.floor(far * 10) / 10 .. " of " .. get(realm, prompt, "MaxActivationDistance")
	end
	fire(self.server, prompt, "Triggered", see(self.server, realm.player))
	fire(realm, prompt, "Triggered", see(realm, realm.player))
	self:flush()
	return true
end
function W:click(realm, detector)
	fire(self.server, detector, "MouseClick", see(self.server, realm.player))
	fire(realm, detector, "MouseClick", see(realm, realm.player))
	self:flush()
end
-- clicks a button on the screen: it must be visible and nothing may cover it
function W:tap(realm, button)
	local n = button
	while n and isA(n, "GuiObject") do
		if not get(realm, n, "Visible") then
			return false, "not visible"
		end
		n = n.parent
	end
	if button.dead or not button.live then
		return false, "gone"
	end
	fire(realm, button, "MouseButton1Click")
	fire(realm, button, "Activated", nil, 1)
	self:flush()
	return true
end
local function input(realm, fields)
	local node = newNode("InputObject", realm)
	for k, v in fields do
		node.props[k] = v
	end
	return node
end
function W:key(realm, code, down)
	local item = (E.KeyCode :: any)[code]
	realm.keys[item] = down or nil
	local node = input(realm, { KeyCode = item, UserInputType = E.UserInputType.Keyboard, UserInputState = if down then E.UserInputState.Begin else E.UserInputState.End, Position = V3.zero })
	-- actions first: the one with the highest priority
	local best
	for _, a in realm.actions do
		if table.find(a.keys, item) and (not best or a.priority > best.priority) then
			best = a
		end
	end
	local sunk = false
	if best then
		self:spawn(function()
			local r = best.f("action", if down then E.UserInputState.Begin else E.UserInputState.End, see(realm, node))
			sunk = r ~= E.ContextActionResult.Pass
		end)
	end
	fire(realm, self.services.UserInputService, if down then "InputBegan" else "InputEnded", see(realm, node), sunk)
	if code == "Space" and down and not sunk then
		fire(realm, self.services.UserInputService, "JumpRequest")
		if realm.player.humanoid.seat then
			self:leave(realm.player.humanoid)
		end
	end
	self:flush()
end
-- walks onto something: both sides feel it
function W:touch(realm, node)
	for _, r in { self.server, realm } do
		fire(r, node, "Touched", see(r, realm.player.root))
	end
	self:flush()
end
function W:point(realm, x, y, what)
	realm.mouse = rb.Vector2.new(x, y + 58)
	local node = input(realm, { KeyCode = "Unknown", UserInputType = if what == "InputChanged" then E.UserInputType.MouseMovement else E.UserInputType.MouseButton1, UserInputState = E.UserInputState.Change, Position = V3.new(x, y, 0) })
	fire(realm, self.services.UserInputService, what, see(realm, node), false)
	self:flush()
end
function W:find(realm, from, f)
	for _, n in descend(realm, from) do
		if f(n) then
			return n
		end
	end
	return nil
end
function W:findAll(realm, from, f)
	local list = {}
	for _, n in descend(realm, from) do
		if f(n) then
			table.insert(list, n)
		end
	end
	return list
end
function W:module(realm, path)
	-- a script module as this side sees it: "client/Rides" and so on
	for node, m in realm.modules do
		if node.props.Name == path then
			return m.result
		end
	end
	return nil
end
return W
