label ep3_21_susanlily:
    play music es_halo fadeout 3.0 fadein 3.0 volume 0.5
    show ep3 sat_susanlily_001 with d
    simon "(Anyway, better get back to business.)"
    show ep3 sat_susanlily_002 with d
    chloe "Are you ready?"
    show ep3 sat_susanlily_003 with d
    simon "How can you be so calm after that?"
    simon "I honestly can't tell you just survived a bear attack."
    show ep3 sat_susanlily_004 with d
    chloe "Well, you were with me, so..."
    show ep3 sat_susanlily_005 with d
    chloe "Umm..."
    show ep3 sat_susanlily_006 with d
    chloe "Come to think of it, maybe you should get some rest. That was a hell of a scare on your end."
    show ep3 sat_susanlily_007 with d
    simon "Are you sure? Isn't it better if we...?"
    show ep3 sat_susanlily_006 with d
    chloe "No, no. It's all right. I'll call you if anything else comes up."
    $ ep3_sat_susanlily_stay = True
    $ player_choice("ep3_sat_susanlily_stay:true")
    show ep3 sat_susanlily_012 with d
    simon "No, I want to see how this goes."
    simon "We've wasted too much time already."
    show ep3 sat_susanlily_013 with d
    simon "What are they talking about now?"
    show ep3 sat_susanlily_014 with d
    lily "... While we're on the subject, did you get any more toys in?" (what_italic=True)
    show ep3 sat_susanlily_015 with d
    simon "(Toys... Hehe.)"
    show ep3 sat_susanlily_016 with d
    simon "(Urgh. I've got to get my mind out of the gutter.)"
    simon "(It's just going places on its own today.)"
    show ep3 sat_susanlily_017 with d
    simon "(If they're really talking about sex toys, that's why Chloe was trying to get me out of here and the awkward situation that's bound to follow.)"
    simon "(That's why she was acting weird.)"
    show ep3 sat_susanlily_018 with d
    simon "Well, this is a little embarrassing, but apparently Susan sells sex toys too."
    simon "They must be talking about that now."
    simon "Not really our business though."
    show ep3 sat_susanlily_019 with d
    susan "... There's one I just got in. I know you prefer the feel of the real thing, so it would make a nice choice. Come to my room." (what_italic=True)
    show ep3 sat_susanlily_020 with d
    chloe "You're right. This really is none of our business."
    show ep3 sat_susanlily_021 with d
    menu:
        "Open the lid"(True):
            $ ep3_sat_susanlily_open_the_lid = True
            $ player_choice("ep3_sat_susanlily_open_the_lid:true")
            show ep3 sat_susanlily_028 with d
            stop music fadeout 3.0
            simon "Hold on... Don't you want to see what happens next?"
            show ep3 sat_susanlily_029 with d
            chloe "I do..."
            play music at_first_i_thought fadein 2.0 volume 0.5
            show ep3 sat_susanlily_030 with d
            simon "Then let's watch." (what_italic=True)
            show ep3 sat_susanlily_031 with d
            lily "Wow! It doesn't even remind you of a real penis. It's way too big!"
            show ep3 sat_susanlily_032 with d
            lily "Though it does remind me of..."
            show ep3 sat_susanlily_033 with d
            susan "Reminds you of our college days, doesn't it?"
            susan "You had one just like it."
            show ep3 sat_susanlily_034 with d
            lily "Hmm, that's true. I needed it back then."
            show ep3 sat_susanlily_035 with d
            lily "I wasn't super busty like you."
            lily "Everybody wanted a piece of those."
            show ep3 sat_susanlily_036 with d
            susan "They're more trouble than they're worth."
            susan "Every man I met just wanted to go out with me because of my boobs."
            susan "Some women too."
            show ep3 sat_susanlily_037 with d
            susan "I still think they're too big."
            show ep3 sat_susanlily_038 with d
            lily "Are you kidding? They're perfect!"
            show ep3 anim_sat_susanlily_039 with d
            lily "Plus, they feel so..."
            pause
            show ep3 anim_sat_susanlily_039_var1 with d
            lily "... Great."
            chloe "Ahhh..." (what_italic=True)
            pause
            show ep3 sat_susanlily_040 with d
            simon "Huh...?"
            show ep3 sat_susanlily_041 with d
            simon "(She's enjoying this!)"
            simon "(I had no idea Chloe was like that. What a...)"
            susan "Pervert!" (what_italic=True)
            simon "(Did I say that out loud?)"
            show ep3 sat_susanlily_042 with d
            susan "You were always such a perv, Lily."
            susan "Always groping me back in our college dorm."
            show ep3 sat_susanlily_043 with d
            lily "Maybe I miss our time as freshwomen."
            show ep3 sat_susanlily_044 with d
            susan "Hmm..."
            show ep3 sat_susanlily_045 with d
            lily "Relax. I'm just messing with you."
            show ep3 sat_susanlily_046 with d
            lily "Anyway, I think it's about time I headed home."
            show ep3 sat_susanlily_047 with d
            lily "But I will take this. Tonight is going to be a long night."
            show ep3 sat_susanlily_048 with d
            susan "Oh Lily, you're so fun."
            chloe "Yes, she is..." (what_italic=True)
        "Close the lid":
            $ ep3_sat_susanlily_close_the_lid = True
            $ player_choice("ep3_sat_susanlily_close_the_lid:true")
            play sound laptop_close_lid volume 0.7
            show ep3 sat_susanlily_022 with d
            simon "Exactly. Plus, we've already learned what we came here to learn."
            show ep3 sat_susanlily_023 with d
            simon "I think we'd better rest up and wait for Dylan to come back."
            simon "After that, we'll have to decide what to do with what we've found out today."
            show ep3 sat_susanlily_024 with d
            chloe "..."
            show ep3 sat_susanlily_025 with d
            chloe "(Hmmm...)"
            show ep3 sat_susanlily_026 with d
            chloe "(Awesome.)"
            show ep3 sat_susanlily_027 with d
            pause 0.5
            show black as ep3 with longer_dissolve
            pause 1
            chloe "*Moans.*"
            simon "Huh?"
    stop music fadeout 3.0
    jump ep3_22_van6