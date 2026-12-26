--!strict
-- DREAM CITY: the weather. The server only chooses it and writes it down. Every device draws clouds, rain, fog and sand for itself (client module Sky).
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local city = ReplicatedStorage:WaitForChild("DreamCity")
local Clock = require(city.Clock)
local Config = require(city.Config)
local Kit = require(script.Parent.Kit)

local Weather = {}

type Kind = { kind: string, often: number, words: string, news: string }
local KINDS: { Kind } = {
	{ kind = "clear", often = 44, words = "Sunshine", news = "Lots of sun today!" },
	{ kind = "cloudy", often = 20, words = "Clouds", news = "Clouds are coming in." },
	{ kind = "rain", often = 14, words = "Rain", news = "Rain is coming. Watch the puddles!" },
	{ kind = "storm", often = 6, words = "Thunderstorm", news = "A thunderstorm is coming. Best to go inside!" },
	{ kind = "fog", often = 8, words = "Fog", news = "It is getting foggy." },
	{ kind = "sand", often = 8, words = "Sandstorm", news = "A sandstorm is coming from the desert!" },
}
local WAIT = 45 -- seconds before the weather board can be used again
local ending = 0
local lastBoard = -WAIT

function Weather.now(): string
	return city:GetAttribute("Weather") or "clear"
end

function Weather.set(kind: string, seconds: number)
	ending = Clock.now() + seconds
	city:SetAttribute("Weather", kind)
end

local function long(): number
	local minutes = Config.WeatherMinutes
	return (minutes[1] + (minutes[2] - minutes[1]) * math.random()) * 60
end

-- what comes after what: a storm always dies down first, and the same weather never comes twice
local function choose(): string
	local now = Weather.now()
	if now == "storm" then
		return "rain"
	end
	local all = 0
	for _, one in KINDS do
		all += if one.kind == now then 0 else one.often
	end
	local ball = math.random() * all
	for _, one in KINDS do
		if one.kind ~= now then
			ball -= one.often
			if ball <= 0 then
				return one.kind
			end
		end
	end
	return "clear"
end

-- the weather board: anybody can choose what the sky does next
Kit.uses.weather = {
	run = function(player, board)
		local names = {}
		for i, one in KINDS do
			names[i] = one.words
		end
		Kit.ask(player, "choose", { title = "What weather would you like?", options = names }, #names, board, function(choice)
			local left = math.ceil(lastBoard + WAIT - Clock.now())
			if left > 0 then
				Kit.toast(player, "The clouds are still moving. Try again in " .. left .. " seconds.")
				return
			end
			lastBoard = Clock.now()
			local one = KINDS[choice]
			Weather.set(one.kind, long())
			board:SetAttribute("Showing", one.words)
			Kit.fx("ding", board, 3)
			for _, somebody in Kit.around(board.Position, 5000) do
				Kit.toast(somebody, one.news)
			end
		end)
	end,
}

function Weather.start()
	Weather.set("clear", long())
	if not Config.Weather then
		return
	end
	task.spawn(function()
		while true do
			task.wait(2)
			if Clock.now() >= ending then
				Weather.set(choose(), long())
			end
		end
	end)
end

return Weather
