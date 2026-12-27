--!strict
-- DREAM CITY: steam, water, bubbles, sparkles and confetti. The pictures they use ship inside Roblox.
local Particles = {}

local SMOKE = "rbxasset://textures/particles/smoke_main.dds"
local SPARK = "rbxasset://textures/particles/sparkles_main.dds"
local FIRE = "rbxasset://textures/particles/fire_main.dds"

local function fade(from: number, to: number?): NumberSequence
	return NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.15, from),
		NumberSequenceKeypoint.new(1, to or 1),
	})
end
local function hex(colour: string): ColorSequence
	return ColorSequence.new(Color3.fromHex(colour))
end
local function mixed(...: string): ColorSequence
	local list = { ... }
	local points = {}
	for i, colour in list do
		points[i] = ColorSequenceKeypoint.new((i - 1) / (#list - 1), Color3.fromHex(colour))
	end
	return ColorSequence.new(points)
end

local looks: { [string]: { [string]: any } } = {
	steam = { Texture = SMOKE, Color = hex("#ffffff"), Size = NumberSequence.new(0.5, 1.9), Transparency = fade(0.75), Lifetime = NumberRange.new(1.2, 2), Rate = 9, Speed = NumberRange.new(1.2, 2.2), SpreadAngle = Vector2.new(14, 14), Acceleration = Vector3.new(0, 0.8, 0) },
	mist = { Texture = SMOKE, Color = hex("#eef6ff"), Size = NumberSequence.new(1, 3), Transparency = fade(0.85), Lifetime = NumberRange.new(1.5, 2.4), Rate = 8, Speed = NumberRange.new(0.6, 1.4), SpreadAngle = Vector2.new(40, 40) },
	shower = { Texture = SPARK, Color = hex("#cfe9ff"), Size = NumberSequence.new(0.16), Transparency = NumberSequence.new(0.25), Lifetime = NumberRange.new(0.5, 0.6), Rate = 190, Speed = NumberRange.new(13, 15), SpreadAngle = Vector2.new(9, 9), Acceleration = Vector3.new(0, -12, 0), EmissionDirection = Enum.NormalId.Bottom },
	drops = { Texture = SPARK, Color = hex("#d8eeff"), Size = NumberSequence.new(0.14), Transparency = NumberSequence.new(0.3), Lifetime = NumberRange.new(0.2, 0.35), Rate = 40, Speed = NumberRange.new(2, 3), SpreadAngle = Vector2.new(55, 55), Acceleration = Vector3.new(0, -18, 0) },
	bubbles = { Texture = SPARK, Color = hex("#ffffff"), Size = NumberSequence.new(0.35, 0.1), Transparency = fade(0.25), Lifetime = NumberRange.new(0.5, 1), Rate = 90, Speed = NumberRange.new(0.4, 1.2), SpreadAngle = Vector2.new(25, 25) },
	jet = { Texture = SPARK, Color = hex("#dff2ff"), Size = NumberSequence.new(0.35, 0.6), Transparency = fade(0.3), Lifetime = NumberRange.new(1, 1.2), Rate = 130, Speed = NumberRange.new(13, 15), SpreadAngle = Vector2.new(13, 13), Acceleration = Vector3.new(0, -26, 0) },
	splash = { Texture = SPARK, Color = hex("#d8eeff"), Size = NumberSequence.new(0.4, 0.1), Transparency = fade(0.2), Lifetime = NumberRange.new(0.5, 0.9), Rate = 0, Speed = NumberRange.new(9, 15), SpreadAngle = Vector2.new(35, 35), Acceleration = Vector3.new(0, -32, 0) },
	flame = { Texture = FIRE, Color = mixed("#fff1b8", "#ff9a3c", "#d8432b"), Size = NumberSequence.new(1.5, 0.2), Transparency = fade(0.2), Lifetime = NumberRange.new(0.5, 0.9), Rate = 26, Speed = NumberRange.new(1.5, 3), SpreadAngle = Vector2.new(8, 8), LightEmission = 0.8, LightInfluence = 0 },
	incense = { Texture = SMOKE, Color = hex("#e9e4da"), Size = NumberSequence.new(0.15, 0.7), Transparency = fade(0.6), Lifetime = NumberRange.new(1.6, 2.4), Rate = 7, Speed = NumberRange.new(0.8, 1.4), SpreadAngle = Vector2.new(6, 6) },
	sparkle = { Texture = SPARK, Color = mixed("#fff6cf", "#ffd75e"), Size = NumberSequence.new(0.5, 0.1), Transparency = fade(0), Lifetime = NumberRange.new(0.6, 1.2), Rate = 0, Speed = NumberRange.new(3, 7), SpreadAngle = Vector2.new(180, 180), LightEmission = 0.8, LightInfluence = 0 },
	hearts = { Texture = SPARK, Color = mixed("#ffd1e0", "#ff6f9f"), Size = NumberSequence.new(0.55, 0.15), Transparency = fade(0), Lifetime = NumberRange.new(0.8, 1.3), Rate = 0, Speed = NumberRange.new(2, 4), SpreadAngle = Vector2.new(60, 60), LightEmission = 0.5, LightInfluence = 0 },
	confetti = { Texture = "", Color = mixed("#ff5e7a", "#ffd75e", "#5ed0ff", "#7be07b"), Size = NumberSequence.new(0.28), Transparency = NumberSequence.new(0, 0.4), Lifetime = NumberRange.new(1.6, 2.6), Rate = 0, Speed = NumberRange.new(14, 24), SpreadAngle = Vector2.new(50, 50), Acceleration = Vector3.new(0, -22, 0), Drag = 1.5, RotSpeed = NumberRange.new(-260, 260), Rotation = NumberRange.new(0, 360) },
	petals = { Texture = "", Color = mixed("#fffaf5", "#f7b6c8", "#fbe3ea"), Size = NumberSequence.new(0.34), Transparency = NumberSequence.new(0, 0.3), Lifetime = NumberRange.new(3, 4.5), Rate = 0, Speed = NumberRange.new(9, 15), SpreadAngle = Vector2.new(45, 45), Acceleration = Vector3.new(0, -7, 0), Drag = 1.4, RotSpeed = NumberRange.new(-140, 140), Rotation = NumberRange.new(0, 360) },
	sleep = { Texture = SPARK, Color = hex("#cfe0ff"), Size = NumberSequence.new(0.25, 0.6), Transparency = fade(0.3), Lifetime = NumberRange.new(1.6, 2.4), Rate = 1.5, Speed = NumberRange.new(0.8, 1.2), SpreadAngle = Vector2.new(20, 20) },
	foam = { Texture = SMOKE, Color = hex("#ffffff"), Size = NumberSequence.new(1.2, 4), Transparency = fade(0.55), Lifetime = NumberRange.new(1.2, 2.2), Rate = 0, Speed = NumberRange.new(0.6, 2), SpreadAngle = Vector2.new(80, 80) },
	fall = { Texture = SPARK, Color = hex("#d4edff"), Size = NumberSequence.new(0.7, 1.1), Transparency = fade(0.3), Lifetime = NumberRange.new(0.9, 1.1), Rate = 120, Speed = NumberRange.new(5, 7), SpreadAngle = Vector2.new(16, 16), Acceleration = Vector3.new(0, -22, 0) },
	curtain = { Texture = SPARK, Color = hex("#d4edff"), Size = NumberSequence.new(0.35, 0.5), Transparency = fade(0.3), Lifetime = NumberRange.new(0.7, 0.9), Rate = 28, Speed = NumberRange.new(0.5, 1.5), SpreadAngle = Vector2.new(8, 8), Acceleration = Vector3.new(0, -24, 0), EmissionDirection = Enum.NormalId.Bottom },
	paint = { Texture = SMOKE, Color = hex("#ffffff"), Size = NumberSequence.new(0.6, 2.6), Transparency = fade(0.45), Lifetime = NumberRange.new(0.5, 0.9), Rate = 0, Speed = NumberRange.new(7, 11), SpreadAngle = Vector2.new(25, 25) },
	dust = { Texture = SMOKE, Color = hex("#d8cbb0"), Size = NumberSequence.new(0.6, 2), Transparency = fade(0.7), Lifetime = NumberRange.new(0.5, 0.9), Rate = 0, Speed = NumberRange.new(2, 4), SpreadAngle = Vector2.new(70, 70) },
	powder = { Texture = SMOKE, Color = hex("#ffffff"), Size = NumberSequence.new(0.6, 2.6), Transparency = fade(0.45), Lifetime = NumberRange.new(0.5, 1), Rate = 0, Speed = NumberRange.new(4, 9), SpreadAngle = Vector2.new(50, 50), Acceleration = Vector3.new(0, -9, 0), Drag = 2 },
	-- the weather (client module Sky). LightInfluence 1: the drops are as bright as the light around them
	rain = { Texture = SPARK, Color = hex("#b9c7d6"), Size = NumberSequence.new(0.95), Transparency = NumberSequence.new(0.35), Squash = NumberSequence.new(3), Lifetime = NumberRange.new(0.4), Rate = 0, Speed = NumberRange.new(74, 82), SpreadAngle = Vector2.new(1, 1), EmissionDirection = Enum.NormalId.Bottom, Orientation = Enum.ParticleOrientation.FacingCameraWorldUp, LightInfluence = 1, LightEmission = 0.1 },
	drip = { Texture = SPARK, Color = hex("#d5dfe8"), Size = NumberSequence.new(0.1, 0.55), Transparency = fade(0.45), Lifetime = NumberRange.new(0.18, 0.3), Rate = 0, Speed = NumberRange.new(1.5, 4), SpreadAngle = Vector2.new(60, 60), Acceleration = Vector3.new(0, -26, 0), LightInfluence = 1 },
	haar = { Texture = SMOKE, Color = hex("#e3e7ea"), Size = NumberSequence.new(16, 26), Transparency = fade(0.93), Lifetime = NumberRange.new(5, 8), Rate = 0, Speed = NumberRange.new(0.6, 2), SpreadAngle = Vector2.new(80, 80), RotSpeed = NumberRange.new(-6, 6), Rotation = NumberRange.new(0, 360), LightInfluence = 1 },
	sand = { Texture = SMOKE, Color = hex("#d9ad72"), Size = NumberSequence.new(9, 22), Transparency = fade(0.86), Lifetime = NumberRange.new(1.2, 2), Rate = 0, Speed = NumberRange.new(30, 46), SpreadAngle = Vector2.new(9, 9), EmissionDirection = Enum.NormalId.Front, RotSpeed = NumberRange.new(-20, 20), Rotation = NumberRange.new(0, 360), LightInfluence = 1 },
	grain = { Texture = SPARK, Color = hex("#c79a5c"), Size = NumberSequence.new(0.16), Transparency = NumberSequence.new(0.3), Lifetime = NumberRange.new(0.7, 1.1), Rate = 0, Speed = NumberRange.new(46, 64), SpreadAngle = Vector2.new(8, 8), EmissionDirection = Enum.NormalId.Front, LightInfluence = 1 },
	wall = { Texture = SMOKE, Color = hex("#c99b61"), Size = NumberSequence.new(70, 130), Transparency = fade(0.4), Lifetime = NumberRange.new(4, 6), Rate = 0, Speed = NumberRange.new(4, 14), SpreadAngle = Vector2.new(50, 50), RotSpeed = NumberRange.new(-10, 10), Rotation = NumberRange.new(0, 360), LightInfluence = 1 },
}

function Particles.new(kind: string): ParticleEmitter
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "Particles_" .. kind
	for property, value in looks[kind] do
		if value ~= "" then
			(emitter :: any)[property] = value
		end
	end
	return emitter
end

-- puts particles on a part, always the right way up. offset is measured from the middle of the part, in the world's directions.
function Particles.at(part: BasePart, kind: string, offset: Vector3?): ParticleEmitter
	local holder = Instance.new("Attachment")
	holder.Name = "Holder_" .. kind
	holder.CFrame = part.CFrame:ToObjectSpace(CFrame.new(part.Position + (offset or Vector3.zero)))
	local emitter = Particles.new(kind)
	emitter.Parent = holder
	holder.Parent = part
	return emitter
end

return Particles
