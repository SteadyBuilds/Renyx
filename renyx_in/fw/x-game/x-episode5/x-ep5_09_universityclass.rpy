label ep5_09_universityclass:
    play sound highschool_crowd1 volume 0.2
    stop music fadeout 10 
    play music radio_graffiti volume 0.4 fadein 5
    show ep5 universityclass_001 with wipeleft
    dylan "Well, first of all..."
    show ep5 universityclass_002 with d
    dylan "... The subject matter is crazy difficult."
    stop sound fadeout 5
    play sound door_open_hard
    show ep5 universityclass_003 with d
    dylan "And second..."
    show ep5 universityclass_004 with d
    dylan "... The professor's scorching hot."
    show ep5 universityclass_005 with d
    simon "Is she really allowed to dress like that for work?"
    show ep5 universityclass_006 with d
    dylan "Dude... She's a fully grown, well-adjusted woman."
    dylan "She can wear whatever she wants."
    show ep5 universityclass_007 with d
    dylan "And I'm so glad those are the clothes she likes to wear."
    show ep5 universityclass_008 with d
    professor "Hello, students!"
    professor "Welcome, everyone."
    show ep5 universityclass_009 with d
    professor "That goes for the new faces..."
    show ep5 universityclass_010 with d
    professor "... and the old ones as well."
    show ep5 universityclass_011 with d
    dylan "Hello, professor." (what_bold=True)
    show ep5 universityclass_012 with d
    simon "(There's that sudden change of accents again!)"
    show ep5 universityclass_013 with d
    professor "Please, find your seats."
    show ep5 universityclass_014 with wipeleft
    professor "For our first class, we're going to be giving an overview of world economics..."
    show ep5 universityclass_015 with d
    dylan "*Whispers.* Dude..."
    show ep5 universityclass_016 with d
    dylan "*Whispers.* Hey. Dude..."
    show ep5 universityclass_017 with d
    simon "What is it?"
    show ep5 universityclass_018 with d
    dylan "Check that girl out."
    show ep5 universityclass_019 with d
    simon "I think I saw her yesterday."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep5 universityclass_020 with d
        simon "Yeah, I'm sure I did!"
        show ep5 universityclass_021 with d
        simon "That's the girl who said hi to me!"
        show ep5 universityclass_022 with d
        dylan "You're right!"
    show ep5 universityclass_023 with d
    dylan "Dude... Don't look now... but I think she's checking us out."
    show ep5 universityclass_024 with d
    simon "Is she?"
    show ep5 universityclass_025 with d
    dylan "Dude!"
    dylan "I told you not to look!"
    show ep5 universityclass_026 with d
    simon "Check that out!"
    simon "She has a friend!"
    show ep5 universityclass_027 with d
    dylan "I bet her friend is hot too."
    stop music fadeout 5
    show ep5 universityclass_028 with d
    simon "I think we're about to find out."
    simon "I think she's about to look this way."
    show ep5 universityclass_029 with d
    dylan "Oh, I can't wait to —"
    play music easy volume 0.4
    show ep5 universityclass_030 with d
    professor "To pass this class, I hope."
    show ep5 universityclass_031 with d
    dylan "Oh. Hello, ma'am." (what_bold=True)
    show ep5 universityclass_032 with d
    professor "Dylan, right?"
    show ep5 universityclass_033 with d
    professor "I see you've made a new friend."
    show ep5 universityclass_034 with d
    professor "And what's your name?"
    show ep5 universityclass_035 with d
    simon "It's [name]."
    show ep5 universityclass_036 with d
    professor "[name], were you paying attention to my lecture..."
    show ep5 universityclass_037 with d
    professor "... or to something else?"
    show ep5 universityclass_038 with d
    simon "Class of course!"
    show ep5 universityclass_039 with d
    professor "Oh really?"
    professor "Then what is the subject of today's class?"
    menu:
        "The stock market":
            $ ep5_universityclass_stock_market = True
            $ player_choice("ep5_universityclass_stock_market:true")
            show ep5 universityclass_040 with d
            simon "It's about... the stock market...?"
            show ep5 universityclass_041 with d
            professor "The stock market?"
            professor "On the first day of ECON 101?"
            show ep5 universityclass_042 with d
            professor "You must be smart, wishing to discuss such advanced topics."
            show ep5 universityclass_043 with d
            professor "Maybe you should be doing the teaching."
            show ep5 universityclass_044 with d
            simon "Sorry, professor."
            simon "I'll pay more attention."
            show ep5 universityclass_045 with d
            professor "Good to know."
        "International politics":
            $ ep5_universityclass_international_politics = True
            $ player_choice("ep5_universityclass_international_politics:true")
            show ep5 universityclass_046 with d
            simon "Hmm..."
            show ep5 universityclass_047 with d
            simon "International politics of course."
            show ep5 universityclass_048 with d
            professor "International... politics?"
            show ep5 universityclass_049 with d
            professor "Are you sure you're in the right place?"
            show ep5 universityclass_050 with d
            professor "The political science course is right next door."
            show ep5 universityclass_045 with d
            professor "You should pay more attention."
        "World economics"(True):
            $ ep5_universityclass_world_economy = True
            $ player_choice("ep5_universityclass_world_economy:true")
            show ep5 universityclass_051 with d
            simon "It was something about world economics."
            show ep5 universityclass_052 with d
            professor "World economics, huh...?"
            show ep5 universityclass_053 with d
            professor "Hmm..."
            show ep5 universityclass_054 with d
            professor "Then you really were paying attention!"
            show ep5 universityclass_055 with d
            simon "(Holy shit. I got it!)"
            show ep5 universityclass_045 with d
            professor "Good to know you can multitask."
        "Ask Dylan":
            $ ep5_universityclass_ask_dylan = True
            $ player_choice("ep5_universityclass_ask_dylan:true")
            show ep5 universityclass_046 with d
            simon "Umm..."
            show ep5 universityclass_056 with d
            simon "Dylan?"
            show ep5 universityclass_057 with d
            dylan "World economics." (what_bold=True)
            show ep5 universityclass_058 with d
            dylan "You were explaining how the events happening on the other side of the world can affect us here." (what_bold=True)
            show ep5 universityclass_059 with d
            simon "(Wow...)"
            show ep5 universityclass_060 with d
            professor "Very we —"
            show ep5 universityclass_061 with d
            dylan "As with the motherland, for example, when something happe —" (what_bold=True)
            show ep5 universityclass_062 with d
            professor "That's..."
            professor "... quite enough, Dylan. Thank you."
    $ debug_other_path()
    show ep5 universityclass_063 with d
    professor "Moving on..."
    play sound school_bell volume 0.7 
    show ep5 universityclass_064 with long_fade
    stop sound
    professor "Well, I'm afraid that's all for today, folks."
    play sound highschool_crowd1 volume 0.2 
    show ep5 universityclass_065 with d
    dylan "*Whispers.* Bro, let's get out of here and find those girls."
    stop sound fadeout 5
    show ep5 universityclass_066 with d
    simon "Good idea."
    show ep5 universityclass_067 with d
    professor "Not so fast, you."
    show ep5 universityclass_068 with d
    simon "Huh?"
    show ep5 universityclass_069 with d
    professor "Go ahead, Dylan."
    professor "Your friend will join you in a moment."
    show ep5 universityclass_070 with d
    dylan "Sorry, bro..." (what_bold=True)
    play sound door_open_hard
    show ep5 universityclass_071 with d
    professor "May I have a word with you, [name]?"
    show ep5 universityclass_072 with d
    simon "(It's not like she's giving me much of a choice.)"
    show ep5 universityclass_073 with d
    simon "Um... Of course."
    play sound dress_shirt_fold volume 0.5
    show ep5 universityclass_074 with d
    professor "I'll get straight to the point."
    show ep5 universityclass_075 with d
    professor "Don't be like him."
    show ep5 universityclass_076 with d
    simon "Him?"
    show ep5 universityclass_077 with d
    professor "Dylan."
    show ep5 universityclass_078 with d
    professor "We tolerate his behavior because he comes from a different culture."
    professor "You, on the other hand, do not share that privilege."
    show ep5 universityclass_079 with d
    simon "(A different culture?)"
    simon "(Does that mean the professors here also think he's Russian?)"
    show ep5 universityclass_080 with d
    simon "(I'm starting to think no one around here has a brain.)"
    show ep5 universityclass_081 with d
    professor "You know... I understand what's going on."
    professor "You're young, and there are plenty of pretty girls hanging around."
    show ep5 universityclass_082 with d
    professor "You're just horny and looking to have some fun."
    show ep5 universityclass_083 with d
    professor "And there's nothing wrong with that."
    show ep5 universityclass_084 with d
    simon "(She sure is straightforward!)"
    show ep5 universityclass_085 with d
    professor "You were even checking me out."
    professor "And that's okay as well."
    show ep5 universityclass_086 with d
    professor "But you can't keep talking and interrupting my class."
    professor "You get a pass for today, but I want you to remember one thing."
    show ep5 universityclass_087 with d
    professor "I can fail you in this subject — in more ways than one."
    show ep5 universityclass_088 with d
    professor "And if that happens, you'll end up a friendless loser."
    professor "Just like Dylan."
    show ep5 universityclass_089 with d
    simon "Wow..."
    show ep5 universityclass_090 with d
    professor "Hmm... From the look on your face, I can tell you got the message."
    professor "You seem to have more than one functioning neuron, unlike your friend."
    if choice_made('ep5_universityclass_world_economy'):
        show ep5 universityclass_091 with d
        professor "You were even paying attention in class and managed to squeak out the right answer."
        professor "You might be able to go places."
    $ debug_other_path()
    show ep5 universityclass_092 with d
    professor "So the next logical step would be to apologize."
    show ep5 universityclass_091 with d
    professor "Or you might end up in trouble."
    professor "So, what do you say?"
    menu:
        "Defend Dylan"(True):
            $ ep5_universityclass_defend_dylan = True
            $ player_choice("ep5_universityclass_defend_dylan:true")
            show ep5 universityclass_093 with d
            simon "He told me he failed your class before. Is that true?"
            show ep5 universityclass_094 with d
            professor "Yes. That one is useless."
            show ep5 universityclass_095 with d
            simon "Did you threaten him like you're threatening me now?"
            show ep5 universityclass_096 with d
            professor "What?"
            show ep5 universityclass_097 with d
            simon "You heard me. Did you talk to him like you're talking to me?"
            simon "Did you tell him you'd make his life a living hell if he didn't bow before you?"
            show ep5 universityclass_098 with d
            professor "That's a big leap from what I was getting at."
            professor "I was just giving you some advice."
            professor "He, though, refused to listen."
            show ep5 universityclass_099 with d
            simon "You have no idea who he is."
            simon "Or how he thinks."
            show ep5 universityclass_100 with d
            professor "Thinks? That Neanderthal couldn't solve a simple math problem."
            show ep5 universityclass_099 with d
            simon "He might not be your brightest student, but he's one hell of a friend."
            show ep5 universityclass_101 with d
            professor "You know, I saw potential in you."
            show ep5 universityclass_102 with d
            professor "Now, I'm not so sure..."
            play sound dress_shirt_fold volume 0.4 
            show ep5 universityclass_103 with d
            professor "Don't say I didn't warn you."
            show ep5 universityclass_104 with d
            simon "This is far from over, isn't it?"
            show ep5 universityclass_105 with d
            professor "We'll see."
        "Apologize":
            $ ep5_universityclass_apologize = True
            $ player_choice("ep5_universityclass_apologize:true")
            show ep5 universityclass_106 with d
            simon "You're right."
            simon "I'm sorry I disturbed your class."
            show ep5 universityclass_107 with d
            professor "Ah, that's so great to hear!"
            professor "What an excellent start."
            show ep5 universityclass_108 with d
            professor "I knew I saw potential in you."
            show ep5 universityclass_109 with d
            professor "Now, do you have anything else to apologize for?"
            show ep5 universityclass_110 with d
            simon "I... don't think so?"
            show ep5 universityclass_111 with d
            simon "(What is she talking about?)"
            show ep5 universityclass_112 with d
            simon "(What else did I do wrong?)"
            show ep5 universityclass_113 with d
            simon "(Oh...)"
            show ep5 universityclass_114 with d
            simon "I'm doing that thing right now, aren't I?"
            show ep5 universityclass_115 with d
            professor "Yes, you are."
            show ep5 universityclass_116 with d
            simon "Sorry."
            show ep5 universityclass_117 with d
            professor "What for?"
            show ep5 universityclass_118 with d
            simon "For staring."
            show ep5 universityclass_119 with d
            professor "Staring at what?"
            show ep5 universityclass_120 with d
            simon "Your..."
            show ep5 universityclass_121 with d
            professor "My...?"
            show ep5 universityclass_122 with d
            simon "Do you really want me to say it?"
            show ep5 universityclass_123 with d
            professor "Of course."
            professor "Otherwise, it would just be an empty apology."
            show ep5 universityclass_124 with d
            simon "Fine."
            simon "Sorry for staring..."
            show ep5 universityclass_125 with d
            simon "... at your massive tits!"
            show ep5 universityclass_126 with d
            professor "Ugh... A true lack of class."
            show ep5 universityclass_127 with d
            simon "What? You're the one who asked me to say it!"
            show ep5 universityclass_128 with d
            professor "Yeah, but there were better ways of wording it."
            play sound dress_shirt_fold volume 0.4 
            show ep5 universityclass_129 with d
            professor "Anyway, you may still have potential."
            show ep5 universityclass_130 with d
            professor "I'll be in touch."
            show ep5 universityclass_131 with d
            simon "Potential?"
    $ debug_other_path()
    show ep5 universityclass_132 with d
    simon "What in the hell kind of talk was that?"
    jump ep5_10_afterclass