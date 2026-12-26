--!strict
-- DREAM CITY: the school. Quiz boards, the bell, lockers, science, art, and the score board.
local CollectionService = game:GetService("CollectionService")
local Kit = require(script.Parent.Kit)
local Items = require(script.Parent.Items)

local uses = Kit.uses
local School = {}

-- question, right answer, three wrong answers
local QUESTIONS: { [string]: { { string } } } = {
	Maths = {
		{ "What is 7 x 8?", "56", "54", "63", "48" },
		{ "Half of 90 is ...", "45", "40", "50", "35" },
		{ "How many sides does a hexagon have?", "6", "5", "7", "8" },
		{ "What is 100 - 37?", "63", "73", "67", "57" },
		{ "Which number is even?", "24", "17", "31", "9" },
		{ "A quarter of 40 is ...", "10", "8", "12", "20" },
		{ "What is 12 x 12?", "144", "122", "124", "148" },
		{ "How many minutes are in two hours?", "120", "100", "90", "200" },
		{ "What comes next: 3, 6, 12, 24 ...", "48", "36", "30", "44" },
	},
	English = {
		{ "Which word means the opposite of \"ancient\"?", "Modern", "Old", "Quiet", "Heavy" },
		{ "Which one is spelled correctly?", "Because", "Becuase", "Becouse", "Beacause" },
		{ "\"She ___ to school every day.\"", "goes", "go", "going", "gone" },
		{ "What do you call a word for an action?", "A verb", "A noun", "A comma", "A title" },
		{ "What is the plural of \"child\"?", "Children", "Childs", "Childes", "Childrens" },
		{ "Which word rhymes with \"light\"?", "Night", "Lamp", "Late", "Lift" },
		{ "What ends a question?", "A question mark", "A comma", "A full stop", "A capital letter" },
	},
	Science = {
		{ "What do plants need to make their food?", "Sunlight", "Sand", "Salt", "Paper" },
		{ "What is frozen water called?", "Ice", "Steam", "Fog", "Glass" },
		{ "Which part of the body pumps blood?", "The heart", "The knee", "The ear", "The stomach" },
		{ "What pulls things down to the ground?", "Gravity", "Wind", "Light", "Sound" },
		{ "How many legs does a spider have?", "8", "6", "10", "4" },
		{ "Which of these is a metal?", "Iron", "Wood", "Glass", "Cotton" },
		{ "What gas do people need to breathe?", "Oxygen", "Helium", "Neon", "Steam" },
		{ "What is a baby frog called?", "A tadpole", "A chick", "A cub", "A kitten" },
	},
	History = {
		{ "Who built the great pyramids of Giza?", "The ancient Egyptians", "The Vikings", "The Romans", "The Inca" },
		{ "What did people write on before paper was common?", "Papyrus and clay", "Plastic", "Tin foil", "Glass screens" },
		{ "What is a person who digs up old things called?", "An archaeologist", "An astronaut", "A pilot", "A florist" },
		{ "Which came first?", "The wheel", "The bicycle", "The car", "The plane" },
		{ "What was the Silk Road?", "A trade route", "A dress shop", "A river", "A race track" },
		{ "What is a book of maps called?", "An atlas", "A diary", "A novel", "A menu" },
	},
	Music = {
		{ "How many strings does a violin have?", "4", "6", "8", "2" },
		{ "Which of these do you hit?", "A drum", "A flute", "A violin", "A trumpet" },
		{ "What does a conductor do?", "Leads the orchestra", "Sells tickets", "Builds pianos", "Writes books" },
		{ "What colour are most piano keys?", "White", "Red", "Green", "Blue" },
		{ "What do we call the words of a song?", "Lyrics", "Notes", "Strings", "Scores" },
		{ "A person who sings alone sings a ...", "Solo", "Choir", "Duet", "Trio" },
	},
	Computers = {
		{ "What does a mouse move on the screen?", "The pointer", "The keyboard", "The desk", "The speaker" },
		{ "What do you call a mistake in a program?", "A bug", "A bee", "A bus", "A bagel" },
		{ "Which numbers does a computer use inside?", "0 and 1", "5 and 7", "2 and 3", "8 and 9" },
		{ "What makes a strong password?", "Long and hard to guess", "Your name", "1234", "The word password" },
		{ "What repeats the same steps in code?", "A loop", "A leaf", "A lamp", "A lunch" },
		{ "Who should know your password?", "Only you and your parents", "All your friends", "Everybody online", "The whole class" },
	},
	Space = {
		{ "Which planet do we live on?", "Earth", "Mars", "Venus", "Jupiter" },
		{ "Which planet is famous for its rings?", "Saturn", "Mercury", "Mars", "Earth" },
		{ "What is the Sun?", "A star", "A planet", "A moon", "A comet" },
		{ "What goes round the Earth?", "The Moon", "The Sun", "Mars", "Saturn" },
		{ "Which planet is the biggest?", "Jupiter", "Earth", "Mars", "Mercury" },
		{ "Which planet is called the red planet?", "Mars", "Neptune", "Venus", "Saturn" },
		{ "What do astronauts wear outside?", "A space suit", "A raincoat", "Pyjamas", "A cape" },
	},
}
School.questions = QUESTIONS

uses.quiz = {
	action = "Answer a question",
	object = "Quiz",
	distance = 13,
	start = function(board)
		board:SetAttribute("Question", "Press the button to get a question!")
	end,
	run = function(player, board)
		local list = QUESTIONS[board:GetAttribute("Subject")] or QUESTIONS.Maths
		local question = list[math.random(#list)]
		-- mix the answers and remember here, on the server, which one is right
		local options = { question[2], question[3], question[4], question[5] }
		for i = 4, 2, -1 do
			local j = math.random(i)
			options[i], options[j] = options[j], options[i]
		end
		local right = table.find(options, question[2])
		board:SetAttribute("Question", question[1])
		Kit.ask(player, "quiz", { title = board:GetAttribute("Subject"), question = question[1], options = options }, 4, board, function(choice)
			if choice == right then
				local stars = (player:GetAttribute("Stars") or 0) + 1
				player:SetAttribute("Stars", stars)
				board:SetAttribute("Question", "Correct! " .. question[2])
				Kit.fx("right", board, nil, 60)
				Kit.toast(player, "Correct! You have " .. stars .. (if stars == 1 then " star." else " stars."))
			else
				board:SetAttribute("Question", question[1] .. "\n" .. question[2])
				Kit.fx("wrong", board, nil, 60)
				Kit.toast(player, "Not quite. The answer is: " .. question[2])
			end
		end)
	end,
}

-- The bell ---------------------------------------------------------------------------------------
local LESSONS = { "Maths", "English", "Science", "Break! Go outside and play", "History", "Art", "Music", "Lunch in the canteen", "Sports", "Computers" }
local lesson = 0
local function ring(bell: BasePart)
	lesson = lesson % #LESSONS + 1
	Kit.fx("bell", bell, nil, 260)
	for _, player in Kit.around(bell.Position, 150) do
		Kit.toast(player, "Ring ring! Next: " .. LESSONS[lesson])
	end
end
uses.bell = {
	action = "Ring the bell",
	object = "School bell",
	distance = 9,
	high = true,
	wait = 4,
	start = function(bell)
		task.spawn(function()
			while bell.Parent do
				task.wait(180)
				ring(bell)
			end
		end)
	end,
	run = function(_, bell)
		if not bell:GetAttribute("Ringing") then
			bell:SetAttribute("Ringing", true)
			ring(bell)
			task.wait(4)
			bell:SetAttribute("Ringing", nil)
		end
	end,
}

-- Lockers --------------------------------------------------------------------------------------------
local FOUND = { "Adventure book", "Apple", "Basketball", "Cap", "Scarf", "Comic", "Snack bar", "Juice box", "Teddy bear" }
uses.locker = {
	action = "Open",
	object = "Locker",
	distance = 7,
	wait = 3,
	run = function(player, door, prompt)
		prompt.Enabled = false
		local closed = door.CFrame
		local hinge = closed * CFrame.new(-door.Size.X / 2, 0, 0)
		Kit.move(door, hinge * CFrame.Angles(0, math.rad(-100), 0) * CFrame.new(door.Size.X / 2, 0, 0), 0.4)
		Kit.fx("door", door, true, 40)
		task.wait(0.5)
		local name = FOUND[math.random(#FOUND)]
		if Items.give(player, name) then
			Kit.toast(player, "You found: " .. name)
		end
		task.wait(1.8)
		Kit.move(door, closed, 0.4)
		task.wait(0.5)
		prompt.Enabled = true
	end,
}

-- Science, art and the globe -----------------------------------------------------------------------------
local MIXES = { "#4fc3f7", "#ff7043", "#ab47bc", "#66bb6a", "#ffee58", "#ec407a", "#26a69a" }
local WORDS = { "It fizzes! That is a gas making bubbles.", "It changed colour. Write that down!", "Careful ... pop! Only a small one.", "It smells like strawberries. Nobody knows why.", "It glows a little. Beautiful!" }
uses.lab = {
	action = "Mix",
	object = "Experiment",
	distance = 7,
	wait = 1,
	run = function(player, liquid)
		liquid.Color = Color3.fromHex(MIXES[math.random(#MIXES)])
		liquid.Material = Enum.Material.Neon
		Kit.fx("fizz", liquid, nil, 45)
		Kit.toast(player, WORDS[math.random(#WORDS)])
	end,
}

uses.globe = {
	action = "Spin",
	object = "Globe",
	distance = 7,
	wait = 1,
	run = function(_, earth)
		Kit.fx("spin", earth, 6, 70)
	end,
}

uses.paint = {
	action = "Paint a new picture",
	object = "Easel",
	distance = 8,
	wait = 1,
	run = function(_, canvas)
		canvas:SetAttribute("Seed", (canvas:GetAttribute("Seed") or 0) + 7)
		canvas:SetAttribute("Since", workspace:GetServerTimeNow())
		Kit.fx("rustle", canvas, nil, 30)
	end,
}

-- Basketball score ------------------------------------------------------------------------------------------
local home, guests = 0, 0
local function showScore(board: BasePart)
	local label = board:FindFirstChildWhichIsA("TextLabel", true)
	if label then
		label.Text = "HOME " .. home .. "  :  " .. guests .. " GUESTS"
	end
end
uses.score = {
	action = "Start again",
	object = "Score",
	distance = 12,
	high = true,
	run = function(player, board)
		home, guests = 0, 0
		showScore(board)
		Kit.fx("ding", board, 4, 90)
		Kit.toast(player, "New game! Pick up a basketball and throw.")
	end,
}

function School.start()
	for _, hoop in CollectionService:GetTagged("DreamHoop") do
		if hoop:IsA("BasePart") then
			table.insert(Items.hoops, hoop)
		end
	end
	local board: BasePart?
	for _, part in CollectionService:GetTagged("DreamUse") do
		if part:GetAttribute("Use") == "score" and part:IsA("BasePart") then
			board = part
		end
	end
	Items.scored = function(_, hoop)
		if board and (hoop.Position - board.Position).Magnitude < 90 then
			if board.CFrame:PointToObjectSpace(hoop.Position).X > 0 then
				home += 2
			else
				guests += 2
			end
			showScore(board)
		end
	end
end

return School
