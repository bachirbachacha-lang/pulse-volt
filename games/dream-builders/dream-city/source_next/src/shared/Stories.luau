--!strict
-- DREAM CITY: little stories, letters and wishes. All written for this game.
export type Book = { title: string, pages: { string } }

local Stories = {}

Stories.books = {
	{
		title = "The Cat Who Took the Lift",
		pages = {
			"Every morning a small grey cat called Button walked into Dream Tower and sat in the lift. She could not reach the buttons, so she waited.",
			"\"Which floor?\" people asked. Button never answered. She simply looked important, and rode wherever they were going.",
			"One day the lift stopped at the very top. Button walked out onto the roof and saw the whole city shining below her.",
			"She thought about it for a long time. Then she went back down, because the fish shop was on the ground.",
			"THE END. If you see Button in the lift, please press a button for her.",
		},
	},
	{
		title = "The Moon Pizza",
		pages = {
			"Marco made a pizza so round and so white with cheese that it floated out of the window.",
			"It went up past the roofs, past the birds and past a very surprised pilot, and stopped next to the moon.",
			"That night the city had two moons. Children counted them again and again. One of them smelled of basil.",
			"In the morning only one was left, and there were crumbs on every roof. Marco named his shop Slice of the Moon.",
		},
	},
	{
		title = "Captain Omar and the Tiny Alarm",
		pages = {
			"The bell rang at the fire station. Captain Omar slid down the pole, put on his helmet and grabbed the phone. \"Where is the fire?\"",
			"\"There is no fire,\" said a small voice. \"But my ice cream is melting, and I have nobody to share it with.\"",
			"Captain Omar looked at his team. The team looked at Captain Omar. The engine left with all its lights on.",
			"They arrived in four minutes. It was the most delicious emergency of the year.",
		},
	},
	{
		title = "The Robot Who Could Not Dance",
		pages = {
			"Bolt was a robot who could count to a billion, fix a bicycle and boil an egg. But he could not dance.",
			"When the music started, his left foot went right and his right foot went home.",
			"\"Do not count the steps,\" said Tala. \"Listen.\" So Bolt switched off his numbers, for the first time ever.",
			"He bumped into a plant, a chair and the cake table. Everybody cheered. It was the best dance they had ever seen.",
		},
	},
	{
		title = "How the Desert Got Its Star",
		pages = {
			"Long ago a little star fell asleep and rolled off the sky. It landed in the sand with a soft puff.",
			"A girl called Hessa found it glowing under a dune. \"You are warm,\" she said. \"You must be lost.\"",
			"She climbed the highest dune, held the star above her head and waited for the wind.",
			"The star floated home. But it left some light in the sand, and that is why the desert shines gold every evening.",
		},
	},
	{
		title = "The House That Wanted Wheels",
		pages = {
			"The little brick house watched the cars go by all day. \"I would like to see the sea,\" it said to its door.",
			"The door did not know what to say. Doors are good at opening, not at travelling.",
			"So the family painted a big blue sea on the wall across the road, with boats and three seagulls.",
			"The house looks at it every morning. On windy days it is quite sure that it can hear the waves.",
		},
	},
	{
		title = "Noor and the Loudest Drum",
		pages = {
			"Noor hit the drum so hard that the clock in the school hall jumped forward one hour.",
			"Lunch came early. The whole school was very happy. \"Again!\" they shouted.",
			"She played again. Now it was time to go home. The teacher looked at the clock, and then at Noor.",
			"\"One soft beat, please,\" said the teacher. The clock went back, everybody laughed, and the lesson began.",
		},
	},
	{
		title = "The Smallest Architect",
		pages = {
			"Huda built towers out of everything: cups, books, shoes, and once out of her sleeping uncle's slippers.",
			"\"They always fall,\" said her brother. \"Yes,\" said Huda, \"but each one falls a little later than the last.\"",
			"She drew, she measured and she tried again. Years went by, and the towers grew.",
			"Today there is one in the middle of the city that does not fall at all. There is a pair of slippers under the first stone.",
		},
	},
} :: { Book }

Stories.letters = {
	"Dear neighbour,\n\nI baked too many cookies again. The door is open.\n\nLulu, Level 4",
	"Hello!\n\nThe big wheel is running all day today. Meet you at the top?\n\nWheel Wanda",
	"Good news!\n\nYour library book is not late. We just wanted to say hello.\n\nStory Nook",
	"Dear friend,\n\nThank you for watering my plant. It now has two leaves and a name. The name is Kevin.\n\nMaya",
	"To the person with the loud piano:\n\nPlease play the third song again. It was lovely.\n\nLevel 6",
	"Invitation\n\nThere is a party at Rose Hall. Bring dancing shoes, and bring a friend.\n\nAisha",
	"Reminder from Sunny Clinic:\n\nDrink water, sleep well, and laugh at least three times a day.\n\nDr. Samir",
	"Dear resident,\n\nThe lift would like to say sorry for stopping at every floor. It gets lonely.\n\nThe front desk",
	"Lost and found:\n\nWe have one blue hat, two left shoes and a duck. The duck says it is not lost.\n\nCity Patrol",
	"Surprise!\n\nYou have won first place in a contest you did not enter. The prize is this letter.\n\nThe Mayor's cat",
}

Stories.wishes = {
	"You made a wish. The water sparkled twice, which is a very good sign.",
	"Your coin landed on another coin. Somebody else wished for the same thing.",
	"The fountain says: soon.",
	"A tiny fish took your wish and swam away with it. It looked trustworthy.",
	"Wish received. Please allow a little magic to arrive.",
}

return Stories
