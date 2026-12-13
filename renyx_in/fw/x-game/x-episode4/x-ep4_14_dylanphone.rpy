label ep4_14_dylanphone:
    show ep4 dylanphone_001 with d
    simon "(She got pretty serious at the end there.)"
    show ep4 dylanphone_002 with d
    simon "(I hope everything's going all right on her end.)"
    show ep4 dylanphone_003 with d
    simon "(Well, I guess I should go get changed.)"
    show ep4 dylanphone_004 with d
    simon "(I should be able to get ready with time to spare.)"
    play sound shower fadein 2
    show ep4 dylanphone_005 with wipeleft
    simon "(Maybe I should get to campus quickly and find out more about the dorms.)"
    stop sound fadeout 1
    play sound_2 dress_shirt
    show ep4 dylanphone_006 with wipeleft
    simon "(I need to find a place to stay as soon as possible.)"
    stop music fadeout 2
    play sound cell_phone_vibrate volume 0.5
    show ep4 dylanphone_007 with d
    simon "(Maybe I could check in with...)"
    show ep4 dylanphone_008 with d
    simon "Huh?"
    stop sound fadeout 2
    show ep4 dylanphone_009 with d
    simon "Hey, Dylan."
    show ep4 dylanphone_013 with d
    dylan "Bro! You've been MIA for the last twenty-four hours!" (what_italic=True)
    dylan "What happened?" (what_italic=True)
    show ep4 dylanphone_011 with d
    simon "Well... a lot, honestly."
    show ep4 dylanphone_012 with d
    simon "I'll tell you when I get to campus."
    show ep4 dylanphone_010 with d
    dylan "No, sir. You'll tell me right now." (what_italic=True)
    show ep4 dylanphone_013 with d
    dylan "Come on down."
    show ep4 dylanphone_014 with d
    simon "What do you mean?"
    show ep4 dylanphone_015 with d
    simon "Are you, by chance...?"
    show ep4 dylanphone_016 with d
    simon "Dylan, please tell me that isn't you."
    play music outside_st_petersburg fadein 3 volume 0.3
    show ep4 dylanphone_017 with None
    dylan "Who else would it be?"
    show ep4 dylanphone_018 with d
    simon "My god, Dylan." (what_italic=True)
    show ep4 dylanphone_019 with d
    dylan "Hurry up!"
    dylan "Or do you not want to travel in style?"
    menu:
        "I want style"(True):
            $ ep4_dylanphone_i_want_style = True
            $ player_choice("ep4_dylanphone_i_want_style:true")
            $ points_dylan += 1
            show ep4 dylanphone_020 with d
            simon "Okay, you convinced me."
            simon "If we're going to do this, let's travel in style."
            show ep4 dylanphone_021 with d
            dylan "That's what I'm talking about!" (what_italic=True)
            show ep4 dylanphone_028_1 with d
            dylan "Bro!"
        "I want normalcy":
            $ ep4_dylanphone_i_want_normalcy = True
            $ player_choice("ep4_dylanphone_i_want_normalcy:true")
            show ep4 dylanphone_022 with d
            simon "Man, I just want to get to class."
            simon "Nothing flashy."
            show ep4 dylanphone_023 with d
            dylan "Bro, sometimes you hurt my feelings." (what_italic=True)
            show ep4 dylanphone_024 with d
            simon "Damn it, Dylan..."
            show ep4 dylanphone_025 with d
            dylan "But, all right." (what_italic=True)
            dylan "We'll do it your way." (what_italic=True)
            dylan "I'll come in through the less crowded parking lot." (what_italic=True)
            dylan "Like an ordinary person." (what_italic=True)
            show ep4 dylanphone_026 with d
            simon "Like an ordinary person? As opposed to?"
            show ep4 dylanphone_027 with d
            dylan "I guess you'll never know." (what_italic=True)
            show ep4 dylanphone_028 with d
            dylan "Bro!"
    show ep4 dylanphone_029 with d
    simon "Just one more thing..."
    show ep4 dylanphone_030 with d
    simon "Why are you wearing that?"
    show ep4 dylanphone_031 with d
    simon "And where do you get all these different vehicles from?"
    show ep4 dylanphone_032 with d
    dylan "Technically, those were two things you just asked."
    show ep4 dylanphone_033 with d
    dylan "But, I mean, how else would people know I'm Russian?"
    show ep4 dylanphone_034 with d
    simon "But you're not..."
    show ep4 dylanphone_035 with d
    simon "Never mind."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep4 dylanphone_036 with d
        dylan "Oh, I almost forgot."
        show ep4 dylanphone_037 with d
        dylan "I've got one for you too."
        show ep4 dylanphone_038 with d
        simon "Wait. I don't want to pretend to be Russian."
        show ep4 dylanphone_039 with d
        dylan "It's okay, man."
        dylan "You're my friend."
        dylan "So it's totally not cultural appropriation."
        show ep4 dylanphone_040 with d
        simon "That's not how that wor —"
        show ep4 dylanphone_041 with d
        simon "Never mind. Just give me the hat."
        show ep4 dylanphone_042 with d
        dylan "That's the spirit, bro!"
        play sound jeep_start_idle volume 0.5 
        show ep4 dylanphone_043 with d
        dylan "Come on!"
        show ep4 dylanphone_044 with vpunch
        simon "Whoa!"
        show ep4 dylanphone_045 with d
        dylan "Hold onto your hat, cowboy!"
        show ep4 dylanphone_046 with d
        simon "Yeah, I almost lost it there!"
        stop sound fadeout 2
        show ep4 dylanphone_047 with d
        dylan "Everything's fine now."
        dylan "I'll take it from here."
        stop music fadeout 2
    else:
        play sound jeep_start_away volume 0.5
        show ep4 dylanphone_048 with d
        dylan "Come on!"
        show ep4 dylanphone_049 with vpunch
        simon "Not again!"
        stop sound fadeout 2
        show ep4 dylanphone_050 with d
        dylan "You should have gotten used to this by now, bro!"
        stop music fadeout 2
    $ debug_other_path()
    pause
    jump ep4_15_dylancar