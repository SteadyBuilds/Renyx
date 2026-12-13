define episode_4_name = _("Episode 4 - Refresh")
label ep4_01_lunch2:
    $ validate_mods()
    play music little_touch_of_heaven fadein 3 volume 0.55
    scene ep4 lunch_001 with long_fade
    sam "Boy, are you hearing me?"
    show ep4 lunch_002 with d
    sam "Are you with the cleaning staff? They're staying in the back."
    simon "(Shit... I didn't know he was going to be here.)"
    show ep4 lunch_004 with d
    simon "(Maybe I should keep my mouth closed and just...)"
    lily "Sam, who is it?" (what_italic=True)
    show ep4 lunch_005 with d
    simon "..."
    show ep4 lunch_006 with d
    lily "Oh... It's you, [name]."
    show ep4 lunch_007 with d
    sam "[name]? No way!"
    show ep4 lunch_008 with d
    sam "Fred's kid?"
    sam "He's all grown up now!"
    show ep4 lunch_009 with d
    sam "It's been so long since I saw you last."
    sam "You probably don't even remember me."
    show ep4 lunch_010 with d
    sam "Just call me Sam."
    menu:
        "Shake his hand"(True):
            $ ep4_lunch_shake_his_hand = True
            $ player_choice("ep4_lunch_shake_his_hand:true")
            $ points_lily += 1
            show ep4 lunch_011 with d
            simon "(So this is Sam... There's something off about him.)"
            show ep4 lunch_012 with d
            simon "(Why is he acting like this?)"
            simon "(This isn't the Sam I remember.)"
            simon "(Last time we saw each other, he...)"
            simon "(... He...)"
        "Don't shake his hand":
            $ ep4_lunch_dont_shake_his_hand = True
            $ player_choice("ep4_lunch_dont_shake_his_hand:true")
            show ep4 lunch_013 with d
            simon "Sam..."
            show ep4 lunch_014 with d
            sam "Ah, so you do remember me."
            show ep4 lunch_015 with d
            simon "Do I remember you?"
            simon "Of course, I do..."
            simon "I remember that you..."
            simon "... You..."
    stop music fadeout 2
    play sound_2 heartbeat_distant volume 0.5
    show ep4 lunch_016_1 with Dissolve(1)
    sam "[name]?"
    show black as ep4 with Dissolve(1.5)
    play sound body_fall volume 0.5
    pause 1
    lily "[name!u]!"
    pause 4
    lily "[name!u], WAKE UP!"
    pause 0.5
    stop sound_2 fadeout 4
    show ep4 lunch_017 with Dissolve(4)
    lily "[name]?"
    show ep4 lunch_018 with d
    simon "What happened?"
    show ep4 lunch_019 with d
    lily "I don't know..."
    lily "You just showed up at my doorstep, and then you passed out."
    show ep4 lunch_020 with d
    simon "Oh, right. I remember..."
    show ep4 lunch_021 with d
    simon "(I probably imagined the whole thing.)"
    show ep4 lunch_022 with d
    simon "I thought I saw your husband."
    simon "Good thing he's not really here."
    show ep4 lunch_023 with d
    lily "[name]!"
    play music they_already_knew_it fadein 1 volume 0.3
    show ep4 lunch_024 with d
    sam "Wow... I leave the room for a few seconds, and you're already hitting on my wife?"
    show ep4 lunch_025 with d
    simon "Shit."
    show ep4 lunch_026 with d
    sam "Hahaha! You should have seen your face!"
    sam "Relax! I was just kidding."
    show ep4 lunch_027 with d
    sam "My Lily would never fall for the charms of a kid."
    show ep4 lunch_028 with d
    pause
    show ep4 lunch_029 with d
    lily "*Sigh.*"
    show ep4 lunch_030 with d
    lily "Excuse me, you two. I need to get ready."
    show ep4 lunch_031 with d
    sam "Oh, that's right!"
    sam "Hey... Come with me, [name]."
    show ep4 lunch_031_1 with d
    sam "So, you like barbecue?"
    show ep4 lunch_032 with d
    lily "Huh?"
    show ep4 lunch_033 with d
    lily "What's this?"
    show ep4 lunch_034 with fade
    sam "Since you stopped by, you should join us for lunch."
    show ep4 lunch_035 with d
    simon "(I can't believe this is the same Sam I met before.)"
    simon "(Now he's right here in front of me, playing the good husband.)"
    show ep4 lunch_036 with d
    simon "(Since Lily's not around, we'll be able to speak freely.)"
    show ep4 lunch_037 with d
    simon "Sam, I wanted to..."
    show ep4 lunch_038 with d
    sam "Beer?"
    show ep4 lunch_039 with d
    simon "Um, okay."
    show ep4 lunch_040 with d
    sam "They say it's bad luck to drink without a cheers first."
    play sound wineglass volume 0.5
    show ep4 lunch_041 with d
    sam "The last time we saw each other, you weren't even old enough to drink."
    show ep4 lunch_042 with d
    simon "So you do remember."
    show ep4 lunch_043 with d
    sam "Of course I do."
    show ep4 lunch_044 with d
    sam "I'm sorry for the scene you had to witness back then, champ."
    show ep4 lunch_045 with d
    simon "Oh, are you sorry now?"
    show ep4 lunch_046 with d
    sam "I am. It wasn't exactly my proudest moment."
    sam "That definitely wasn't me at my best."
    show ep4 lunch_047 with d
    sam "As for your father... Well, he..."
    show ep4 lunch2_001 with d
    simon "I know you had something to do with what happened to him."
    show ep4 lunch2_002 with d
    sam "Oh yeah?"
    sam "And what do you think you know?"
    show ep4 lunch2_003 with d
    simon "You may know about my accident and may have heard about the amnesia, but I'm starting to remember things."
    show ep4 lunch2_004 with d
    simon "Things like the last time we saw each other."
    simon "I remember what you did."
    show ep4 lunch2_005 with d
    simon "And I know that you, Lily, and Susan did something to my father."
    simon "Then, after whatever you did, he disappeared."
    show ep4 lunch2_006 with d
    sam "Is that so?"
    sam "And who told you all that? Was it my Lily?"
    show ep4 lunch2_007 with d
    simon "No..."
    show ep4 lunch2_008 with medium_fade
    simon "I..." (what_italic=True)
    show ep4 lunch2_009 with d
    simon "... I overheard the two of them talking." (what_italic=True)
    show ep4 lunch2_010 with d
    lily "(My god...)"
    show ep4 lunch2_011 with medium_fade
    sam "Is that so...? You were eavesdropping on them?"
    show ep4 lunch2_012 with d
    simon "Yeah..."
    show ep4 lunch2_013 with d
    simon "But that's not what's important here!"
    show ep4 lunch2_014 with d
    sam "No, no. I think it is important."
    show ep4 lunch2_015 with d
    sam "You seem like a smart guy, champ."
    sam "Kids like you are good at some things, I must admit."
    show ep4 lunch2_016 with d
    sam "This grill right here, for example. I just can't seem to fix it."
    sam "I'm terrible at that kind of stuff."
    show ep4 lunch2_017 with d
    sam "There are several things around this house I've been meaning to fix."
    show ep4 lunch2_018 with d
    simon "Where are you going with this?"
    show ep4 lunch2_019 with d
    sam "The funny thing is..."
    sam "I got home and found that the sink had been fixed."
    sam "My Lily told me that was your work."
    show ep4 lunch2_020 with d
    sam "And now you're telling me you overheard her and Susan talking."
    sam "You seem to have spent a lot of time with my wife while I was out."
    show ep4 lunch2_021 with d
    sam "Hah!"
    show ep4 lunch2_022 with d
    sam "I get it. I really do."
    sam "I was your age once."
    sam "And I also had an eye for older women."
    show ep4 lunch2_023 with d
    sam "But with just one look, I can tell you don't have what they like."
    show ep4 lunch2_024 with d
    sam "You're a nobody."
    show ep4 lunch2_025 with d
    sam "Just like your father."
    play sound slap volume 2
    show ep4 lunch2_026 with hpunch
    simon "What did you just say?"
    show ep4 lunch2_027 with d
    sam "He also had his eye on Lily."
    sam "She's hot. I get it."
    show ep4 lunch2_028 with d
    sam "But she never gave a shit about your father, and she won't give a shit about you either."
    sam "The apple really doesn't fall far from the tree, does it?"
    show ep4 lunch2_029 with d
    simon "You know what, Sam...?"
    menu:
        "I fucked your wife":
            $ ep4_lunch2_i_fucked_your_wife = True
            $ player_choice("ep4_lunch2_i_fucked_your_wife:true")
            $ points_lily -= 1
            show ep4 lunch_065 with d
            simon "I had to come talk to Lily, so I decided to take care of some things you forgot to do..."
            show ep4 lunch_066 with d
            simon "... like fixing your sink and fucking your wife."
            play sound punch_miss 
            show ep4 lunch_067 with hpunch
            sam "YOU SON OF A WHORE!"
            play sound body_fall volume 0.5
            show ep4 lunch_068 with vpunch
            simon "(How do you like that?)"
            show ep4 lunch_069 with d
            simon "(Oh, fuck.)"
            show ep4 lunch_070 with d
            lily "SAM!"
            show ep4 lunch2_030 with d
            lily "Stop it! Both of you!"
            show ep4 lunch2_031 with d
            simon "Lily, I —"
            show ep4 lunch2_032 with d
            lily "Please, [name]."
            lily "Not another word."
            show ep4 lunch2_033 with d
            lily "All of this... was a mistake."
            lily "There was no need for any of it."
            show ep4 lunch2_034 with d
            lily "I think you'd better find another place to stay, [name]."
            lily "It'd be for the best if you moved out as soon as possible."
            show ep4 lunch2_035 with d
            lily "Letting you get so close was a mistake."
            show ep4 lunch2_036 with d
            simon "A mistake?"
            show ep4 lunch2_037 with d
            simon "You're right. You did make a mistake, Lily."
            simon "But that mistake had nothing to do with me."
            show ep4 lunch2_038 with d
            lily "[name]..."
            show ep4 lunch2_039 with d
            lily "I can find another place for you to stay if you —"
            show ep4 lunch2_040 with d
            simon "Don't worry about it."
            show ep4 lunch2_041 with d
            simon "I'll take care of this myself."
            simon "Just like I've always done."
            stop music fadeout 2
            show ep4 lunch2_042 with d
            simon "I'll see myself out."
            show ep4 lunch2_043 with d
            lily "[name]..."
            show black as ep4 with fade
        "It's you she doesn't give a shit about"(True):
            $ ep4_lunch2_its_you_who_is_shit = True
            $ player_choice("ep4_lunch2_its_you_who_is_shit:true")
            $ points_lily += 1
            show ep4 lunch2_044 with d
            simon "At least I'm not blind."
            show ep4 lunch2_045 with d
            simon "You have an amazing wife, but you're losing her because you can't see two feet in front of you."
            show ep4 lunch2_046 with d
            simon "Maybe you're right and I really don't have everything you have."
            simon "But I think it's better to be like that than to be as blind as a bat."
            show ep4 lunch2_047 with d
            sam "You little shit..."
            show ep4 lunch2_048 with d
            sam "Who do you think you're talking to?"
            show ep4 lunch2_049 with d
            lily "Sam!"
            show ep4 lunch2_050 with d
            lily "Let him go right this instant!"
            show ep4 lunch2_051 with d
            sam "What? Are you protecting this pipsqueak now?"
            show ep4 lunch2_052 with d
            lily "He's not wrong, Sam."
            lily "And he said nothing to offend."
            show ep4 lunch2_053 with d
            lily "You, on the other hand, have nothing but harsh words for the boy."
            show ep4 lunch2_054 with d
            lily "He's much more of a man than you'll ever be."
            show ep4 lunch2_055 with d
            sam "Oh yeah?"
            show ep4 lunch2_056 with d
            sam "If he's such a man, then maybe he should be paying his own bills, huh?"
            sam "How about that?"
            show ep4 lunch2_057 with d
            sam "How about you find a place of your own?"
            show ep4 lunch2_058 with d
            simon "What? He can't kick me out!"
            show ep4 lunch2_059 with d
            lily "Actually... Sam bought the building... It's his now."
            show ep4 lunch2_060 with d
            simon "What?"
            show ep4 lunch2_061 with d
            lily "I... I can't help you, [name]."
            show ep4 lunch2_062 with d
            simon "Goddammit!"
            show ep4 lunch2_063 with d
            sam "Fuck off, twerp."
            show ep4 lunch2_064 with d
            lily "I think you'd better go."
            lily "I'll try to think of something."
            show ep4 lunch2_065 with d
            sam "Like hell you will."
            stop music fadeout 2
            show ep4 lunch2_066 with d
            lily "[name]... Just go."
            show ep4 lunch2_067 with d
            simon "Well, shit..."
            show black as ep4 with fade
    play music you_cant_stop_me fadein 4 volume 0.3
    show black as ep4 with None
    show oppaiman_presents with medium_fade
    pause 2
    scene black as ep4 with medium_fade
    show black_screen as ep4 with d
    show ep4 titlecard with None
    $ on_screen_translation(episode_4_name, interact=False)
    pause 4
    $ on_screen_translation(episode_4_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_4_name, interact=False)
    pause 4
    jump ep4_02_phonemom