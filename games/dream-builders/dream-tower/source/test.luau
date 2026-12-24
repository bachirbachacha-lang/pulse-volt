-- lune run test : reads the finished place back and tries the doors and lifts with pretend players
local fs, serde, luau, rb = require("@lune/fs"), require("@lune/serde"), require("@lune/luau"), require("@lune/roblox")
local g = rb.deserializePlace(fs.readFile("../DreamBuilders_TEST_Penthouse.rbxl")); local ws = g:GetService("Workspace"); local tower = ws:FindFirstChild("DreamTower")
local J = serde.decode("json", fs.readFile("tower.json"))
local function V3(t) return rb.Vector3.new(t[1], t[2], t[3]) end
local pass, fail = 0, 0
local function check(n, c, x) if c then pass += 1; print("ok   " .. n) else fail += 1; print("FAIL " .. n .. "  " .. tostring(x)) end end
local all = tower:GetDescendants(); local parts, seats, lights, gui, models, maxd = {}, 0, 0, 0, 0, 0
for _, x in all do if x:IsA("BasePart") then table.insert(parts, x) end; if x.ClassName == "Seat" then seats += 1 elseif x.ClassName == "PointLight" then lights += 1 elseif x.ClassName == "SurfaceGui" then gui += 1 elseif x.ClassName == "Model" then models += 1 end end
print(#parts, "parts", seats, "seats", lights, "lights", gui, "signs", models, "models", #all, "instances")
check("part count matches the design", #parts == #J.parts - 1, #parts)
-- positions and sizes: every part must have its own partner in the design within 0.002 studs
local bag = {}; local function cell(x, y, z) x, y, z = x + 0, y + 0, z + 0; return x .. "," .. y .. "," .. z end
for _, p in J.parts do if not p.spawn then local k = cell(p.c[1] // 1, p.c[2] // 1, p.c[3] // 1); bag[k] = bag[k] or {}; table.insert(bag[k], p) end end
local miss = 0
for _, x in parts do local p, s = x.CFrame.Position, x.Size; local hit = false
	for i = (p.X - 0.01) // 1, (p.X + 0.01) // 1 do for j = (p.Y - 0.01) // 1, (p.Y + 0.01) // 1 do for k = (p.Z - 0.01) // 1, (p.Z + 0.01) // 1 do
		local L = bag[cell(i, j, k)]; if L and not hit then for n, q in L do if q.n == x.Name and (V3(q.c) - p).Magnitude < 0.002 and (V3(q.s) - s).Magnitude < 0.002 then hit = true; table.remove(L, n); break end end end
	end end end
	if not hit then miss += 1; print('  no partner:', x.Name, x.Parent.Name, p, s) end end
check("every position and size matches the design", miss == 0, miss)
local loose, badseat = 0, 0
for _, x in parts do if not x.Anchored then local w = x:FindFirstChildOfClass("Weld"); if not w or not w.Part0 or (w.Part0.CFrame * w.C0).Position ~= w.Part0.CFrame.Position and ((w.Part0.CFrame * w.C0).Position - x.CFrame.Position).Magnitude > 0.01 or not w.Part0.Anchored then loose += 1 end end; if x.ClassName == "Seat" and x.CFrame.UpVector.Y < 0.99 then badseat += 1 end end
check("nothing loose: every unanchored part is a door handle welded to its door", loose == 0, loose); check("all seats upright", badseat == 0, badseat)
local sp = ws:FindFirstChildOfClass("SpawnLocation"); check("spawn faces the entrance", sp and sp.CFrame.LookVector.Z > 0.99 and sp.CFrame.Position.Z < -50)
-- run the real server script
local V, CF = rb.Vector3, rb.CFrame
local prompts, clicks, delays, players = {}, {}, {}, {}
local function person(pos) local c = { cf = CF.new(pos) }; local root = setmetatable({}, { __index = function(_, k) if k == "Position" then return c.cf.Position end end }); c.FindFirstChild = function(_, n) return n == "HumanoidRootPart" and root or nil end; c.GetPivot = function() return c.cf end; c.PivotTo = function(_, cf) c.cf = cf end
	local p = { Character = c, RequestStreamAroundAsync = function() end }; table.insert(players, p); return p end
local now, waits = 0, 0
local mock = { Players = { GetPlayers = function() return players end }, TweenService = { Create = function(_, part, info, goal) return { Play = function() part.CFrame = goal.CFrame end } end } }
local function signal(list, o) return { Connect = function(_, f) table.insert(list, { o = o, f = f }) end } end
local inst = { new = function(cls) local o = {}; o[if cls == "ClickDetector" then "MouseClick" else "Triggered"] = signal(if cls == "ClickDetector" then clicks else prompts, o); return o end }
local stop = false; local tick = function() end
local env = setmetatable({ game = { GetService = function(_, n) return mock[n] end }, script = { Parent = tower }, Instance = inst, TweenInfo = { new = function() return {} end }, Enum = { EasingStyle = {}, EasingDirection = {} }, CFrame = CF, Vector3 = V,
	task = { wait = function(t) if t == 0.25 then coroutine.yield() end; now += t or 0 end, delay = function(t, f) table.insert(delays, { t, f }) end, spawn = function(f) f() end } }, { __index = _G })
env.math, env.table, env.ipairs, env.pcall, env.string = math, table, ipairs, pcall, string
rb.implementProperty("BasePart", "Position", function(p) return p.CFrame.Position end)
-- Lune has no Position on BasePart, so read it from the CFrame in this test only
local src = fs.readFile("TowerServer.lua"):gsub("closed%.Position", "closed.Position"):gsub("finish%.zone%.Position", "finish.zone.CFrame.Position")
local main = luau.load(src, { debugName = "TowerServer", environment = env })
local co = coroutine.create(main); local ok, e = coroutine.resume(co); check("server script starts", ok and coroutine.status(co) == "suspended", e)
local doors, calls = {}, {}; for _, p in prompts do if p.o.ActionText == "Open" then table.insert(doors, p) else table.insert(calls, p) end end
print(#doors, "doors", #calls, "call buttons", #clicks, "floor buttons")
check("every door, call button and floor button is wired", #doors == 194 and #calls == 20 and #clicks == 200)
local bad = 0
for _, p in doors do local l = p.o.Parent; local a = l.CFrame; p.f(); local b = l.CFrame; local h = l:GetAttribute("Hinge")
	if l.CanCollide then bad += 1 end
	if h then if ((a * CF.new(h, 0, 0)).Position - (b * CF.new(h, 0, 0)).Position).Magnitude > 0.01 or (a.Position - b.Position).Magnitude < 1.5 or math.abs(math.abs(h) - l.Size.X / 2) > 0.01 then bad += 1 end elseif (a.Position - b.Position).Magnitude < 4 then bad += 1 end
	p.f(); if (l.CFrame.Position - a.Position).Magnitude > 0.01 or not l.CanCollide then bad += 1 end end
check("all doors swing on their hinge edge, open and close again", bad == 0, bad)
local zones = {}; for _, x in parts do if x:GetAttribute("Lift") == "zone" then zones[x:GetAttribute("Shaft") .. "_" .. x:GetAttribute("Level")] = x end end
local function press(p, s, f, t) for _, c in clicks do local b = c.o.Parent; if b:GetAttribute("Shaft") == s and b:GetAttribute("Level") == f and b:GetAttribute("GoTo") == t then c.f(p) end end end
local rider, other = person(V.new(0, 3, -60)), person(V.new(0, 3, -60)); bad = 0
for s = 1, 2 do for f = 1, 10 do for t = 1, 10 do rider.Character.cf = zones[s .. "_" .. f].CFrame * CF.new(1, 1, -1.5); other.Character.cf = CF.new(0, 3, 0); press(rider, s, f, t)
	if (rider.Character.cf.Position - (zones[s .. "_" .. t].CFrame * CF.new(1, 1, -1.5)).Position).Magnitude > 0.01 or (other.Character.cf.Position - V.new(0, 3, 0)).Magnitude > 0.01 then bad += 1 end end end end
check("200 lift trips land in the right cabin and leave others behind", bad == 0, bad)
rider.Character.cf = CF.new(0, 3, 0); press(rider, 1, 1, 10); check("pressing from outside the lift does nothing", (rider.Character.cf.Position - V.new(0, 3, 0)).Magnitude < 0.01)
local ent = {}; for _, x in parts do if x:GetAttribute("Door") == "auto" then table.insert(ent, x) end end
rider.Character.cf = CF.new(0, 3, -45); coroutine.resume(co); local x1 = math.abs(ent[1].CFrame.Position.X); rider.Character.cf = CF.new(0, 3, -90); coroutine.resume(co); local x2 = math.abs(ent[1].CFrame.Position.X)
check("entrance opens when someone is near and shuts after", #ent == 2 and x1 > 7 and x2 < 3.5 and ent[1].CanCollide, x1 .. " " .. x2)
print(pass .. " passed, " .. fail .. " failed")
