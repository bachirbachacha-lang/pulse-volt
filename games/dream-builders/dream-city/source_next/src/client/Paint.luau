--!strict
-- DREAM CITY: a small box of pencils. Every picture on every screen is drawn with these flat shapes.
-- A pad is 100 units high. How wide it is depends on the screen, so round things stay round.
local Paint = {}

export type Pad = { frame: GuiObject, w: number, h: number }
type Extra = { [string]: any }?

local BOLD, PLAIN = Enum.Font.GothamBold, Enum.Font.GothamMedium

local colours: { [string]: Color3 } = {}
local function hex(text: string): Color3
	local found = colours[text]
	if not found then
		found = Color3.fromHex(text)
		colours[text] = found
	end
	return found
end
Paint.hex = hex

-- numbers that look random but are the same on every device
function Paint.chance(i: number): number
	local s = math.sin(i * 127.1 + 311.7) * 43758.5453
	return s - math.floor(s)
end
function Paint.loop(t: number, seconds: number): number
	return (t % seconds) / seconds
end
function Paint.ease(x: number): number
	local u = math.clamp(x, 0, 1)
	return u * u * (3 - 2 * u)
end
function Paint.mix(a: number, b: number, u: number): number
	return a + (b - a) * u
end

local function finish(thing: any, extra: Extra)
	if extra then
		for name, value in extra do
			if name == "round" then
				local corner = Instance.new("UICorner")
				corner.CornerRadius = UDim.new(value, 0)
				corner.Parent = thing
			elseif name == "to" then
				-- a second colour at the bottom
				local gradient = Instance.new("UIGradient")
				gradient.Rotation = 90
				gradient.Color = ColorSequence.new(thing.BackgroundColor3, hex(value))
				gradient.Parent = thing
				thing.BackgroundColor3 = Color3.new(1, 1, 1)
			else
				thing[name] = value
			end
		end
	end
end

-- a drawing area that keeps its shape in the middle of a screen
function Paint.pad(parent: Instance, shape: number, colour: string): Pad
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.Position = UDim2.fromScale(0.5, 0.5)
	frame.Size = UDim2.fromScale(1, 1)
	frame.BackgroundColor3 = hex(colour)
	frame.BorderSizePixel = 0
	frame.ClipsDescendants = true
	local keep = Instance.new("UIAspectRatioConstraint")
	keep.AspectRatio = shape
	keep.Parent = frame
	frame.Parent = parent
	return { frame = frame, w = 100 * shape, h = 100 }
end

-- x and y are the top left corner
function Paint.box(pad: Pad, x: number, y: number, w: number, h: number, colour: string, extra: Extra): Frame
	local frame = Instance.new("Frame")
	frame.BorderSizePixel = 0
	frame.BackgroundColor3 = hex(colour)
	frame.Position = UDim2.fromScale(x / pad.w, y / pad.h)
	frame.Size = UDim2.fromScale(w / pad.w, h / pad.h)
	finish(frame, extra)
	frame.Parent = pad.frame
	return frame
end

-- x and y are the middle
function Paint.oval(pad: Pad, x: number, y: number, w: number, h: number, colour: string, extra: Extra): Frame
	local frame = Paint.box(pad, x, y, w, h, colour, { round = 0.5, AnchorPoint = Vector2.new(0.5, 0.5) })
	finish(frame, extra)
	return frame
end
function Paint.dot(pad: Pad, x: number, y: number, d: number, colour: string, extra: Extra): Frame
	return Paint.oval(pad, x, y, d, d, colour, extra)
end
function Paint.bar(pad: Pad, x: number, y: number, w: number, h: number, colour: string, extra: Extra): Frame
	local frame = Paint.box(pad, x, y, w, h, colour, { AnchorPoint = Vector2.new(0.5, 0.5) })
	finish(frame, extra)
	return frame
end

function Paint.text(pad: Pad, x: number, y: number, w: number, h: number, words: string, colour: string, extra: Extra): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.BorderSizePixel = 0
	label.Position = UDim2.fromScale(x / pad.w, y / pad.h)
	label.Size = UDim2.fromScale(w / pad.w, h / pad.h)
	label.Font = BOLD
	label.TextScaled = true
	label.TextWrapped = true
	label.Text = words
	label.TextColor3 = hex(colour)
	if extra and extra.plain then
		label.Font = PLAIN
		extra.plain = nil
	end
	if extra and extra.left then
		label.TextXAlignment = Enum.TextXAlignment.Left
		extra.left = nil
	end
	finish(label, extra)
	label.Parent = pad.frame
	return label
end

-- an empty group that can be moved and turned as one thing
function Paint.group(pad: Pad, x: number, y: number, w: number, h: number, extra: Extra): Pad
	local frame = Paint.box(pad, x, y, w, h, "#ffffff", { BackgroundTransparency = 1 })
	finish(frame, extra)
	return { frame = frame, w = w, h = h }
end

function Paint.move(pad: Pad, thing: GuiObject, x: number, y: number)
	thing.Position = UDim2.fromScale(x / pad.w, y / pad.h)
end
function Paint.size(pad: Pad, thing: GuiObject, w: number, h: number)
	thing.Size = UDim2.fromScale(w / pad.w, h / pad.h)
end

-- somebody on a screen. s is the size of the head. Returns a function that lets them talk and blink.
export type Look = { skin: string, hair: string, style: string?, shirt: string, tie: string? }
function Paint.person(pad: Pad, x: number, y: number, s: number, look: Look): (t: number, talking: boolean) -> ()
	Paint.box(pad, x - s * 0.95, y + s * 0.56, s * 1.9, s * 1.5, look.shirt, { round = 0.32 })
	if look.style == "hijab" then
		Paint.oval(pad, x, y + s * 0.12, s * 1.34, s * 1.5, look.hair)
	else
		Paint.box(pad, x - s * 0.17, y + s * 0.3, s * 0.34, s * 0.42, look.skin)
		Paint.dot(pad, x, y - s * 0.1, s * 1.14, look.hair)
		if look.style == "long" then
			Paint.box(pad, x - s * 0.57, y - s * 0.1, s * 1.14, s * 0.86, look.hair, { round = 0.25 })
			Paint.box(pad, x - s * 0.17, y + s * 0.3, s * 0.34, s * 0.42, look.skin)
		end
	end
	if look.tie then
		Paint.box(pad, x - s * 0.14, y + s * 0.58, s * 0.28, s * 0.3, "#ffffff")
		Paint.box(pad, x - s * 0.07, y + s * 0.62, s * 0.14, s * 0.75, look.tie, { round = 0.3 })
	end
	Paint.oval(pad, x, y, s * 0.88, s, look.skin)
	if look.style == "chef" then
		Paint.box(pad, x - s * 0.44, y - s * 0.72, s * 0.88, s * 0.42, "#ffffff")
		Paint.oval(pad, x, y - s * 0.86, s * 1.2, s * 0.62, "#ffffff")
	elseif look.style ~= "hijab" then
		Paint.oval(pad, x, y - s * 0.4, s * 0.86, s * 0.4, look.hair)
	else
		Paint.oval(pad, x, y - s * 0.46, s * 0.92, s * 0.32, look.hair)
	end
	local left = Paint.dot(pad, x - s * 0.18, y - s * 0.03, s * 0.12, "#22201f")
	local right = Paint.dot(pad, x + s * 0.18, y - s * 0.03, s * 0.12, "#22201f")
	local mouth = Paint.oval(pad, x, y + s * 0.26, s * 0.28, s * 0.07, "#8d3b3b")
	return function(t, talking)
		local wide = if (t * 0.31 + x) % 1 < 0.045 then 0.02 else 0.12
		Paint.size(pad, left, s * 0.12, s * wide)
		Paint.size(pad, right, s * 0.12, s * wide)
		Paint.size(pad, mouth, s * 0.28, s * (if talking then 0.05 + 0.16 * math.abs(math.sin(t * 9) * math.sin(t * 3.7)) else 0.06))
	end
end

return Paint
