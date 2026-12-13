label ep3_08_bookstore:
    play music new_again fadein 2 volume 0.3
    show ep3 sat_bookstore_001 with fade
    simon "You can't go around telling everyone there's a bear on the loose!"
    show ep3 sat_bookstore_002 with d
    simon "But, uh, did you actually see the bear?"
    show ep3 sat_bookstore_003 with d
    dylan "Nope, no sign of it."
    dylan "I actually just remembered that event going on at the bookstore today."
    dylan "I'm glad I remembered it before driving off."
    show ep3 sat_bookstore_004 with d
    dylan "Chloe should be there too if you haven't talked to her already."
    show ep3 sat_bookstore_005 with d
    dylan "Oh, speak of the devil."
    show ep3 sat_bookstore_005_1 with d
    pause
    show ep3 sat_bookstore_006 with d
    simon "What's she doing all by herself over there?"
    show ep3 sat_bookstore_006_1 with d
    dylan "Did something bad happen?"
    show ep3 sat_bookstore_007 with d
    simon "Let's head over."
    show ep3 sat_bookstore_008 with wipeleft
    dylan "Hello, Chloe!" (what_bold=True)
    show ep3 sat_bookstore_009 with d
    chloe "Oh. Hi, guys."
    show ep3 sat_bookstore_010 with d
    simon "Is everything okay, Chloe?"
    show ep3 sat_bookstore_011 with d
    chloe "Yeah, yeah. Everything's fine."
    show ep3 sat_bookstore_012 with d
    simon "What happened? Didn't get that autograph you wanted?"
    show ep3 sat_bookstore_013 with d
    chloe "I did. The problem is, it's going to be my last one."
    show ep3 sat_bookstore_010 with d
    simon "How so?"
    show ep3 sat_bookstore_013 with d
    chloe "The author used the event as his opportunity to announce that he's going to retire."
    chloe "I really liked his mystery series. And now it's over."
    show ep3 sat_bookstore_014 with d
    dylan "So your favorite mystery series is finished? How about you write your own mystery story?" (what_bold=True)
    show ep3 sat_bookstore_015 with d
    chloe "Me? A writer? Hmm..."
    chloe "I can't say the thought has never crossed my mind, but..."
    show ep3 sat_bookstore_016 with d
    chloe "What do you think, [name]?"
    menu:
        "Sounds good to me"(True):
            $ ep3_08_bookstore_good_idea = True
            $ points_chloe += 1
            $ player_choice("ep3_08_bookstore_good_idea:true")
            show ep3 sat_bookstore_017 with d
            simon "I think that's a great idea!"
            simon "You already have a huge passion for books, so I imagine you'd make a great writer!"
            show ep3 sat_bookstore_018 with d
            dylan "I agree! You should write a thriller about a Russian spy!" (what_bold=True)
            show ep3 sat_bookstore_019 with d
            simon "Yeah... Or, you know, literally anything else..."
            show ep3 sat_bookstore_020 with d
            chloe "Definitely something else!"
            chloe "But I'll keep your idea in mind, Dylan."
        "Bad idea":
            $ ep3_08_bookstore_bad_ideia = True
            $ player_choice("ep3_08_bookstore_bad_ideia:true")
            show ep3 sat_bookstore_021 with d
            simon "That might not be the best idea."
            simon "Becoming a writer is really difficult, and it doesn't pay well unless you get famous."
            show ep3 sat_bookstore_022 with d
            chloe "You're right. I don't think I'd do very well as a writer."
            show ep3 sat_bookstore_023 with d
            dylan "(Bro...)"
    show ep3 sat_bookstore_024 with d
    dylan "Anyway, whether you decide to become a writer or not, you can always live out your own adventures." (what_bold=True)
    show ep3 sat_bookstore_025 with d
    simon "Mysteries are all around us."
    show ep3 sat_bookstore_026 with d
    chloe "I already know one mystery we can investigate."
    show ep3 sat_bookstore_027 with d
    dylan "That's right! You went to your boss's house the other day, didn't you?" (what_bold=True)
    show ep3 sat_bookstore_028 with d
    simon "No way I'm heading back there!"
    show ep3 sat_bookstore_029 with d
    dylan "Then how about surveilling the place from afar?" (what_bold=True)
    dylan "You wouldn't be opposed to that, would you?" (what_bold=True)
    show ep3 sat_bookstore_030 with d
    simon "I, uh... What?"
    show ep3 sat_bookstore_031 with d
    chloe "Are you talking about doing something like a police stakeout?"
    chloe "I could bring my binoculars and notebook along!"
    show ep3 sat_bookstore_032 with d
    chloe "If we did it under the cover of night, we could use the shadows and be practically invisible."
    chloe "Of course, a black car would be ideal in that case."
    show ep3 sat_bookstore_033 with d
    pause
    show ep3 sat_bookstore_034 with d
    simon "How do you know all of that?"
    show ep3 sat_bookstore_035 with d
    chloe "We could observe her from afar, watch her every move."
    chloe "Maybe throw on some black clothes like burglars and..."
    show ep3 sat_bookstore_036 with d
    dylan "Um... Chloe?" (what_bold=True)
    show ep3 sat_bookstore_037 with d
    chloe "Oh! Looks like I got carried away!"
    show ep3 sat_bookstore_038 with d
    simon "(Seemed like more than getting carried away...)"
    show ep3 sat_bookstore_039 with d
    simon "(... That was beyond normal excitement.)"
    simon "(I thought Chloe, of all people, would be against the idea.)"
    show ep3 sat_bookstore_040 with d
    simon "Isn't that kind of... illegal?"
    show ep3 sat_bookstore_041 with d
    chloe "Not necessarily. In theory, we'd just be hanging out near her house."
    show ep3 sat_bookstore_040 with d
    simon "What are you hoping to find there anyway?"
    show ep3 sat_bookstore_041 with d
    chloe "I don't know..."
    show ep3 sat_bookstore_042 with d
    chloe "But I think I really need this."
    show ep3 sat_bookstore_043 with d
    simon "(I think her excitement has a reason behind it.)"
    simon "(It looks like she really gets into these mysteries.)"
    show ep3 sat_bookstore_044 with d
    simon "Fine. I'm in. But let's just have a quick look around and then get out of there."
    show ep3 sat_bookstore_045 with d
    chloe "Deal!"
    show ep3 sat_bookstore_046 with d
    dylan "I told you hanging out with me would be an adventure." (what_bold=True)
    jump ep3_09_simonroom