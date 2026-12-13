label ep5_10_afterclass:
    play sound door_heavy volume 0.4
    play music fireside_chat fadein 3 volume 0.3
    show ep5 afterclass_001 with wipeleft
    dylan "What's up, bro?"
    show ep5 afterclass_002 with d
    simon "Oh. Hey, Dylan. You're still here."
    show ep5 afterclass_003 with d
    simon "I thought you'd have run off after those girls."
    show ep5 afterclass_004 with d
    dylan "I was going to, but I didn't want to leave you all alone with her."
    show ep5 afterclass_005 with d
    simon "Thanks for waiting."
    show ep5 afterclass_006 with d
    dylan "You know... Last semester she told me she was going to make things hard for me."
    show ep5 afterclass_007 with d
    dylan "I thought she was talking about my dick."
    show ep5 afterclass_008 with d
    simon "What the...?"
    show ep5 afterclass_009 with d
    dylan "But now I know what she really meant."
    dylan "I didn't know she thought of me like that."
    if choice_made('ep5_universityclass_defend_dylan'):
        show ep5 afterclass_010 with d
        dylan "Good thing I have you, bro."
        dylan "You stood up to her for me."
        show ep5 afterclass_011 with d
        simon "I couldn't let her talk like that about my bro."
        show ep5 afterclass_012 with d
        dylan "Bro..."
        show ep5 afterclass_013 with d
        dylan "Well... at least we can fail together this time!"
        show ep5 afterclass_014 with d
        simon "What was that?"
        show ep5 afterclass_015 with d
        dylan "Come on, bro! We have to find those girls!"
    else:
        show ep5 afterclass_016 with d
        dylan "You did the right thing."
        dylan "Otherwise, she'd be looking over your shoulder like she did with me."
        show ep5 afterclass_017 with d
        dylan "Still... I was expecting a little more from you."
        show ep5 afterclass_018 with d
        simon "Well, I just —"
        show ep5 afterclass_019 with d
        dylan "You covered your own ass."
        dylan "That's fine."
        show ep5 afterclass_020 with d
        dylan "Come on. We've got to find those girls."
        show ep5 afterclass_021 with d
        dylan "You can actually help a bro out with this one."
        show ep5 afterclass_022 with d
        simon "Dylan..."
        show ep5 afterclass_023 with d
        dylan "Come on!"
    $ debug_other_paths()
    show ep5 afterclass_024 with wipedown
    simon "Okay. Which way did they go?"
    show ep5 afterclass_025 with d
    dylan "I think they were..."
    show ep5 afterclass_026 with d
    dylan "Oh, they're right over there!"
    stop music fadeout 5
    show ep5 afterclass_027 with d
    simon "Ah. Now we can get a good look at them!"
    show ep5 afterclass_028 with d
    dylan "That's right!"
    dylan "I couldn't see blondie's face before."
    play music sunny_days volume 0.4
    show ep5 afterclass_029 with d
    simon "She seems pretty."
    simon "Reminds me of..."
    show ep5 afterclass_030 with d
    simon "... Angela?!"
    show ep5 afterclass_031 with d
    angela "Hmm?"
    show ep5 afterclass_032 with d
    angela "[name], is that you?"
    show ep5 afterclass_033 with d
    angela "Hey! Dylan's here too."
    show ep5 afterclass_034 with d
    simon "Hey, Angela. I didn't know you went to school here too."
    show ep5 afterclass_035 with d
    angela "Strippers can study too!"
    show ep5 afterclass_036 with d
    simon "Umm..."
    show ep5 afterclass_037 with d
    angela "Oh, relax! It's no secret!"
    show ep5 afterclass_038 with d
    angela "*Whispers.* What is a secret is that I come here to recruit girls for our night club."
    show ep5 afterclass_039 with d
    simon "You do what?!"
    show ep5 afterclass_040 with d
    angela "I'm a job provider!"
    show ep5 afterclass_041 with d
    dylan "Nice." (what_bold=True)
    show ep5 afterclass_042 with d
    angela "We're thinking about expanding our club, so we're going to need more girls."
    show ep5 afterclass_043 with d
    angela "Let me introduce you to our first candidate."
    show ep5 afterclass_044 with d
    angela "Gabby!"
    show ep5 afterclass_045 with d
    gabby "Hey. What's up, boys?"
    show ep5 afterclass_046 with d
    angela "She has many qualifications, some of which I hope you will discover soon enough."
    show ep5 afterclass_047 with d
    simon "I thought you and Devilla did the whole good cop/bad cop routine."
    simon "What kind of cop will Gabby be at The Station?"
    show ep5 afterclass_048 with d
    angela "Ah. Well, we're actually thinking about doing a rebrand!"
    angela "With our plans for expansion, the club will no longer be known as The Station. We're now going to be..."
    show ep5 afterclass_049 with d
    angela "The Hell Angels!"
    show ep5 afterclass_050 with d
    dylan "Good, good, very good!" (what_bold=True)
    show ep5 afterclass_051 with d
    simon "So... what sort of work are you going to be doing there?"
    show ep5 afterclass_052 with d
    gabby "All kinds of jobs... I guess?"
    show ep5 afterclass_053 with d
    gabby "Actually, Angela told me I've got to start here."
    gabby "The fact of the matter is: I don't have any clients yet."
    show ep5 afterclass_054 with d
    angela "Why don't you help her out, [name]?"
    show ep5 afterclass_055 with d
    simon "Help her? How?"
    show ep5 afterclass_056 with d
    angela "Well, you two have freshmen classes together, don't you?"
    angela "Just have a talk with her..."
    show ep5 afterclass_057 with hpunch
    simon "Here on campus. Really?!"
    show ep5 afterclass_058 with d
    angela "Oh, [name]. You're silly."
    show ep5 afterclass_059 with d
    angela "We provide a wide variety of services!"
    angela "Not everything has to be what you saw during The Test."
    angela "She really is just going to have a chat with you."
    show ep5 afterclass_060 with d
    gabby "We have ethics class next."
    gabby "From what I hear, it's a great place for a conversation."
    show ep5 afterclass_061 with d
    simon "Well, I don't see any harm in that."
    show ep5 afterclass_062 with d
    simon "Dylan?"
    show ep5 afterclass_063 with d
    dylan "I actually have a different class now." (what_bold=True)
    dylan "But good luck to you." (what_bold=True)
    show ep5 afterclass_064 with d
    simon "See you later then, Dylan."
    show ep5 afterclass_065 with d
    simon "You too, Angela!"
    show ep5 afterclass_066 with d
    angela "Bye-bye!"
    show ep5 afterclass_067 with d
    gabby "So..."
    show ep5 afterclass_068 with d
    gabby "You're [name], right?"
    show ep5 afterclass_069 with d
    simon "Yes. And you're Gabby?"
    show ep5 afterclass_070 with d
    gabby "Gabriela actually. But you can just call me Gabby."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep5 afterclass_071 with d
        simon "I remember you from yesterday."
        show ep5 afterclass_072 with d
        gabby "You were wearing an interesting hat. It caught my eye."
        show ep5 afterclass_073 with d
        gabby "I would have thought it strange, but you were so confident in wearing it..."
        show ep5 afterclass_074 with d
        gabby "It was sort of sexy even."
        show ep5 afterclass_075 with d
        simon "Wow..."
        show ep5 afterclass_076 with d
        simon "Thanks."
    $ debug_other_path()
    jump ep5_11_gabbyclass