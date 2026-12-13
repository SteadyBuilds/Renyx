label ep5_08_universitydylan:
    stop music fadeout 5
    if choice_made('ep4_livingsituation_dylan'):
        play music from_luna_to_mars fadein 5 volume 0.35
        show ep5 universitydylan_001 with wipeleft
        simon "Wow..."
        show ep5 universitydylan_002 with d
        simon "No flashy ride today?"
        show ep5 universitydylan_003 with d
        dylan "Of course not."
        dylan "I can't exactly drive back today."
        show ep5 universitydylan_004 with d
        simon "And why's that?"
        show ep5 universitydylan_005 with d
        dylan "Dude... Today is the first real day of college."
        show ep5 universitydylan_006 with d
        dylan "In other words, this is the day we get wasted!"
        show ep5 universitydylan_007 with d
        simon "What was all that talk about seeking an education and worrying about the future then?"
        show ep5 universitydylan_008 with d
        dylan "Who said there's no knowledge to be gained in the arms of a beautiful woman?"
        show ep5 universitydylan_009 with d
        dylan "Especially if the two of you are under the influence."
        show ep5 universitydylan_010 with d
        dylan "I've seen what you're like when you drink."
        dylan "You unleash the inner [name]."
        show ep5 universitydylan_011 with d
        simon "And you..."
        simon "... Well, you get arrested."
        if choice_made('ep3_04_challenge_won'):
            show ep5 universitydylan_012 with d
            dylan "Good thing I have you to bail me out."
            show ep5 universitydylan_013 with d
            dylan "The King of The Station!"
            show ep5 universitydylan_014 with d
            dylan "Conqueror of The Test!"
            show ep5 universitydylan_015 with d
            dylan "And most importantly..."
            show ep5 universitydylan_016 with d
            dylan "My bro!"
            show ep5 universitydylan_017 with d
            simon "Bro..."
            play sound bus_stop_arrival_short volume 0.4
            show ep5 universitydylan_018 with d
            dylan "Bro!"
            show ep5 universitydylan_019 with d
            simon "Come on, bro."
            simon "Time to make history."
            stop sound fadeout 1
            show ep5 universitydylan_038 with fade
            dylan "So..."
        else:
            show ep5 universitydylan_020 with d
            dylan "I had to pay Devilla and Angela money out of my own pocket to post bail for that."
            dylan "They didn't let me try \"The Test\" either."
            dylan "I hope they let me take it someday though."
            show ep5 universitydylan_021 with d
            dylan "Unlike some people, I won't fail!"
            show ep5 universitydylan_022 with d
            simon "If you saw what I saw, you'd fail pretty damn quick."
            show ep5 universitydylan_023 with d
            dylan "Hah! I doubt that!"
            show ep5 universitydylan_024 with d
            dylan "..."
            show ep5 universitydylan_025 with d
            dylan "Was it really that difficult?"
            show ep5 universitydylan_026 with d
            simon "I can't tell you that."
            simon "Only the chosen few know."
            show ep5 universitydylan_027 with d
            dylan "Bro..."
            show ep5 universitydylan_019_1 with d
            simon "Come on. It's time."
            show ep5 universitydylan_038 with fade
            dylan "So..."
        $ debug_other_path()
    else:
        show ep5 universitydylan_028 with long_fade
        simon "(Wow, there sure are a lot of people on here today.)"
        show ep5 universitydylan_029 with d
        simon "(Must be because it's the start of the semester...)"
        show ep5 universitydylan_030 with d
        simon "(Hold on...)"
        simon "(Is that...?)"
        play music from_luna_to_mars volume 0.2
        show ep5 universitydylan_031 with d
        simon "Dylan?"
        show ep5 universitydylan_032 with d
        dylan "Bro!"
        show ep5 universitydylan_033 with d
        simon "You're riding the bus?"
        simon "What happened?"
        show ep5 universitydylan_034 with d
        dylan "It's our first real day of college."
        dylan "There's no way I'm going home sober!"
        show ep5 universitydylan_035 with d
        simon "Right..."
        show ep5 universitydylan_036 with d
        dylan "And you're coming with me."
        show ep5 universitydylan_037 with d
        simon "I am?"
        show ep5 universitydylan_043 with d
        dylan "Yup."
        dylan "After class of course."
        dylan "You've got to focus on your studies too."
    $ debug_other_path()
    show ep5 universitydylan_038 with d
    dylan "What classes do you have today?"
    show ep5 universitydylan_039 with d
    simon "Hmm... I think the first one is..."
    show ep5 universitydylan_040 with d
    simon "Introduction to Economics."
    show ep5 universitydylan_041 with d
    dylan "Oh, cool. We're taking the same class!"
    show ep5 universitydylan_042 with d
    simon "You're taking ECON 101 too?"
    play sound bus_brakes volume 0.4
    show ep5 universitydylan_043 with d
    dylan "Yeah."
    dylan "I failed it last year."
    show ep5 universitydylan_044 with d
    simon "How'd you fail an introductory course?"
    jump ep5_09_universityclass