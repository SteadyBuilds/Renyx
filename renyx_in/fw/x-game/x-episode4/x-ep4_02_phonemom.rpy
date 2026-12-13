label ep4_02_phonemom:
    play music making_sense fadeout 5 fadein 5.0 volume 0.3
    show ep4 phonemom_001 with long_fade
    simon "(Well, that was pointless.)"
    simon "(I'll have to move out soon.)"
    show ep4 phonemom_002 with d
    simon "(My plans have gone straight down the shitter.)"
    simon "(Maybe I should have listened to mom.)"
    show ep4 phonemom_003 with d
    simon "(Mom!)"
    show ep4 phonemom_004 with d
    simon "(It's a desperate move, but she might be my last chance.)"
    play sound cell_phone_ring volume 0.5
    show ep4 phonemom_005 with d
    simon "(She always changes the subject whenever I talk about dad though.)"
    stop sound fadeout 0.5
    show ep4 phonemom_006 with d
    mother "[name]? Is that you?" (what_italic=True)
    simon "Hi, mom."
    mother "[name]!" (what_italic=True)
    mother "To what do I owe the honor of my son calling me?" (what_italic=True)
    mother "Is everything all right?" (what_italic=True)
    show ep4 phonemom_007 with d
    mother "Are you feeling sick?" (what_italic=True)
    mother "Have you been eating well?" (what_italic=True)
    show ep4 phonemom_008 with d
    simon "I'm fine, mom. How about you?"
    show ep4 phonemom_009 with d
    mother "I'm great!" (what_italic=True)
    mother "Your aunt took the kids on vacation, so I'm finally getting a chance to breathe." (what_italic=True)
    show ep4 phonemom_010 with d
    simon "Mom, they're almost my age."
    simon "You can't really call them children anymore."
    show ep4 phonemom_011 with d
    mother "Of course they're still children!" (what_italic=True)
    mother "You are too." (what_italic=True)
    mother "Don't think that just because you're going to college you're not my child anymore." (what_italic=True)
    show ep4 phonemom_012 with d
    mother "Speaking of which, tomorrow's the big day, right?" (what_italic=True)
    mother "Are you excited?" (what_italic=True)
    menu:
        "Yes, but..."(True):
            $ ep4_phonemom_yes_but = True
            $ player_choice("ep4_phonemom_yes_but:true")
            show ep4 phonemom_013 with d
            simon "Yeah, I'm excited, but..."
            show ep4 phonemom_014 with d
            mother "... But you've got another reason for calling, huh?" (what_italic=True)
            mother "Mothers always know." (what_italic=True)
            show ep4 phonemom_015 with d
            mother "You know, I worried a lot when you said you wanted to move to Minerva Bay."
            mother "But you studied so hard and got into college."
            show ep4 phonemom_016 with d
            mother "And after your accident... I just couldn't say no."
            show ep4 phonemom_017 with d
            simon "(This hasn't been easy for her either...)" (what_italic=True)
            simon "Mom... we need to talk about dad." (what_italic=True)
            show ep4 phonemom_018 with d
            mother "Oh, is that what this is all about?"
            mother "I thought it was going to be girl trouble!"
            mother "Or boy trouble. I don't judge."
            show ep4 phonemom_019 with d
            mother "You know, Susan called. She said her niece is single..."
            mother "I think she's about your age."
            show ep4 phonemom_020 with d
            simon "Mom." (what_italic=True)
            show ep4 phonemom_021 with d
            simon "This is serious." (what_italic=True)
        "Honestly, no":
            $ ep4_phonemom_no = True
            $ player_choice("ep4_phonemom_no:true")
            show ep4 phonemom_022 with d
            simon "Honestly, no. I think I've had enough of this city and the people in it."
            show ep4 phonemom_023 with d
            mother "Why, [name]? You shouldn't be like that."
            mother "You've only been there a few days."
            show ep4 phonemom_024 with d
            simon "You know why I came here." (what_italic=True)
    show ep4 phonemom_025 with d
    mother "I figured you'd let that go." (what_italic=True)
    mother "I thought that obsession of yours might be long gone." (what_italic=True)
    show ep4 phonemom_026 with d
    mother "But deep down, I knew you wouldn't stop."
    mother "I saw you found the documents I hid."
    show ep4 phonemom_027 with d
    mother "So I've been waiting for the moment when you'd come face-to-face with the same answers I did."
    mother "But I wanted to spare you from the pain!"
    show ep4 phonemom_028 with d
    mother "He's gone, son!"
    show ep4 phonemom_029 with d
    mother "The reason I never told you anything is because there's nothing to find out!" (what_italic=True)
    mother "I lost almost everything in my search for your father." (what_italic=True)
    show ep4 phonemom_027 with d
    mother "I lost the house and used up all of our savings on investigators and lawyers."
    mother "I almost lost you to the state even with how much I was neglecting you."
    show ep4 phonemom_030 with d
    mother "To see you following the same path... it breaks my heart."
    simon "Mom." (what_italic=True)
    show ep4 phonemom_031 with d
    mother "What is it, [name]?"
    show ep4 phonemom_032 with d
    simon "I think it's time for me to come home."
    show ep4 phonemom_033 with d
    mother "Thank god for that, son." (what_italic=True)
    simon "See you soon, mom."
    show ep4 phonemom_034 with d
    simon "(Three days. I have three days to get ready.)"
    show ep4 phonemom_035 with d
    simon "(Better start soon while I still have a roof over my head.)"
    jump ep4_03_juliaphone