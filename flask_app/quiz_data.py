"""All of the questions with their scorings. Calculate what someone gets after taking the quiz"""

# Replace with your actual group members' names
MEMBERS = ["J", "M", "L"]
DISPLAY_NAMES = {"L": "Leeann", "M": "Mackenzie", "J": "James"}

# Each option maps to exactly one member.
QUESTIONS = [
    {
        "id": "q1",
        "text": "You’re at the beach reading a book. What genre of book are you reading?",
        "options": [
            ("Fantasy", {"L": 2, "M":1, "J":2}),
            ("Memoir", {"L":-1, "J":1}),
            ("Romance", {"L":1, "M":2, "J":-1}),
            ("Self help", {"L":1, "M":-1}),
        ],
    },
    {
        "id": "q2",
        "text": "After you finish reading the chapter, what are you doing at the beach?",
        "options": [
            ("Spikeball", {"J": 1, "L": -1}),
            ("Building a sand castle", {"L": 1}),
            ("Digging a hole", {"J": 1}),
            ("Tanning", {"M": 1, "L": 1}),
            ("Going for a swim", {"J": 2, "M": 2, "L": 1}),
        ],
    },
    {
        "id": "q3",
        "text": "You're at the beach with your best friend, they really want to go into the water but there are caution flags up. What do you do?",
        "options": [
            ("You don't want to, but would do anything for your friend, so you take the risk and go in with them", {"L": -1, "J": -1}),
            ("It's scary and too dangerous, so you let your friend go alone", {"J": -1}),
            ("You convince your friend to not go in and you both lay around some more", {"L": 2, "M": 1}),
            ("You tell your friend about the risk, but you lose the argument and end up in the ocean anyway", {"L": -1}),
            ("I'm the one that suggested going into the water in the first place", {"L": -1, "J": 1}),
        ],
    },
    {
        "id": "q4",
        "text": "You see the water receding and hear some whispers of a tsunami. What are you doing?",
        "options": [
            ("Going on reddit to figure out how to survive a tsunami", {"L": 1, "M": -1}),
            ("Accepting your fate and enjoying the beach for a few more minutes", {"M": 1, "J": -1, "L": -1}),
            ("Running away as fast as possible", {"J": 1, "L": 1}),
        ],
    },
    {
        "id": "q5",
        "text": "You don't escape in time, shucks better work on cardio at the gym. Luckily, the tsunami flings you into the open airspace, and you and your friend plop down with a soft landing, confused by your surroundings. You hear music and see flailing limbs around, there are people dancing and laughing: you are at Chris Evan's exclusive party! What are you doing?",
        "options": [
            ("Trying to find where the food is at", {"J": 2, "L": 1, "M": 1}),
            ("Exclusively talking to the one friend you know in the corner", {"J": -1}),
            ("Networking to a job", {"J": 1, "L": 1, "M": -1}),
            ("Trying to find your celebrity crush", {"M": -1, "L": -1}),
        ],
    },
    {
        "id": "q6",
        "text": "You enter one of Chris Evan's fancy rooms and see a few items. Which one entices you the most? 👀",
        "options": [
            ("Guitar", {"M": 2, "J": -1}),
            ("Paints & canvas", {"L": 2, "J": -1}),
            ("Barbell", {"J": 2, "L": -1}),
            ("Swords", {"L": 1, "J": 1}),
            ("Designer clothes (in your size)", {"J": -1}),
        ],
    },
    {
        "id": "q7",
        "text": "Elon Musk walks in, watchu sayin?",
        "options": [
            ("\"Any job openings at xAI?\"", {"L": 1}),
            ("\"Stay out of politics buddy\"", {"M": 1}),
            ("\"Can you spot me really quick\"", {"J": 1}),
            ("Ignoring him", {"M":2, "L":2})
        ],
    },
    {
        "id": "q8",
        "text": "Unfortunately, all of those options sent Elon into a fit of rage, leading to a physical altercation. Chris Evans kicks you out. Man, it's been a super stressful day, you decide to just head home. What time are you going to sleep?",
        "options": [
            ("10:00 PM", {"J": 1}),
            ("1:00 AM", {"L": 1}),
            ("You try for 11:00 PM but end up sleeping at 3:00 AM", {"M": 1, "L": 1}),
            ("Never", {"J": -1}),
        ],
    },
    {
        "id": "q9",
        "text": "You wake up to the sound of knocking on your window. You look outside, it's Jack and Annie from the Magic Tree House™! They tell you they can take you anywhere, anytime in the past. Where are you going?",
        "options": [
            ("Pyramids to confirm your suspicions that they were built by aliens", {"J": 1}),
            ("The last supper so you can be included in the painting", {"L": 1}),
            ("Ancient Rome, it seems cool", {"M": 1, "L": 1, "J": 1}),
            ("The moon landing, you have suspicions it was fake", {"M": 1, "J": -1, "L": -1}),
            ("You're too tired, you just stay in bed", {"M": -1, "J": -1}),
        ],
    },
    {
        "id": "q10",
        "text": "You get dragged out and end up in the past in an undisclosed era and location. You then run into the love of your life in a very classic, meet cute way. What do you do?",
        "options": [
            ("Stay closed off, you are too scared to open up, what if they reject you", {"M": 1, "L": 1}),
            ("Give up the life you had to stay with them forever", {"M": -1, "L": -1, "J": -1}),
            ("Jack and Annie warn you there may be risks, but you take them back with you to the present", {"J": 1})
        ]
    }
]

NET_SCORES = {m: sum(pts.get(m, 0) for q in QUESTIONS for _, pts in q["options"])
       for m in MEMBERS}


def tally_answers(answers):
    tally = {m: 0 for m in MEMBERS}
    for q in QUESTIONS:
        choice = answers.get(q["id"])
        if choice is None:
            continue
        _, points = q["options"][int(choice)]
        for member, score in points.items():
            tally[member] += score
    return tally


def match_percentages(tally):
    maximums = {
        member: sum(
            max(points.get(member, 0) for _, points in question["options"])
            for question in QUESTIONS
        )
        for member in MEMBERS
    }
    return {
        member: (tally[member] / maximums[member] * 100) if maximums[member] else 0
        for member in MEMBERS
    }


def score_answers(answers):
    tally = tally_answers(answers)
    # divide each score by the net score to try to even out the possibility of getting someone
    scaled = {m: tally[m] / NET_SCORES[m] for m in MEMBERS}
    winner = max(scaled, key=scaled.get)
    return winner, scaled, result_blurbs[winner], match_percentages(tally)


result_blurbs = {
    "L": "You are Leeann! Yay! You are very creative and enjoy the artistic side of life. Your friends would describe you as adventurous and wanting to experience new things. You are pretty smart, but struggle to stay focused in an academic setting sometimes, not because you can’t, but because it doesn’t excite you. You may put up a cold and mysterious front, but your close friends know that inside is a soft teddy bear that cares about the people around you very much! You push everyone around you to succeed, even if they’re scared. You hate small talk and would much rather prefer conversations with depth and the deeper topics life has to offer.",
    "M": "Congratulations! You got Mackenzie! You have great whimsy in life. You love chatting and even if you don’t realize it, you’re the life of the party. People love talking to you and you are always very bubbly, making those around you feel comfortable. You work extremely hard, dedicated to every task you put your mind to. You are dependable and in group projects, you end up doing the most work (including this one). In friendship dynamics you are the mom of the group, making sure the apartment is clean, checking in on all of your friends, and helping your friends through hard times. You keep your relationships close to your heart and give them your all. You tend to be a bit of a perfectionist; make sure to lighten up on yourself sometimes, as you expect a lot from yourself and don’t give yourself enough credit. You are an enjoyer of the arts. You might know how to play instruments such as the guitar and serenade your roommates to sleep.",
    "J": "You are most like James! You are a consistent and dependable friend. You have a great sense of care for others, always helping out where you can. If a cat was stuck on a tree and you walked past it, you would probably go and help save it. Because you value these connections so much, you love to meet new people and could talk for hours. You’re always the one to speak up in a silent class and highlight the opinions of others. Just make sure you don’t forget about your own needs in the process. You approach problems head on and aren’t afraid to take risks for what you want. You love the gym and food and also One Piece, usually in that order." 
}