label ep4_13_hometoschool:
    play music train_ride fadein 2 volume 0.32
    if choice_made('ep4_suetalk_so_lets_go') or choice_made_skip_debug('ep4_suetalk_you_better_drive'):
        show ep4 hometoschool_001 with long_fade
        sue "Here we are. Home sweet home."
        if choice_made('ep4_sue_invite'):
            show ep4 hometoschool_002 with d
            sue "Well, for now at least."
            show ep4 hometoschool_003 with d
            sue "I'll come pick you up later tonight."
            show ep4 hometoschool_004 with d
            simon "Thanks, Sue."
            show ep4 hometoschool_005 with d
            sue "I hope you enjoy cooking and cleaning."
            show ep4 hometoschool_006 with d
            simon "Wait. That's not what we agreed on."
            show ep4 hometoschool_007 with d
            sue "My house, my rules."
            play sound engine
            show ep4 hometoschool_008 with d
            simon "What the...?"
            show ep4 hometoschool_009 with d
            sue "See you when I see you!"
        else:
            show ep4 hometoschool_010 with d
            simon "(Yep. Home...)"
            show ep4 hometoschool_011 with d
            sue "So, what are you waiting for?"
            show ep4 hometoschool_012 with d
            simon "Oh, right."
            show ep4 hometoschool_013 with d
            simon "I'll just get changed and catch the bus from here."
            show ep4 hometoschool_014 with d
            sue "See you later, [name]."
            play sound engine
            show ep4 hometoschool_015 with d
            simon "See you..."
        $ debug_other_path()
    show ep4 hometoschool_016 with wipeleft
    simon "(Today's a very important day.)"
    show ep4 hometoschool_017 with d
    simon "(Still, being back inside these four walls leaves me with this gross feeling.)"
    show ep4 hometoschool_018 with d
    simon "(Hmm...)"
    show ep4 hometoschool_019 with d
    simon "(This is Emily's apartment.)"
    show ep4 hometoschool_020 with d
    simon "(And my key.)"
    show ep4 hometoschool_021 with d
    simon "(I wonder if...?)"
    menu:
        "Try the key"(True):
            $ ep4_hometoschool_test_the_key = True
            $ player_choice("ep4_hometoschool_test_the_key:true")
            show ep4 hometoschool_022 with d
            simon "(Let's see...)"
            show ep4 hometoschool_023 with d
            simon "(It fits!)"
            play sound door_locking 
            show ep4 hometoschool_024 with d
            simon "(But it won't turn.)"
            show ep4 hometoschool_025 with d
            simon "(Same as the other key I tried on my door.)"
            show ep4 hometoschool_026 with d
            simon "(So, does the other key she gave me open the door to her room?)"
            show ep4 hometoschool_027 with d
            simon "(That certainly sounds like something Emily might do.)"
        "Don't try it":
            $ ep4_hometoschool_do_not_test = True
            $ player_choice("ep4_hometoschool_do_not_test:true")
            simon "(Nah, better not.)"
            show ep4 hometoschool_027 with d
            simon "(The less I get involved with Emily, the better.)"
    show ep4 hometoschool_029 with d
    simon "(Well, at least my key still works.)"
    show ep4 hometoschool_030 with d
    simon "(Now, all I have to do is check and see if someone's here this time.)"
    play sound car_door_open
    show ep4 hometoschool_031 with d
    show ep4 hometoschool_031_1 with d
    show ep4 hometoschool_031 with d
    simon "Hmm..."
    show ep4 hometoschool_032 with d
    simon "(Good.)"
    simon "(No one here.)"
    show ep4 hometoschool_033 with d
    simon "(That's how it should be.)"
    play sound bed_movement_1
    show ep4 hometoschool_034 with d
    simon "(Finally, some time to clear my mind.)"
    play sound phone_vibrate2 volume 0.6
    show ep4 hometoschool_035 with d
    simon "(I spoke too soon.)"
    stop sound
    show ep4 hometoschool_036 with d
    simon "Hello?"
    show ep4 hometoschool_037 with d
    simon "Oh! Hey, Alyssa!"
    show ep4 hometoschool_038 with d
    alyssa "Hi, [name]!"
    alyssa "I remembered you saying today's your first day of class, so I wanted to congratulate you!"
    show ep4 hometoschool_039 with d
    alyssa "Excited?"
    show ep4 hometoschool_040 with d
    simon "Excited might not be the right word..."
    show ep4 hometoschool_041 with d
    alyssa "Oh yeah? Did something happen?"
    show ep4 hometoschool_042 with d
    simon "Yeah... A small problem with my living situation." (what_italic=True)
    show ep4 hometoschool_043 with d
    alyssa "Oh. That sounds serious."
    alyssa "What happened?"
    show ep4 hometoschool_044 with d
    simon "I just have to find another place to live..."
    show ep4 hometoschool_045 with d
    simon "... Quite soon too."
    show ep4 hometoschool_043 with d
    alyssa "Oh no!"
    alyssa "But why?"
    show ep4 hometoschool_046 with d
    alyssa "You're making me worried!"
    show ep4 hometoschool_047 with d
    simon "No, no. Nothing to worry about." (what_italic=True)
    simon "I'll survive." (what_italic=True)
    show ep4 hometoschool_048 with d
    alyssa "Have you checked the college dorms?"
    show ep4 hometoschool_049 with d
    simon "I thought about them before coming here."
    simon "I was told the college usually takes a week to have them looked into."
    show ep4 hometoschool_050 with d
    simon "My case is a little more... urgent."
    show ep4 hometoschool_051 with d
    alyssa "My goodness..."
    alyssa "So it is quite bad."
    show ep4 hometoschool_052 with d
    alyssa "But please, don't let that ruin your big day!"
    if choice_made('points_alyssa', 5):
        $ ep4_alyssa_invite = True
        $ player_choice("ep4_alyssa_invite:true")
        show ep4 hometoschool_053 with d
        alyssa "I actually called to ask a favor, but now I'm seeing this as a good opportunity for something else."
        show ep4 hometoschool_054 with d
        simon "Oh really? What's the favor?" (what_italic=True)
        show ep4 hometoschool_055 with d
        alyssa "Well, before we get to that, I might have a solution to your problem."
        show ep4 hometoschool_056 with d
        alyssa "You could always stay at the dance studio if it's just for a few days."
        alyssa "It's not much, but it has a bathroom and a place to sleep."
        show ep4 hometoschool_058 with d
        simon "Wow!"
        simon "Seriously? Could I really stay there?"
        show ep4 hometoschool_059 with d
        alyssa "Of course! But you don't have to commit to staying right now."
        show ep4 hometoschool_060 with d
        alyssa "In fact, I think I should lead with the favor I've got to ask."
    else:
        show ep4 hometoschool_055 with d
        alyssa "I'm sure you'll figure it out."
        show ep4 hometoschool_056 with d
        alyssa "You've come so far and accomplished so much!"
        show ep4 hometoschool_061 with d
        simon "Yeah. I guess I have."
        show ep4 hometoschool_062 with d
        simon "Anyway, how are things with you?"
        show ep4 hometoschool_060 with d
        alyssa "Oh, right!"
        alyssa "I wanted to ask you a favor."
    $ debug_other_path()
    show ep4 hometoschool_063 with d
    alyssa "So, this is the week of that event I mentioned."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep4 hometoschool_064 with d
        alyssa "So we have to start practicing."
    else:
        show ep4 hometoschool_065 with d
        alyssa "And I know you said you didn't want to participate, so I won't insist."
        show ep4 hometoschool_066 with d
        alyssa "But since you already know the moves, I started to wonder..."
    $ debug_other_path()
    show ep4 hometoschool_067 with d
    alyssa "Would you like to help during practice?"
    show ep4 hometoschool_068 with d
    simon "Uh, how can I help?"
    simon "You know a lot more than I do."
    show ep4 hometoschool_069 with d
    alyssa "Um, actually... you did the move better."
    show ep4 hometoschool_070 with d
    alyssa "Your posture was perfect."
    alyssa "Much closer to the original."
    show ep4 hometoschool_071 with d
    simon "Really? But you said I had some things to work on." (what_italic=True)
    show ep4 hometoschool_072 with d
    alyssa "I was a little jealous of your natural talent... Maybe that's why I said those things."
    show ep4 hometoschool_073 with d
    alyssa "But the truth is, it was nearly flawless."
    show ep4 hometoschool_074 with d
    simon "This event... Is it the charity ball?"
    show ep4 hometoschool_075 with d
    alyssa "Yeah! How'd you figure that out?" (what_italic=True)
    show ep4 hometoschool_076_1 with d
    pause
    show ep4 hometoschool_076 with d
    simon "Susan, the woman organizing the event, is my boss."
    show ep4 hometoschool_077 with d
    alyssa "Oh, that makes sense." (what_italic=True)
    show ep4 hometoschool_078 with d
    simon "(Hmm... So it really is the same event.)"
    show ep4 hometoschool_079 with d
    simon "(Maybe I can find out a little more if I help Alyssa.)"
    show ep4 hometoschool_080 with d
    simon "Okay. I'll do what I can."
    show ep4 hometoschool_081 with d
    alyssa "Really? That's awesome!"
    show ep4 hometoschool_082 with d
    alyssa "There's just only one tiny problem..."
    show ep4 hometoschool_083 with d
    simon "What would that be...?"
    show ep4 hometoschool_084 with d
    alyssa "It has to be today."
    alyssa "Is that all right?"
    show ep4 hometoschool_085 with d
    simon "Well, I have to go to class soon..."
    show ep4 hometoschool_086 with d
    simon "But how about tonight."
    simon "Does that work for you?"
    show ep4 hometoschool_087 with d
    alyssa "It's perfect! I'll be waiting."
    show ep4 hometoschool_088 with d
    simon "All right." (what_italic=True)
    show ep4 hometoschool_089 with d
    alyssa "Hmm."
    simon "Alyssa? Did you say something?" (what_italic=True)
    show ep4 hometoschool_090 with d
    alyssa "Umm... No."
    show ep4 hometoschool_091 with d
    alyssa "I just..."
    show ep4 hometoschool_092 with d
    alyssa "I really hope we do well at this event."
    show ep4 hometoschool_093 with d
    alyssa "This would give the studio a lot of visibility."
    show ep4 hometoschool_094 with d
    alyssa "And god knows how much we need that."
    show ep4 hometoschool_095 with d
    simon "Well, I'll try my best." (what_italic=True)
    show ep4 hometoschool_094 with d
    alyssa "Thank you, [name]."
    show ep4 hometoschool_096 with d
    alyssa "See you later."
    show ep4 hometoschool_097 with d
    alyssa "I really hope this works out."
    show ep4 hometoschool_098 with d
    alyssa "I need this."
    show ep4 hometoschool_099 with d
    if not_english():
        "Under New Management" (what_italic=True)
    else:
        pause
    jump ep4_14_dylanphone