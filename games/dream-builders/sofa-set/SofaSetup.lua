--[[
	DREAM BUILDERS - PENTHOUSE SOFA SET SETUP
	Paste all of this into the Studio Command Bar (Edit mode, not Play) and press Enter.

	With CONFIRM left empty it only looks and prints a report. It changes nothing.
	With CONFIRM set to APPLY SOFA it sets colours, glass and collisions, and adds 4 seats.
	If anything is not exactly as expected, it stops before changing anything.
	Ctrl+Z undoes it.
]]

local CONFIRM = ""
local PLACE_NAME_STARTS_WITH = "DreamBuilders_TEST_"

local TAG = "[SofaSetup]"
local TOLERANCE = 0.05
local RunService = game:GetService("RunService")
local ChangeHistoryService = game:GetService("ChangeHistoryService")
local Workspace = game:GetService("Workspace")

local Fidelity = Enum.CollisionFidelity
local Material = Enum.Material

--[[ size: studs, as exported.  solid: players bump into it.  shape: how the bump shape follows the mesh.
	The brass base and pillows are not solid, so nobody trips on them.
	The rug is not solid, so nobody steps up onto it (it is only 0.05 studs thick). ]]
local PARTS = {
	{ piece = "Sofa", name = "Sofa_Frame", size = Vector3.new(11, 1.8, 8), color = Color3.fromRGB(222, 213, 197), material = Material.Fabric, transparency = 0, solid = true, shape = Fidelity.PreciseConvexDecomposition },
	{ piece = "Sofa", name = "Sofa_Cushions", size = Vector3.new(10.333, 2.023, 7.342), color = Color3.fromRGB(236, 229, 217), material = Material.Fabric, transparency = 0, solid = true, shape = Fidelity.PreciseConvexDecomposition },
	{ piece = "Sofa", name = "Sofa_Pillows", size = Vector3.new(8.87, 1.5, 4.23), color = Color3.fromRGB(169, 104, 60), material = Material.Fabric, transparency = 0, solid = false, shape = Fidelity.Box },
	{ piece = "Sofa", name = "Sofa_Plinth", size = Vector3.new(10.6, 0.2, 7.6), color = Color3.fromRGB(184, 147, 90), material = Material.Metal, transparency = 0, solid = false, shape = Fidelity.Box },
	{ piece = "CoffeeTable", name = "Table_Glass", size = Vector3.new(4.333, 0.08, 2.667), color = Color3.fromRGB(207, 230, 230), material = Material.Glass, transparency = 0.65, solid = true, shape = Fidelity.Hull },
	{ piece = "CoffeeTable", name = "Table_Stone", size = Vector3.new(1.267, 1.177, 1.247), color = Color3.fromRGB(90, 85, 82), material = Material.Marble, transparency = 0, solid = true, shape = Fidelity.Hull },
	{ piece = "CoffeeTable", name = "Table_Brass", size = Vector3.new(1.183, 1.177, 1.095), color = Color3.fromRGB(184, 147, 90), material = Material.Metal, transparency = 0, solid = true, shape = Fidelity.Hull },
	{ piece = "Rug", name = "Rug_Field", size = Vector3.new(9, 0.05, 6), color = Color3.fromRGB(207, 196, 178), material = Material.Carpet, transparency = 0, solid = false, shape = Fidelity.Box },
	{ piece = "Rug", name = "Rug_Border", size = Vector3.new(8.4, 0.05, 5.4), color = Color3.fromRGB(173, 159, 138), material = Material.Carpet, transparency = 0, solid = false, shape = Fidelity.Box },
}

--[[ Seat positions measured on the model, in studs from the floor centre of the sofa. turn: degrees. ]]
local SEATS = {
	{ name = "SofaSeat_Left", at = Vector3.new(2.2, 1.41, 1.7), turn = 0 },
	{ name = "SofaSeat_Middle", at = Vector3.new(-0.8, 1.41, 1.7), turn = 0 },
	{ name = "SofaSeat_Side", at = Vector3.new(-3.1, 1.41, 0.1), turn = -90 },
	{ name = "SofaSeat_Daybed", at = Vector3.new(-3.1, 1.41, -2.9), turn = -90 },
}
local SEAT_SIZE = Vector3.new(2, 0.2, 1.6)
local FRAME_CENTRE = Vector3.new(0, 1.1, 0)
local FRAME_TO_CUSHIONS = Vector3.new(-0.32, 0.713, -0.309)
local FRAME_TO_PILLOWS = Vector3.new(0.137, 1.142, 0.665)

local problems = {}
local function problem(text)
	table.insert(problems, text)
end

local function near(a, b)
	return (a - b).Magnitude <= TOLERANCE
end

local function sizeText(v)
	return string.format("%.2f x %.2f x %.2f", v.X, v.Y, v.Z)
end

--[[ Same size, whichever way round the importer turned the axes ]]
local function sameSize(a, b)
	local p, q = { a.X, a.Y, a.Z }, { b.X, b.Y, b.Z }
	table.sort(p)
	table.sort(q)
	return near(Vector3.new(p[1], p[2], p[3]), Vector3.new(q[1], q[2], q[3]))
end

local function sameValue(a, b)
	if typeof(a) == "number" and typeof(b) == "number" then
		return math.abs(a - b) < 0.001
	elseif typeof(a) == "Color3" and typeof(b) == "Color3" then
		return math.abs(a.R - b.R) + math.abs(a.G - b.G) + math.abs(a.B - b.B) < 0.01
	end
	return a == b
end

--[[ Works out which way the sofa faces from where its cushions and pillows are ]]
local function findSofaCFrame(frame, cushions, pillows)
	local toCushions = frame.CFrame:PointToObjectSpace(cushions.CFrame.Position)
	local toPillows = frame.CFrame:PointToObjectSpace(pillows.CFrame.Position)
	for x = 0, 3 do
		for y = 0, 3 do
			for z = 0, 3 do
				local turn = CFrame.Angles(math.rad(90 * x), math.rad(90 * y), math.rad(90 * z))
				if near(turn * FRAME_TO_CUSHIONS, toCushions) and near(turn * FRAME_TO_PILLOWS, toPillows) then
					return frame.CFrame * turn * CFrame.new(-FRAME_CENTRE)
				end
			end
		end
	end
	return nil
end

--[[ 1. CHECKS. Nothing is changed in this part. ]]
if not RunService:IsStudio() or RunService:IsRunning() then
	problem("Studio must be in Edit mode. Press Stop first.")
end
if string.sub(game.Name, 1, #PLACE_NAME_STARTS_WITH) ~= PLACE_NAME_STARTS_WITH then
	problem("This place is called '" .. game.Name .. "'. Expected a name starting with '" .. PLACE_NAME_STARTS_WITH .. "'.")
end

local found, foundInPiece, neededInPiece = {}, {}, {}
for _, spec in ipairs(PARTS) do
	found[spec.name] = {}
	foundInPiece[spec.piece] = 0
	neededInPiece[spec.piece] = (neededInPiece[spec.piece] or 0) + 1
end
for _, item in ipairs(Workspace:GetDescendants()) do
	if item:IsA("MeshPart") and found[item.Name] then
		table.insert(found[item.Name], item)
	end
end
for _, spec in ipairs(PARTS) do
	local count = #found[spec.name]
	if count > 1 then
		problem(spec.name .. " is in Workspace " .. count .. " times. Keep one copy, run this, then duplicate it.")
	end
	if count > 0 then
		foundInPiece[spec.piece] = foundInPiece[spec.piece] + 1
	end
end

local pieceCount = 0
for piece, count in pairs(foundInPiece) do
	if count == 0 then
		print(TAG, piece .. " is not in Workspace, so it is skipped.")
	elseif count < neededInPiece[piece] then
		problem(piece .. " has only " .. count .. " of its " .. neededInPiece[piece] .. " parts. Import it again.")
	else
		pieceCount = pieceCount + 1
	end
end
if pieceCount == 0 and #problems == 0 then
	problem("None of the sofa set is in Workspace. Import the FBX files first.")
end

local changes = {}
local function plan(part, property, value)
	table.insert(changes, { part = part, property = property, old = part[property], new = value })
end
for _, spec in ipairs(PARTS) do
	local part = found[spec.name][1]
	if part then
		if not sameSize(part.Size, spec.size) then
			problem(spec.name .. " is " .. sizeText(part.Size) .. " studs. Expected " .. sizeText(spec.size) .. ". Import again with Scale Unit on Studs.")
		end
		if part:FindFirstChildWhichIsA("SurfaceAppearance") or part.TextureID ~= "" then
			print(TAG, "Note: " .. spec.name .. " has a texture, which can hide the new colour.")
		end
		plan(part, "Color", spec.color)
		plan(part, "Material", spec.material)
		plan(part, "Transparency", spec.transparency)
		plan(part, "Anchored", true)
		plan(part, "CanCollide", spec.solid)
		plan(part, "CanTouch", spec.solid)
		plan(part, "CanQuery", spec.solid)
		plan(part, "CollisionFidelity", spec.shape)
	end
end

local frame = found["Sofa_Frame"][1]
local sofaCFrame = nil
if frame and foundInPiece["Sofa"] == neededInPiece["Sofa"] and #problems == 0 then
	sofaCFrame = findSofaCFrame(frame, found["Sofa_Cushions"][1], found["Sofa_Pillows"][1])
	if not sofaCFrame then
		problem("The sofa's parts have moved apart or are mirrored, so the seats can't be placed. Import Sofa.fbx again.")
	elseif sofaCFrame.UpVector.Y < 0.999 then
		problem("The sofa is tilted. Stand it flat on the floor first.")
	end
	for _, seat in ipairs(SEATS) do
		if frame.Parent:FindFirstChild(seat.name) then
			problem(seat.name .. " is already there, so this sofa has been set up before. Undo that or delete the old seats first.")
		end
	end
end

--[[ 2. REPORT ]]
local toChange = 0
for _, change in ipairs(changes) do
	if not sameValue(change.old, change.new) then
		toChange = toChange + 1
	end
end
local seatsToAdd = if sofaCFrame then #SEATS else 0

if #problems > 0 then
	warn(TAG, "STOPPED. Nothing was changed. " .. #problems .. " problem(s):")
	for _, text in ipairs(problems) do
		warn(TAG, " - " .. text)
	end
elseif CONFIRM ~= "APPLY SOFA" then
	for _, change in ipairs(changes) do
		if not sameValue(change.old, change.new) then
			print(TAG, "would set " .. change.part.Name .. "." .. change.property .. ": " .. tostring(change.old) .. " -> " .. tostring(change.new))
		end
	end
	print(TAG, "CHECK PASSED. Nothing was changed. Ready to set " .. toChange .. " properties and add " .. seatsToAdd .. " seats.")
	print(TAG, "To do it, put APPLY SOFA between the quotes after CONFIRM and run it again.")
else
	--[[ 3. APPLY, then read everything back. Any failure puts it all back. ]]
	local gotRecording, recording = pcall(function()
		return ChangeHistoryService:TryBeginRecording("SofaSetup", "Set up sofa set")
	end)
	if not gotRecording then
		recording = nil
	end
	if not recording then
		pcall(function()
			ChangeHistoryService:SetWaypoint("Before sofa setup")
		end)
	end

	local newSeats = {}
	local ok, message = pcall(function()
		for _, change in ipairs(changes) do
			change.part[change.property] = change.new
		end
		if sofaCFrame then
			for _, info in ipairs(SEATS) do
				local seat = Instance.new("Seat")
				table.insert(newSeats, seat)
				seat.Name = info.name
				seat.Size = SEAT_SIZE
				seat.Transparency = 1
				seat.Anchored = true
				seat.CanCollide = true
				seat.CFrame = sofaCFrame * CFrame.new(info.at) * CFrame.Angles(0, math.rad(info.turn), 0)
				seat.Parent = frame.Parent
			end
		end
		for _, change in ipairs(changes) do
			local now = change.part[change.property]
			if not sameValue(now, change.new) then
				error(change.part.Name .. "." .. change.property .. " is " .. tostring(now) .. " instead of " .. tostring(change.new), 0)
			end
		end
	end)

	local notRestored = 0
	if not ok then
		for _, seat in ipairs(newSeats) do
			seat:Destroy()
		end
		for i = #changes, 1, -1 do
			local change = changes[i]
			pcall(function()
				change.part[change.property] = change.old
			end)
			if not sameValue(change.part[change.property], change.old) then
				notRestored = notRestored + 1
			end
		end
	end

	pcall(function()
		if recording then
			ChangeHistoryService:FinishRecording(recording, if ok then Enum.FinishRecordingOperation.Commit else Enum.FinishRecordingOperation.Cancel)
		else
			ChangeHistoryService:SetWaypoint("Sofa setup")
		end
	end)

	if ok then
		print(TAG, "DONE. Set " .. toChange .. " properties and added " .. #newSeats .. " seats. All " .. #changes .. " settings read back correctly.")
		print(TAG, "Next: press Play and sit on every seat. Ctrl+Z in Edit mode undoes this.")
	elseif notRestored == 0 then
		warn(TAG, "FAILED, and everything was put back. Reason: " .. tostring(message))
	else
		warn(TAG, "FAILED, and " .. notRestored .. " settings could not be put back. Close the place without saving. Reason: " .. tostring(message))
	end
end
