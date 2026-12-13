label ep3_07_cafe2:
    show ep3 sat_cafe2_001_2 with None
    stop music
    alyssa "Uh..."
    show ep3 sat_cafe2_001 with d
    chloe "Anyway, I'll be at the bookstore."
    chloe "Come find me later."
    show ep3 sat_cafe2_002 with d
    chloe "See you around! The coffee was great."
    show ep3 sat_cafe2_003 with d
    play music camino_solo volume 0.3
    alyssa "Hey, [name], I didn't mean to eavesdrop."
    alyssa "But your conversation seemed so intense."
    show ep3 sat_cafe2_004 with d
    alyssa "Are you two all right?"
    show ep3 sat_cafe2_005 with d
    simon "It's just some family stuff of mine."
    show ep3 sat_cafe2_004 with d
    alyssa "I know what that's like."
    show ep3 sat_cafe2_006 with d
    alyssa "Is there anything I can help you with?"
    show ep3 sat_cafe2_005 with d
    simon "I don't think so."
    simon "Besides, you already have enough on your plate."
    show ep3 sat_cafe2_007 with d
    simon "Speaking of which, how's Tyler doing?"
    show ep3 sat_cafe2_008 with d
    alyssa "Oh, he's making a fast recovery!"
    show ep3 sat_cafe2_009 with d
    alyssa "It's a shame he won't be fully recovered for next week though."
    show ep3 sat_cafe2_010 with d
    alyssa "His role wasn't that big, and the choreography's simple enough. But we need each and every member up there."
    alyssa "He just had that one tricky move."
    show ep3 sat_cafe2_011 with d
    simon "What was the move?"
    show ep3 sat_cafe2_012 with d
    stop music fadeout 10
    alyssa "You just want to see me dance again, don't you? Haha."
    show ep3 sat_cafe2_013 with d
    simon "Well, you are quite the dancer."
    show ep3 sat_cafe2_014 with d
    alyssa "Haha! Fine. It went more or less like this..."
    play music a_touch_of_you volume 0.3
    show ep3 sat_cafe2_015 with wipeleft
    alyssa "One..."
    show ep3 sat_cafe2_016 with wiperight
    alyssa "Two..."
    show ep3 sat_cafe2_017 with wipeup
    alyssa "Three..."
    show ep3 sat_cafe2_018 with d
    alyssa "Huh...?"
    show ep3 sat_cafe2_019 with d
    alyssa "How did you know that came next?"
    show ep3 sat_cafe2_020 with d
    simon "It's one of the routines in Dance Dance Supreme. I know most of them by heart."
    show ep3 sat_cafe2_021 with d
    alyssa "That's excellent!"
    show ep3 sat_cafe2_022 with d
    simon "Excellent? Why's that...?"
    show ep3 sat_cafe2_023 with d
    simon "You wouldn't want me to take Tyler's place in the dance, would you?"
    show ep3 sat_cafe2_024 with d
    alyssa "Your form's not perfect..."
    show ep3 sat_cafe2_025 with d
    alyssa "But with some training, you could get good enough to perform with us next week."
    show ep3 sat_cafe2_026 with d
    simon "Perform?"
    show ep3 sat_cafe2_027 with d
    alyssa "Yeah! We can practice together in the meantime!"
    alyssa "I'm sure you can pull it off."
    show ep3 sat_cafe2_028 with d
    alyssa "Pleeease?"
    menu:
        "Agree to help"(True):
            $ ep3_07_cafe2_agree_to_help = True
            $ player_choice("ep3_07_cafe2_agree_to_help:true")
            $ points_alyssa += 1
            show ep3 sat_cafe2_029 with d
            simon "You know what? Your plan's so crazy, it just might work."
            simon "I'm in."
            show ep3 sat_cafe2_030 with d
            alyssa "Seriously?!"
            show ep3 sat_cafe2_031 with d
            alyssa "Thank you! You're my savior!"
            show ep3 sat_cafe2_032 with d
            simon "(She seems so happy and relieved at the same time.)"
            simon "(This performance must be a big deal for her.)"
            if choice_made('ep2_alyssa_kiss'):
                menu:
                    "Hug her tighter"(True):
                        $ ep3_07_cafe2_hug_her_tighter = True
                        $ player_choice("ep3_07_cafe2_hug_her_tighter:true")
                        show ep3 sat_cafe2_033 with d
                        simon "Everything will be fine. You can count on me."
                        show ep3 sat_cafe2_034 with d
                        alyssa "Thank you! This means so much to me."
                        alyssa "I won't forget it."
                    "Leave it at that":
                        $ ep3_07_cafe2_leave_it_like_that = True
                        $ player_choice("ep3_07_cafe2_leave_it_like_that:true")
                        simon "I'll help in any way I can."
        "Don't help":
            $ ep3_07_cafe2_dont_help = True
            $ player_choice("ep3_07_cafe2_dont_help:true")
            show ep3 sat_cafe2_035 with d
            simon "I don't know... Dancing in public feels like a big thing."
            show ep3 sat_cafe2_036 with d
            alyssa "Yeah, I get it. I didn't think you'd say yes anyway."
            show ep3 sat_cafe2_037 with d
            alyssa "But it's all right! I'm sure we'll work something out."
    show ep3 sat_cafe2_038 with d
    alyssa "This event is really important for us, just so you know."
    alyssa "It could be our chance to save the studio. That's why I asked for your help."
    show ep3 sat_cafe2_039 with d
    simon "How important?"
    show ep3 sat_cafe2_040 with d
    alyssa "Ah, never mind that for now!"
    show ep3 sat_cafe2_041 with d
    stop music fadeout 3
    alyssa "Besides, I think there's someone waiting for you..."
    show ep3 sat_cafe2_042 with d
    alyssa "... Or that's just some weird guy who's been staring at you for a while..."
    show ep3 sat_cafe2_043 with d
    play music april_fools_day volume 0.3
    simon "He can be both."
    show ep3 sat_cafe2_044 with d
    dylan "Dear friend." (what_bold=True)
    show ep3 sat_cafe2_045 with d
    dylan "My lady." (what_bold=True)
    show ep3 sat_cafe2_046 with d
    alyssa "Wow, your friend is such a gentleman..."
    show ep3 sat_cafe2_047 with d
    simon "(It's amazing how he can still look so immaculate despite being away from home for so long.)"
    show ep3 sat_cafe2_048 with d
    simon "Uh, Dylan, have you been home yet?"
    show ep3 sat_cafe2_049 with d
    dylan "I was going to, but then I remembered there's that bear waiting for me..." (what_bold=True)
    show ep3 sat_cafe2_050 with d
    alyssa "A bear?"
    show ep3 sat_cafe2_051 with d
    simon "Uhh... That's not what he meant."
    simon "Must be a language issue. He must have thought up the wrong word."
    simon "Haha. He probably meant to say beer."
    show ep3 sat_cafe2_052 with d
    simon "That reminds me, we must be going. Right, Dylan?"
    show ep3 sat_cafe2_053 with d
    dylan "Yeah, but what about that bea —" (what_bold=True)
    show ep3 sat_cafe2_054 with d
    simon "(Let's go, Dylan!)"
    show ep3 sat_cafe2_055 with d
    stop music fadeout 3
    simon "Wow, he's dying to have that beer! Come on, Dylan. Let's go!"
    show ep3 sat_cafe2_056 with d
    alyssa "See you later, [name]! Nice to meet you, [name]'s Russian friend!"
    jump ep3_08_bookstore