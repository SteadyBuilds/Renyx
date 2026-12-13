label ep4_16_university:
    if choice_made('ep4_dylanphone_i_want_style'):
        play music i_feel_good fadein 4 volume 0.32
        play sound car_stop_breakes volume 0.5
        show ep4 university_001 with d
        dylan "And... we're here!"
        show ep4 university_002 with d
        simon "Dylan..."
        simon "I didn't think it would be this crowded here!"
        show ep4 university_003 with d
        dylan "Pfft."
        dylan "I thought you said you wanted to do this in style."
        show ep4 university_004 with d
        simon "Yeah, but..."
        show ep4 university_005 with d
        dylan "And don't forget your hat."
        show ep4 university_006 with d
        simon "Well, I guess that's what I agreed to."
        show ep4 university_007 with d
        dylan "Here we go."
        play sound school_crowd volume 0.2 fadein 2
        show ep4 university_008 with wipeleft
        simon "(I guess now people think I'm a weirdo.)"
        show ep4 university_009 with d
        simon "(Good for me.)"
        show ep4 university_010 with d
        simon "What's up?"
        show ep4 university_011 with d
        student_uni_female "Hey."
        show ep4 university_012 with d
        dylan "Bro!"
        show ep4 university_013 with d
        dylan "Nice."
        show ep4 university_014 with d
        dylan "Next time, try an accent."
        show ep4 university_015 with d
        dylan "Trust me, bro. It always works."
        show ep4 university_016 with d
        simon "Oh really? Maybe I will..."
        stop sound fadeout 3
        show ep4 university_017 with d
        librarian "Gentlemen."
        show ep4 university_018 with d
        dylan "Ma'am." (what_bold=True)
        show ep4 university_019 with d
        librarian "Please take off your hats before entering."
        show ep4 university_020 with d
        dylan "Oh man..." (what_bold=True)
        show ep4 university_021 with d
        simon "The going was good while it lasted."
        jump ep4_16_university_library
    else:
        play music i_feel_good fadein 2 volume 0.32
        play sound car_stop_breakes volume 0.5
        show ep4 university_022 with d
        dylan "Well... here we are."
        show ep4 university_023 with d
        simon "I thought there'd be more people around."
        show ep4 university_024 with d
        dylan "This is like the back door of the campus."
        show ep4 university_025 with d
        dylan "Only without the fun you usually have with back doors."
        show ep4 university_026 with d
        dylan "If you catch my drift."
        show ep4 university_027 with d
        simon "I'm at a complete loss for words."
        show ep4 university_028 with d
        dylan "What? Never visited the back door with a girl before?"
        if choice_made('ep4_emilyvisit_anal'):
            show ep4 university_029 with d
            simon "Of course I have."
            show ep4 university_030 with d
            simon "As a matter of fact, it was with this girl I met up with yesterday..."
            show ep4 university_031 with d
            dylan "My boy! You truly are a legend!"
            show ep4 university_032 with d
            dylan "You'll do just fine here."
            dylan "Trust me."
            show ep4 university_033 with d
            dylan "All you have to do is follow your ol' friend Dylan here."
        else:
            show ep4 university_034 with d
            simon "Not that I remember..."
            show ep4 university_035 with d
            dylan "Dude... that's something you'd remember."
            show ep4 university_036 with d
            simon "Oh really?"
            simon "And you have experience in the matter?"
            show ep4 university_037 with d
            dylan "Umm..."
            show ep4 university_038 with d
            dylan "Pssht... You know, dude?"
            show ep4 university_039 with d
            simon "I really don't."
            show ep4 university_040 with d
            dylan "Hey, look over there."
            show ep4 university_041 with d
            dylan "I think that's where we need to go."
            show ep4 university_042 with d
            simon "What? Where?"
            show ep4 university_043 with d
            simon "Hey, you still haven't answered me!"
        $ debug_other_path()
        play sound school_crowd fadein 2 volume 0.5
        show ep4 university_044 with wipeleft
        dylan "Come on. The library's this way."
        show ep4 university_019_1 with d
        librarian "Please take off your hat before entering."
        show ep4 university_020_1 with d
        dylan "Dude..." (what_bold=True)
        show ep4 university_021_1 with d
        simon "It was good while it lasted."
        show ep4 university_045 with d
        dylan "After you, bro."
        stop sound fadeout 2
    $ debug_other_path()
label ep4_16_university_library:
    show ep4 university_046 with wipeleft
    simon "Are you sure we should be here?"
    show ep4 university_047 with d
    dylan "What do you mean?"
    stop music
    play sound shhh volume 0.35
    show ep4 university_048 with vpunch
    librarian "Shhhh!"
    show ep4 university_049 with d
    simon "*Whispering.* That's what I mean."
    show ep4 university_050 with d
    simon "*Whispering.* Isn't there some lecture we're supposed to attend?"
    simon "*Whispering.* It'll be hard to hold a lecture if everyone's supposed to stay quiet."
    show ep4 university_051 with d
    dylan "The opening lecture? That boring thing? Nah."
    dylan "It's way better to hang here."
    show ep4 university_052 with d
    dylan "Besides, she's here too."
    show ep4 university_053 with d
    simon "Who's she?"
    play music corner_head fadeout 2 fadein 2 volume 0.32
    show ep4 university_054 with d
    chloe "H-hi, [name]."
    show ep4 university_055 with d
    simon "Oh! Hey, Chloe!"
    show ep4 university_056 with d
    simon "Are you okay?"
    show ep4 university_057 with d
    chloe "Yeah..."
    show ep4 university_058 with d
    chloe "But I wanted to apologize."
    show ep4 university_059 with d
    simon "Apologize? What for?"
    show ep4 university_060 with d
    chloe "Umm..."
    show ep4 university_061 with d
    dylan "You know what? I just remembered that I have some international business to attend to." (what_bold=True)
    show ep4 university_062 with d
    dylan "See you later, friends." (what_bold=True)
    show ep4 university_063 with d
    simon "Right..."
    show ep4 university_064 with d
    simon "So..."
    show ep4 university_065 with d
    chloe "Sorry about the other day."
    chloe "I get kind of intense when I'm..."
    show ep4 university_066 with d
    chloe "... excited."
    show ep4 university_067 with d
    chloe "I might have pushed you too far."
    if choice_made('ep3_sat_chloesex_continue'):
        show ep4 university_068 with d
        chloe "But I'm so glad you could accept me for who I am."
        show ep4 university_069 with d
        chloe "It's hard to be an open book sometimes."
        show ep4 university_070 with d
        chloe "Thank you for that."
        show ep4 university_071 with d
        simon "You don't need to thank me."
        show ep4 university_072 with None
        julia "Heeey, Twinkle T-"
        show ep4 university_073 with d
        julia "Oh."
        show ep4 university_074 with d
        simon "Hey, Julia!"
        show ep4 university_075 with d
        julia "Sorry to interrupt."
        if choice_made('ep2_julia_kiss'):
            show ep4 university_076 with d
            simon "(Oh fuck.)"
            show ep4 university_077 with d
            simon "(This situation could so easily go to shit.)"
            show ep4 university_078 with d
            simon "(Think, [name]. Think!)"
            show ep4 university_079 with d
            chloe "Hi, I'm Chloe!"
            chloe "I'm helping the incoming freshmen like [name] here."
            show ep4 university_080 with d
            chloe "Right?"
            show ep4 university_081 with d
            simon "(Whoa. Thanks, Chloe!)"
            show ep4 university_082 with d
            simon "That's right."
            show ep4 university_083 with d
            julia "I'm Julia."
            julia "Do you hug them all, or just the ones you think are cute?"
            show ep4 university_084 with d
            chloe "What?"
            show ep4 university_085 with d
            julia "Never mind."
        $ debug_other_path()
    else:
        menu:
            "It was too much":
                $ ep4_university_it_was_too_much = True
                $ player_choice("ep4_university_it_was_too_much:true")
                show ep4 university_086 with d
                simon "You really had me worried."
                simon "I didn't think things would go down like that."
                show ep4 university_087 with d
                chloe "I'm sorry."
                show ep4 university_088 with d
                simon "It's okay. It's just not really my thing."
                show ep4 university_089 with d
                chloe "I understand!"
            "It's fine"(True):
                $ ep4_university_its_fine = True
                $ player_choice("ep4_university_its_fine:true")
                show ep4 university_090 with d
                $ points_chloe += 1
                simon "It's fine."
                simon "I just think you scared me a bit."
                show ep4 university_091 with d
                chloe "I can't blame you for feeling that way."
                show ep4 university_092 with d
                chloe "I'm really sorry."
                show ep4 university_093 with d
                simon "It's okay. It's all in the past."
        show ep4 university_094 with d
        julia "Hey, Twinkle Toes!"
        show ep4 university_095 with d
        julia "Oh, and hello to you too."
        show ep4 university_096 with d
        chloe "Hi, I'm Chloe! Are you [name]'s friend?"
        show ep4 university_097 with d
        julia "That's right. I am"
        julia "I'm Julia."
    $ debug_other_path()
    show ep4 university_098 with d
    julia "Glad you ended up coming after all."
    show ep4 university_099 with d
    chloe "Why? Were you thinking about not coming to class?"
    show ep4 university_100 with d
    simon "Well... I haven't had a chance to tell you yet, but things with Lily didn't end very well yesterday."
    show ep4 university_101 with d
    chloe "Oh no! What happened?"
    show ep4 university_102 with d
    julia "Wait. Does she know about all that too?"
    show ep4 university_103 with d
    simon "Yeah. Chloe's been helping me with this mess."
    show ep4 university_104 with d
    simon "The latest news is that we weren't able to talk all that much..."
    show ep4 university_105 with d
    simon "... And I may have overstepped some boundaries..."
    show ep4 university_106 with d
    simon "Then I got kicked out of my apartment."
    show ep4 university_107 with d
    chloe "Oh no! What are you going to do?"
    show ep4 university_108 with d
    chloe "Do you have a place to stay?"
    show ep4 university_109 with d
    simon "I'm still trying to work that part out."
    simon "But Dylan invited me to stay at his place."
    if choice_made('points_chloe', 8):
        $ ep4_chloe_invite = True
        $ player_choice("ep4_chloe_invite:true")
        show ep4 university_110 with d
        chloe "Well... that could work..."
        show ep4 university_111 with d
        chloe "But if it doesn't work out, we've got a spare room at my place."
        show ep4 university_112 with d
        julia "*Gasps.*"
        show ep4 university_113 with d
        chloe "Dylan is a great friend, but I couldn't imagine being his roommate."
        show ep4 university_114 with d
        chloe "Whatever you decide, just let me know."
    else:
        show ep4 university_115 with d
        chloe "Ah, that's good!"
        chloe "Glad you have that figured out at least."
    $ debug_other_path()
    show ep4 university_116 with d
    chloe "Anyway, you can always talk to the campus faculty about housing."
    chloe "They should be talking about all that at the opening lecture."
    show ep4 university_117 with d
    simon "Right. Are you heading that way too?"
    show ep4 university_118 with d
    chloe "No, that's just for the freshmen."
    show ep4 university_119 with d
    chloe "But you should go."
    show ep4 university_120 with d
    simon "All right then."
    simon "Shall we, Julia?"
    show ep4 university_121 with d
    julia "I was already moving in that direction."
    show ep4 university_122 with d
    simon "Thanks for the help, Chloe! See you later."
    show ep4 university_123 with d
    chloe "See you, [name]."
    show ep4 university_124 with d
    chloe "Nice to meet you, Julia!"
    play music same_kind_of_paradise fadeout 3 fadein 2 volume 0.32
    if choice_made_skip_debug("ep4_chloe_invite"):
        show ep4 university_125 with wipeleft
        julia "So... you're staying at Chloe's then?"
        show ep4 university_126 with d
        simon "I still haven't decided."
        show ep4 university_127 with d
        julia "She's pretty. Maybe you should."
    show ep4 university_128 with d
    julia "It's a shame I can't help with the whole living situation."
    show ep4 university_129 with d
    simon "It's fine, Julia."
    simon "You've done enough already, giving me the courage to come here today and all."
    simon "For that alone I'm eternally grateful."
    if choice_made('points_julia', 5):
        $ ep4_julia_invite = True
        $ player_choice("ep4_julia_invite:true")
        show ep4 university_130 with d
        julia "Aww..."
        show ep4 university_131 with d
        julia "You know... I can't really invite anyone over to my place."
        julia "Even more so a boy."
        show ep4 university_132 with d
        julia "However..."
        show ep4 university_133 with d
        julia "My mother always watches her talk shows on TV, and they always start at midnight."
        julia "I doubt she'd hear if anyone were to slip in through my bedroom window around that time."
        show ep4 university_134 with d
        simon "How nice of her to have a set schedule..."
        show ep4 university_135 with d
        simon "Oh! You're telling me to — "
        show ep4 university_136 with d
        julia "Technically, I'm not telling you jack shit..."
        julia "I'm just talking to myself."
        show ep4 university_137 with d
        simon "Thanks, Julia. I'll let you know what I decide."
    $ debug_other_path()
    show ep4 university_138 with d
    julia "Well, I think we're here."
    show ep4 university_139 with d
    simon "Are you sure this is the place?"
    show ep4 university_140 with d
    julia "I'm a genius, remember?"
    show ep4 university_141 with d
    simon "Right."
    simon "Then why come to college if you're a genius?"
    show ep4 university_142 with d
    julia "People need to find some inspiration, obviously."
    show ep4 university_143 with d
    simon "Ah, of course. That makes sense."
    show ep4 university_144 with d
    simon "(The opening lecture was a bunch of bullshit about what not to do.)"
    show ep4 university_145 with d
    simon "(But it somehow put Julia in a good mood.)"
    show ep4 university_146 with d
    simon "(She looks like she belongs here.)"
    show ep4 university_147 with wipeleft
    simon "(She even got along well with Chloe and Dylan after she had more time to talk with them.)"
    stop music fadeout 5
    show ep4 university_148 with d
    simon "(It almost made me forget about all my other problems.)"
    show ep4 university_149 with d
    simon "(Almost.)"
    show ep4 university_150 with d
    simon "(I still had to meet Alyssa and figure out some way to get into the charity ball.)"
    jump ep4_17_alyssadance