--!strict
-- DREAM CITY: an open umbrella made of small flat pieces of cloth, a shaft and a bent handle.
-- The people open one when it rains (drawn by each device), and you can take one from an umbrella stand (made by the server).
-- The hand holds the point 0,0,0 and the shaft goes up from there.
local Umbrella = {}

export type Piece = { shape: string, size: Vector3, place: CFrame, colour: Color3, metal: boolean? }

local COLOURS = { { "#c4503f", "#c4503f" }, { "#26456e", "#26456e" }, { "#2f6f62", "#e9e4d6" }, { "#26282c", "#26282c" }, { "#e0a63a", "#f4efe2" }, { "#7a4f8f", "#7a4f8f" }, { "#3f7fc4", "#f4f6f8" }, { "#b5476a", "#f3dfe4" } }

-- two colours that belong to a name, so everybody sees the same umbrella
function Umbrella.colours(word: string): (Color3, Color3)
	local n = 0
	for i = 1, #word do
		n += word:byte(i) * i
	end
	local two = COLOURS[n % #COLOURS + 1]
	return Color3.fromHex(two[1]), Color3.fromHex(two[2])
end

-- one flat triangle of cloth is made of two wedges
local function triangle(list: { Piece }, a: Vector3, b: Vector3, c: Vector3, colour: Color3)
	local ab, ac, bc = b - a, c - a, c - b
	local x, y, z = ab:Dot(ab), ac:Dot(ac), bc:Dot(bc)
	if x > y and x > z then
		c, a = a, c
	elseif y > z and y > x then
		a, b = b, a
	end
	ab, ac, bc = b - a, c - a, c - b
	local right = ac:Cross(ab).Unit
	local up = bc:Cross(right).Unit
	local back = bc.Unit
	local tall, first, second = math.abs(ab:Dot(up)), math.abs(ab:Dot(back)), math.abs(ac:Dot(back))
	if first > 0.05 then
		table.insert(list, { shape = "wedge", size = Vector3.new(0.05, tall, first), place = CFrame.fromMatrix((a + b) / 2, right, up, back), colour = colour })
	end
	if second > 0.05 then
		table.insert(list, { shape = "wedge", size = Vector3.new(0.05, tall, second), place = CFrame.fromMatrix((a + c) / 2, -right, up, -back), colour = colour })
	end
end

-- long: from the hand to the top. wide: from side to side. fine: with rounder cloth and ribs
function Umbrella.pieces(one: Color3, two: Color3, long: number, wide: number, fine: boolean): { Piece }
	local list: { Piece } = {}
	local r, drop = wide / 2, wide * 0.2
	local rings = if fine then { { 0, 0 }, { 0.56, 0.3 }, { 1, 1 } } else { { 0, 0 }, { 1, 1 } }
	local function at(ring: number, i: number): Vector3
		local a = i * math.pi / 4 + 0.39
		return Vector3.new(math.cos(a) * r * rings[ring][1], long - drop * rings[ring][2], math.sin(a) * r * rings[ring][1])
	end
	for i = 0, 7 do
		local colour = if i % 2 == 0 then one else two
		triangle(list, at(1, 0), at(2, i), at(2, i + 1), colour)
		if fine then
			triangle(list, at(2, i), at(3, i), at(3, i + 1), colour)
			triangle(list, at(2, i), at(3, i + 1), at(2, i + 1), colour)
			-- a rib under the cloth
			local p, q = at(2, i) - Vector3.new(0, 0.05, 0), at(3, i) - Vector3.new(0, 0.05, 0)
			table.insert(list, { shape = "block", size = Vector3.new(0.04, 0.04, (q - p).Magnitude), place = CFrame.lookAt((p + q) / 2, q), colour = Color3.fromHex("#8d929a"), metal = true })
		end
	end
	local steel, wood = Color3.fromHex("#b9bec6"), Color3.fromHex("#5b3a24")
	table.insert(list, { shape = "tube", size = Vector3.new(0.09, long + 0.1, 0.09), place = CFrame.new(0, long / 2 + 0.05, 0), colour = steel, metal = true })
	table.insert(list, { shape = "tube", size = Vector3.new(0.17, 0.75, 0.17), place = CFrame.new(0, -0.12, 0), colour = wood })
	table.insert(list, { shape = "ball", size = Vector3.new(0.13, 0.2, 0.13), place = CFrame.new(0, long + 0.12, 0), colour = steel, metal = true })
	if fine then
		-- the bent end of the handle
		for i = 1, 5 do
			local a = i * math.pi / 5
			table.insert(list, { shape = "ball", size = Vector3.new(0.17, 0.17, 0.17), place = CFrame.new(0, -0.5 - 0.17 * math.sin(a), 0.17 - 0.17 * math.cos(a)), colour = wood })
		end
	end
	return list
end

-- Hangs the pieces on a part. place: where the hand is, seen from that part. Every piece only looks, nothing bumps into it.
function Umbrella.hang(parent: Instance, on: BasePart, place: CFrame, pieces: { Piece }, name: string)
	for _, piece in pieces do
		local part: BasePart
		local spot = place * piece.place
		if piece.shape == "wedge" then
			part = Instance.new("WedgePart")
			part.Size = piece.size
		else
			local plain = Instance.new("Part")
			part = plain
			part.Size = piece.size
			if piece.shape == "tube" then
				plain.Shape = Enum.PartType.Cylinder
				plain.Size = Vector3.new(piece.size.Y, piece.size.X, piece.size.Z)
				spot *= CFrame.Angles(0, 0, math.pi / 2)
			elseif piece.shape == "ball" then
				local round = Instance.new("SpecialMesh")
				round.MeshType = Enum.MeshType.Sphere
				round.Parent = part
			end
		end
		part.Name = name
		part.Color = piece.colour
		part.Material = if piece.metal then Enum.Material.Metal elseif piece.shape == "wedge" then Enum.Material.Fabric else Enum.Material.SmoothPlastic
		part.CanCollide, part.CanTouch, part.CanQuery, part.Massless = false, false, false, true
		part.CastShadow = piece.shape == "wedge"
		part.CFrame = on.CFrame * spot
		local weld = Instance.new("Weld")
		weld.Part0, weld.Part1, weld.C0 = on, part, spot
		weld.Parent = part
		part.Parent = parent
	end
end

-- An arm that holds something up in front of the shoulder, and where the hand is then (seen from the upper body).
-- joints: the three joints of the right arm, by name. When one is missing, the usual place is used.
export type Joints = { [string]: any }
local BEND = {
	{ "RightShoulder", CFrame.Angles(0, math.rad(24), 0) * CFrame.Angles(math.rad(28), 0, 0) },
	{ "RightElbow", CFrame.Angles(math.rad(98), 0, 0) },
	{ "RightWrist", CFrame.Angles(math.rad(-22), 0, 0) },
} :: { { any } }
function Umbrella.hand(torso: BasePart, joints: Joints): CFrame
	local place = CFrame.identity
	for _, step in BEND do
		local joint = joints[step[1]]
		if not joint then
			return CFrame.new(torso.Size.X * 0.62, 0.1, -torso.Size.Z * 0.95)
		end
		if joint:IsA("Motor6D") then
			place = place * joint.C0 * step[2] * joint.C1:Inverse()
		else
			local first, second = joint.Attachment0, joint.Attachment1
			if not first or not second then
				return CFrame.new(torso.Size.X * 0.62, 0.1, -torso.Size.Z * 0.95)
			end
			place = place * first.CFrame * step[2] * second.CFrame:Inverse()
		end
	end
	return place
end
function Umbrella.bend(joints: Joints)
	for _, step in BEND do
		local joint = joints[step[1]]
		if joint then
			joint.Transform = step[2]
		end
	end
end

-- the umbrella stands in the hand and leans a little, so its middle is above the head
function Umbrella.lean(hand: Vector3, over: Vector3): CFrame
	local up = (over - hand).Unit
	local side = up:Cross(Vector3.zAxis)
	side = if side.Magnitude < 0.05 then Vector3.xAxis else side.Unit
	return CFrame.fromMatrix(hand, side, up, side:Cross(up).Unit)
end

return Umbrella
