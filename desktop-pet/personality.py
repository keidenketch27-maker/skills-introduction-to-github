# ============================================================
#  Mochi's personality
#  This is the fun file! Change anything in here to make the
#  pet your own. Just keep the quotes "" and commas , in place.
# ============================================================

NAME = "Mochi"

# Body color (red, green, blue), each from 0 to 255.
# Try (255, 170, 200) for pink or (150, 200, 255) for blue.
BODY_COLOR = (140, 220, 170)

# How often Mochi checks what you're doing (seconds).
CHECK_EVERY_SECONDS = 2

# Mochi won't comment more often than this (seconds),
# so it doesn't get annoying.
COMMENT_COOLDOWN_SECONDS = 25

# Remind you to take a break after this many minutes.
BREAK_EVERY_MINUTES = 60

# If nothing has happened for this long, Mochi says something random.
IDLE_CHATTER_MINUTES = 8

# Said once when the pet starts.
GREETING = [
    "Hi! I'm Mochi. I'll be watching. Supportively. Mostly.",
    "Mochi has arrived. Productivity levels: about to be judged.",
]

# What Mochi says when you click it.
CLICK_LINES = [
    "Hey! Personal space!",
    "Hehe, that tickles.",
    "Yes? I'm busy being adorable.",
    "Boop received.",
    "*squish*",
    "Do you need something or are you just bored?",
]

# What Mochi says when it hasn't talked in a while.
IDLE_LINES = [
    "Drink some water. I can't, I'm a slime, but you can.",
    "Still here. Still squishy.",
    "Fun fact: I have no bones. Zero. None.",
    "Are we doing something cool today?",
    "I'm not napping. My eyes are just resting. Open.",
]

# Break reminders.
BREAK_LINES = [
    "You've been on here a while. Stretch! Blink! Touch grass!",
    "Break time! Get a snack. Bring me back nothing, I can't eat.",
    "An hour already?! Stand up for a minute, please.",
]

# Reactions to the window you're using.
# If ANY keyword appears in the window's title, Mochi may say one of the lines.
# Keywords must be lowercase.
REACTIONS = [
    {
        "name": "youtube",
        "keywords": ["youtube"],
        "lines": [
            "YouTube again? ...okay what are we watching.",
            "Just one video, right? RIGHT?",
            "Ooh, is it a cat video? Tell me it's a cat video.",
        ],
    },
    {
        "name": "short videos",
        "keywords": ["tiktok", "instagram", "reels"],
        "lines": [
            "Scrolling detected. I'm setting a timer. In my head.",
            "One more scroll... said everyone, forever.",
        ],
    },
    {
        "name": "games",
        "keywords": ["minecraft", "roblox", "fortnite", "steam", "valorant",
                     "league of legends", "genshin", "overwatch"],
        "lines": [
            "GAME TIME! Let's GOOO!",
            "I believe in you. Don't die. Or do, respawn exists.",
            "Can I be player two? I have no hands, but still.",
        ],
    },
    {
        "name": "school",
        "keywords": ["google docs", "- word", "classroom", "quizlet",
                     "khan academy", "canvas", "schoology"],
        "lines": [
            "Homework?! I'm so proud of you I could melt.",
            "Look at you being responsible. Wow.",
            "You've got this. I'll be quiet. Mostly.",
        ],
    },
    {
        "name": "coding",
        "keywords": ["visual studio code", "github", "python", "claude"],
        "lines": [
            "Coding! Are you making me a friend?",
            "Ooh, hacker mode. Very cool.",
            "If it doesn't work, try turning it off and on again.",
        ],
    },
    {
        "name": "music",
        "keywords": ["spotify", "soundcloud"],
        "lines": [
            "Music! *wobbles to the beat*",
            "Is this a bop? I feel like this is a bop.",
        ],
    },
    {
        "name": "chat",
        "keywords": ["discord"],
        "lines": [
            "Say hi to your friends for me!",
            "Discord, huh? Tell them Mochi says hi.",
        ],
    },
    {
        "name": "shows",
        "keywords": ["netflix", "crunchyroll", "disney+", "prime video"],
        "lines": [
            "Movie night? Scoot over, I'm watching too.",
            "No spoilers, I'm caught up on nothing.",
        ],
    },
]
