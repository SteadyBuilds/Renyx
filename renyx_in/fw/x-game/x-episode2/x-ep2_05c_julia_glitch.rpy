label ep2_05c_julia_glitch:
    show ep2 fri_game_simon_thinking with fade
    simon "(There's no way I can win if she keeps playing this well.)"
    simon "(There's that controller glitch I can exploit though.)"
    simon "(It wouldn't be very fair, but at least it'll let me beat her.)"
    simon "(What should I do?)"
    menu:
        "Exploit the glitch in the controller"(True):
            $ ep2_julia_glitch = True
            jump ep2_05_the_game_glitch
        "Play fair":
            $ ep2_julia_glitch = False
            $ ep2_julia_glitch_2 = False
            jump ep2_05_the_game_noglitch
label ep2_05_the_game_glitch:
    show ep2 fri_game_glitch_bugged with d
    julia "This game's all bugged out!"
    show ep2 fri_game_glitch_bugged2 with d
    simon "Old games. You know how they go."
    simon "Your turn to take something off."
    show ep2 fri_game_glitch_youwon with wipeup
    julia "You only won because you took advantage of that bug... but I guess I'll give you one."
    show ep2 fri_game_glitch_dontstare with d
    julia "Don't stare!"
    show ep2 fri_game_glitch_letsgo with wipedown
    julia "All right. Let's do this."
    simon "(I do enjoy small, perky tits like hers.)"
    simon "(I bet I could fit her entire boob in my mouth.)"
    show ep2 fri_game_glitch_boobs with d
    simon "(Nice!)"
    simon "(Damn it. If I get distracted, I'm going to lose again.)"
    simon "(And I really want to see more!)"
    show ep2 fri_game_glitch_letsgo with d
    julia "You won't win this next match!"
    show ep2 fri_game_glitch2_focus with d
    simon "(I can use the controller glitch again, but that feels pretty risky.)"
    simon "(What should I do?)"
    menu:
        "Use the glitch again":
            play sound lost volume 0.5
            $ ep2_julia_glitch_2 = True
            show ep2 fri_game_glitch2_notagain with d
            julia "Oh, no. Not again!"
            show ep2 fri_game_glitch2_wait with d
            julia "Wait a minute..."
            julia "Are you the one making that happen?"
            simon "(Oh, shit!)"
            show ep2 fri_game_glitch2_cheating with None
            julia "YOU'RE CHEATING!"
            show ep2 fri_game_glitch2_onlyway with d
            julia "That's the only way you could beat me."
            julia "But you can't fool me."
            julia "It's time for you to go get us a snack."
            show ep2 fri_game_glitch2_simon_youwin with d
            simon "Okay, you win."
            show ep2 fri_game_glitch2_simon_youwin2 with d
            julia "Not so fast, Twinkle Toes."
            julia "Aren't you forgetting something?"
            stop music fadeout 5
            show ep2 fri_game_glitch2_simon_youwin with d
            simon "What?"
            show ep2 fri_game_glitch2_simon_happynow with d
            simon "All right, all right."
            simon "Happy now?"
            show ep2 fri_game_glitch2_julia_wego with d
            julia "Yep. Now we can go!"
            jump ep2_05_simon_lost
        "Don't use it a second time"(True):
            $ ep2_julia_glitch_2 = False
            show ep2 fri_game_glitch2_focus with d
            simon "(I need to focus.)"
            simon "(I can't keep staring at her.)"
            simon "(Even though she's sitting so close.)"
            simon "(And wearing practically nothing.)"
            show ep2 fri_game_glitch2_shenoticed with None
            simon "(Damn, she noticed!)"
            show ep2 fri_game_glitch2_juia_obvious with d
            julia "Could you at least try not being so obvious about it?!"
            play sound win volume 0.5
            show ep2 fri_game_glitch2_simon_wins with fade
            simon "Oh, I won!"
            show ep2 fri_game_glitch2_julia_guessso with d
            julia "I guess you did."
            julia "All right. Let's go get that snack."
            show ep2 fri_game_glitch2_forgetting with d
            simon "Aren't you forgetting something?"
            show ep2 fri_game_glitch2_julia_almostnaked with medium_dissolve
            julia "What? I'm already practically naked!"
            julia "You want me to take more off?"
            show ep2 fri_game_glitch2_alot with d
            simon "You've still got a lot to lose."
            show ep2 fri_game_glitch2_julia_almostnaked with d
            julia "Okay, but turn around."
            show ep2 fri_game_glitch2_alot with d
            simon "That wasn't part of the deal."
            show ep2 fri_game_glitch2_julia_almostnaked with d
            julia "Just do it!"
            show ep2 fri_game_glitch2_fine with medium_dissolve
            simon "Fine."
            menu:
                "Sneak a peek"(True):
                    show ep2 fri_game_glitch2_service with d
                    pause
                "Don't look":
                    pass
            show ep2 fri_game_glitch2_julia_looknow with medium_dissolve
            julia "You can look now."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "(Whoa...)"
            show ep2 fri_game_glitch2_julia_looknow with d
            julia "Happy now?"
            julia "Lend me your shirt. I can't go out there like this."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "That wasn't part of the deal either."
            show ep2 fri_game_glitch2_julia_looknow with d
            julia "Yes, but I'm a lady. I can't go outside looking like this."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "Okay, fine!"
            stop music fadeout 10
            show ep2 fri_game_glitch2_julia_shallwe with d:
                yalign 1.0
                ease 8 yalign 0.0
            simon "Wow!"
            show ep2 fri_game_glitch2_julia_huge with d
            julia "It's huge on me! Yet quite comfortable."
            julia "Shall we?"
            $ points_julia += 1
            play music the_south fadein 3 volume 0.15
            jump ep2_05_simon_wins
    return
label ep2_05_the_game_noglitch:
    simon "(I can do this!)"
    play sound lost volume 0.5
    show ep2 fri_game_julia_wins with d
    simon "How'd you beat me?!"
    show ep2 fri_game_julia_badass with d
    julia "Years of training."
    julia "You weren't half bad, but I remain undefeated."
    julia "Time to take something off!"
    simon "Fine! Let's get this over with."
    jump ep2_05_simon_lost