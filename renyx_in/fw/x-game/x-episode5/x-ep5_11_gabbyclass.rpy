label ep5_11_gabbyclass:
    play music passionate_choices fadein 5 volume 0.4
    play sound door volume 0.7
    show ep5 gabbyclass_001 with wipeleft
    simon "Here."
    simon "Let me get that for you."
    show ep5 gabbyclass_002 with d
    gabby "Thanks."
    show ep5 gabbyclass_003 with d
    simon "You're welcome."
    show ep5 gabbyclass_004 with d
    simon "So..."
    show ep5 gabbyclass_005 with d
    simon "This job with Angela, what is it really?"
    play sound office_chair volume 0.7
    show ep5 gabbyclass_006 with d
    gabby "Well, it's just like she said..."
    show ep5 gabbyclass_007 with d
    gabby "We talk."
    gabby "You can vent to me."
    gabby "Talk about what's bothering you."
    gabby "Or anything else you'd like to talk about."
    show ep5 gabbyclass_008 with d
    gabby "Then when you're done talking, I'll see what I can do to help relieve some of that built-up tension."
    show ep5 gabbyclass_009 with d
    simon "What's bothering me..."
    show ep5 gabbyclass_010 with d
    simon "(Sam... The photo... The charity ball... My father...)"
    show ep5 gabbyclass_011 with d
    simon "I..."
    show ep5 gabbyclass_012 with d
    male_professor "Ethics."
    show ep5 gabbyclass_013 with d
    simon "Hmm?"
    show ep5 gabbyclass_014 with d
    male_professor "Or the art of overthinking whether or not we should carry out an action."
    show ep5 gabbyclass_015 with d
    male_professor "Please open your books to page thirty-four."
    show ep5 gabbyclass_016 with d
    simon "We can talk later."
    show ep5 gabbyclass_017 with d
    gabby "Uh, check this out."
    show ep5 gabbyclass_018 with d
    simon "What? Is he just going to sit there?"
    show ep5 gabbyclass_019 with d
    gabby "As far as I've heard, yes."
    show ep5 gabbyclass_020 with d
    gabby "That's why this class is perfect for having a chat."
    show ep5 gabbyclass_021 with d
    gabby "Have a look around..."
    show ep5 gabbyclass_022 with d
    simon "There's almost no one here."
    gabby "And those who are here are sleeping."
    show ep5 gabbyclass_023 with d
    gabby "So, what's going on in your life?"
    menu:
        "Talk to Gabby"(True):
            $ ep5_gabbyclass_talk_to_gabby = True
            $ player_choice("ep5_gabbyclass_talk_to_gabby:true")
            show ep5 gabbyclass_024 with d
            simon "Well, I'm glad we're sitting because I've got a lot going on."
            show ep5 gabbyclass_025 with d
            gabby "I'm all ears."
            show ep5 gabbyclass_026 with d
            simon "Let's start from the beginning..."
            show ep5 gabbyclass_027 with long_fade
            gabby "Wow... You really do have a lot going on."
            show ep5 gabbyclass_028 with d
            gabby "So you have to go to that ball and look for your father."
            show ep5 gabbyclass_029 with d
            simon "Yep."
            show ep5 gabbyclass_030 with d
            gabby "That's a lot of pressure you've put on yourself."
            show ep5 gabbyclass_031 with d
            gabby "Well, now that we've relieved you of some of that mental weight, maybe you'd like to release a bit more..."
            show ep5 gabbyclass_032 with d
            gabby "... physically."
            show ep5 gabbyclass_033 with d
            gabby "Are you ready for part two of our conversation?"
            show ep5 gabbyclass_034 with d
            simon "What are you planning on doing?"
            show ep5 gabbyclass_035 with d
            gabby "Look around."
            gabby "They're all leaving."
            show ep5 gabbyclass_036 with d
            gabby "Soon the professor will be out of here too."
            show ep5 gabbyclass_037 with d
            gabby "Then the room will be ours."
            gabby "You ready?"
            menu:
                "I'm ready"(True):
                    $ ep5_gabbyclass_ready = True
                    $ player_choice("ep5_gabbyclass_ready:true")
                    show ep5 gabbyclass_038 with d
                    simon "Ready."
                    stop music fadeout 3
                    show ep5 gabbyclass_039 with d
                    gabby "Good answer."
                    jump ep5_12_gabbysex
                "Not now":
                    $ ep5_gabbyclass_not_now = True
                    $ player_choice("ep5_gabbyclass_not_now:true")
                    show ep5 gabbyclass_040 with d
                    simon "We'd better not."
                    simon "It seems too risky to me."
                    show ep5 gabbyclass_041 with d
                    gabby "I understand."
                    play sound office_chair_1 volume 0.7
                    show ep5 gabbyclass_042 with d
                    gabby "I'll tell Angela that I'm at least a skilled enough listener."
                    show ep5 gabbyclass_043 with d
                    gabby "She'll be happy to hear that."
                    show ep5 gabbyclass_044 with d
                    gabby "See you around, [name]."
                    jump ep5_13_universityend
        "Don't talk to her":
            $ ep5_gabbyclass_dont_vent = True
            $ player_choice("ep5_gabbyclass_dont_vent:true")
            show ep5 gabbyclass_045 with d
            simon "I'm not in the mood to talk right now."
            show ep5 gabbyclass_046 with d
            gabby "Well..."
            gabby "Saying so is also a form of venting."
            show ep5 gabbyclass_047 with d
            gabby "But I respect your choice."
            play sound office_chair_1 volume 0.7
            show ep5 gabbyclass_042 with d
            gabby "Let's talk another time."
            show ep5 gabbyclass_048 with d
            simon "Are you just leaving like that?"
            show ep5 gabbyclass_049 with d
            gabby "Class is over."
            show ep5 gabbyclass_050 with d
            simon "Oh..."
            jump ep5_13_universityend