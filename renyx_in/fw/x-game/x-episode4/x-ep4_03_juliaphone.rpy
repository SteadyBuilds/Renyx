label ep4_03_juliaphone:
    show ep4 juliaphone_001 with d
    simon "(What a memorable start to college life.)"
    simon "(I'm still on the verge of becoming homeless though.)"
    show ep4 juliaphone_002 with d
    simon "(How long ago was my last meal?)"
    simon "(I still haven't stocked my fridge with food.)"
    simon "(Maybe going out to lunch will help me clear my head.)"
    show ep4 juliaphone_003 with d
    stop music fadeout 5
    simon "(Lunch with a friend might be nice.)"
    simon "(Hmmm... Let's see.)"
    simon "(I saw Alyssa yesterday. Better not bother her.)"
    simon "(Same goes for Chloe and Dylan.)"
    show ep4 juliaphone_005 with d
    simon "(Come to think of it, it's been a while since I last spoke with Julia.)"
    if choice_made('ep2_julia_kiss'):
        play sound cell_phone_ring volume 0.5
        show ep4 juliaphone_006 with d
        simon "(And considering how things went last time, I definitely want to see her again.)"
        stop sound fadeout 1
        show ep4 juliaphone_007 with d
        play music whole_hearted fadein 3 volume 0.5
        julia "Hey, Twinkle Toes!"
        julia "You finally called!"
        julia "So you're the type of guy who follows up with a phone call."
        show ep4 juliaphone_008 with d
        julia "Although... it did take you a few days!"
        show ep4 juliaphone_009 with d
        simon "You know me. The perfect gentleman." (what_italic=True)
        show ep4 juliaphone_007 with d
        julia "Oh, yeah. Sure."
        show ep4 juliaphone_010 with d
        julia "*Giggle.*"
        show ep4 juliaphone_011 with d
        julia "So, what's up?"
        show ep4 juliaphone_012 with d
        simon "I was just here thinking... We haven't had a chance to chat after the last time we saw each other." (what_italic=True)
        show ep4 juliaphone_013 with d
        julia "*Whispers.* I've been thinking about that a lot too."
        show ep4 juliaphone_014 with d
        julia "I would like to see you again."
        show ep4 juliaphone_015 with d
        simon "You read my mind!" (what_italic=True)
        simon "How do you feel about lunch today?" (what_italic=True)
        show ep4 juliaphone_016 with d
        julia "A lunch date? That sounds great!"
        show ep4 juliaphone_017 with d
        simon "Well, it wouldn't really be a date... I just wanted to go out for a bite to eat."
        show ep4 juliaphone_018 with d
        julia "All right, Twinkle Toes!"
        julia "Send me the address, and I'll meet you there!"
        show ep4 juliaphone_019 with d
        julia "By the way, is everything okay?"
        julia "You sound different somehow."
        stop music fadeout 3.0
        show ep4 juliaphone_020 with d
        simon "Oh, nothing to worry about. See you soon, Julia."
        julia "See ya!" (what_italic=True)
    else:
        play sound cell_phone_ring volume 0.5
        show ep4 juliaphone_021 with d
        simon "(I have this feeling things didn't end very well last time.)"
        stop sound fadeout 1
        show ep4 juliaphone_022 with d
        play music whole_hearted fadein 3 volume 0.35
        julia "Oh! Hey, you."
        show ep4 juliaphone_023 with d
        simon "Hey, Julia. How are you?" (what_italic=True)
        show ep4 juliaphone_024 with d
        julia "Fine. You?"
        show ep4 juliaphone_025 with d
        simon "Things took a weird turn the last time we saw each other."
        simon "So I was wondering if you'd like to have lunch with me today and talk it over."
        show ep4 juliaphone_026 with d
        julia "Oh... I thought you just didn't want to see me anymore..."
        julia "Well, never mind all that."
        show ep4 juliaphone_027 with d
        julia "I'd love to. Do you have a place in mind?"
        show ep4 juliaphone_028 with d
        simon "I'll text you." (what_italic=True)
        show ep4 juliaphone_029 with d
        julia "You didn't answer my question though. How are you?"
        show ep4 juliaphone_030 with d
        simon "I'm good. I'll fill you in on the details when I see you."
        stop music fadeout 3.0
        simon "See you there."
        julia "See ya!" (what_italic=True)
    $ debug_other_path()
    jump ep4_04_julialunch