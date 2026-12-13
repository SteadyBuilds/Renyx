label ep1_12c_lily_kitchen:
    show ep1 mon_lilyhome_simon_outofbath with d
    simon "Thanks for letting me use your bathroom."
    show ep1 mon_lilyhome_lilytea with d
    play music high_line volume 0.20
    lily "Would you care for a cup of tea?"
    menu:
        "Tea sounds nice"(True):
            show ep1 mon_lilyhome_simondryingtalks with d
            simon "Yes, please."
            $ ep1_accept_tea = True
        "Not really into tea":
            show ep1 mon_lilyhome_simondryingtalks with d
            simon "Tea isn't really my thing."
            $ ep1_accept_tea = False
    show ep1 mon_lilyhome_lily_clothes with d
    lily "I'll put the kettle on. You can wear these."
    show ep1 mon_lilyhome_simondressing with d
    simon "So, when does your husband get back?"
    show ep1 mon_lilykitchen_lilytalks with d
    lily "In a week or two if I had to guess."
    show ep1 mon_lilykitchen_simontalks with d
    simon "Does he travel a lot for work?"
    show ep1 mon_lilykitchen_lilyangry_talks with d
    lily "So much so you'd think he's forgotten he has a wife and a home."
    show ep1 mon_lilykitchen_lilyangry_sink with d
    lily "The bastard said he would fix the kitchen sink before he left this time."
    show ep1 mon_lilykitchen_lilyangry_talks with d
    lily "Probably forgot about that too."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "I could fix it for you."
    show ep1 mon_lilykitchen_lilydoubts with d
    lily "You know how to fix a broken sink?"
    show ep1 mon_lilykitchen_simonexplain with d
    simon "When I was younger, I used to take things apart and put them back together again."
    simon "Also, the house I grew up in was a mess, so I've had to fix all sorts of things through the years."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Sounds like a rough childhood."
    lily "Was it your father who taught you all that?"
    show ep1 mon_lilykitchen_simonthinks with d
    simon "I don't remember much about my dad..."
    show ep1 mon_lilykitchen_lilyscoffs with d
    lily "Ha. Men..."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "It's not like that. It's just, my memory isn't all that great."
    show ep1 mon_lilykitchen_simonexplain with d
    simon "I had an accident, so I don't remember much of my childhood."
    show ep1 mon_lilykitchen_lilyoh with d
    lily "Oh!"
    show ep1 mon_lilykitchen_lilysorry with d
    lily "I'm sorry to hear that!"
    show ep1 mon_lilykitchen_simonnice with d
    simon "Don't worry about it. The doctors say the memories will come back to me eventually."
    simon "Also, it's pretty cool to be given a fresh start."
    show ep1 mon_lilykitchen_lilyunderstands with d
    lily "I see."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Well, you're welcome to drop by and give the sink a shot when you're free."
    lily "For now, you should probably go get some rest. It's getting late."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Right. Thanks again for letting me take a bath."
    simon "And sorry for bothering you so late."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "It's fine. I don't mind the company."
    stop music fadeout 4
    lily "Just text me first next time. You have my number."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Have a good night, Lily."
    lily "You too."
    jump ep1_14_dreams