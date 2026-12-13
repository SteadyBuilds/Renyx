label ep2_05_ending:
    show ep2 fri_game_ending_goodmovie with long_fade
    julia "This movie is so good!"
    show ep2 fri_game_ending_verygood with d
    simon "Yep, so good..."
    simon "(She's so pretty.)"
    show ep2 fri_game_ending_doingthis with medium_dissolve
    julia "Hmm?"
    menu:
        "Kiss her"(True):
            $ ep2_julia_kiss = True
            $ player_choice("ep2_julia_kiss:true")
            $ points_julia += 1
            play music like_seasons_change fadein 4 volume 0.17
            show ep2 fri_game_ending_outfit with long_dissolve
            simon "I think I prefer this look to your work uniform."
            show ep2 fri_game_ending_doingit with long_dissolve
            julia "(Ahh... He actually did it!)"
            julia "(I wonder if I'm doing this right.)"
            julia "(I just hope he likes it.)"
            show ep2 fri_game_ending_julia_bitelips with d
            julia "(He's so gentle...)"
            julia "(He picked the absolute perfect time to kiss me!)"
            show ep2 fri_game_ending_rightway with d
            julia "(I can barely control myself.)"
            julia "(My body's moving on its own!)"
            show ep2 fri_game_ending_toofast with d
            julia "(I don't want this to go too fast, but...)"
            julia "I hope you're okay with this."
            show ep2 fri_game_ending_simon_good with d
            simon "I'm good with it if you are."
            show ep2 fri_game_ending_gentleman with d
            julia "(What a gentleman!)"
            julia "(Now that I have your permission...)"
            show ep2 fri_game_ending_happening with medium_dissolve
            julia "Ah..."
            julia "(I can't believe this is really happening...)"
            julia "[name]..."
            show ep2 fri_game_ending_barelytalk with d
            julia "(I can barely get the words out!)"
            show ep2 fri_game_ending_simoni with d
            julia "[name], I..."
            julia "(I'm getting so wet!)"
            julia "(I can't just blurt that out though!)"
            show ep2 fri_game_ending_whatswrong with d
            simon "What's wrong?"
            show ep2 fri_game_ending_canthelp with d
            simon "(I can't help myself...)"
            simon "(My dick's throbbing!)"
            julia "(What is this feeling?)"
            show ep2 fri_game_ending_notice with d
            julia "(Will he notice how wet I am?)"
            show ep2 fri_game_ending_comingatme with d
            simon "(Wow, she's coming at me with everything she's got!)"
            julia "(His kisses make me feel so good...)"
            julia "(But I'm not sure what I'm even doing.)"
            show ep2 fri_game_ending_insideme with medium_dissolve
            julia "(What's this heat I've got raging inside me?)"
            julia "(I've never gone this far with a guy before.)"
            julia "(It feels like I'm going to explode.)"
            show ep2 fri_game_ending_explode with long_dissolve
            julia "(But it's an explosion I so want to happen!)"
            simon "(She's panting. Has she never had sex with a guy before?)"
            show ep2 fri_game_ending_allover with long_dissolve
            julia "(I want to feel his hands all over my body!)"
            show ep2 fri_game_ending_handling with medium_dissolve
            simon "(She seems nervous, but if that's true, she sure is handling the situation well!)"
            show ep2 fri_game_ending_ahand with medium_dissolve
            simon "(Let me give her a hand.)"
            show ep2 fri_game_ending_toofar with d
            julia "Aahhh..."
            simon "(Am I taking things too far?)"
            show ep2 fri_game_ending_touched with d
            julia "(Mmmm... No one's ever touched me like this before!)"
            show ep2 fri_game_ending_softlips with long_dissolve
            julia "(His lips are so soft...)"
            julia "(I wonder what they'd feel like on my nipples.)"
            show ep2 fri_game_ending_experience with long_dissolve
            simon "(She's a great kisser for someone with seemingly so little experience.)"
            julia "(Am I going too far?)"
            simon "(Does she want me to go further?)"
            show ep2 fri_game_ending_simon2 with d
            julia "[name], I..."
            stop music
            play sound phone_vibrate2 volume 0.1
            show ep2 fri_game_ending_allright with None
            "*Bzzzzt.*"
            simon "What's wrong?"
            show ep2 fri_game_ending_mymom with d
            julia "It's my mom!"
            show ep2 fri_game_ending_behome with long_dissolve
            julia "My god, she's so controlling!"
            show ep2 fri_game_ending_runhome with long_dissolve
            julia "I have to go home."
            menu:
                "Ask her to stay"(True):
                    play music midsummer_waltz volume 0.15 
                    show ep2 fri_game_ending_longer with d
                    simon "Why don't you stay a little longer?"
                    show ep2 fri_game_ending_could with d
                    julia "I so wish I could!"
                    show ep2 fri_game_ending_icant with long_dissolve
                    julia "But I can't..."
                    show ep2 fri_game_ending_imglad with d
                    julia "I'm glad to hear you say that though."
                    show ep2 fri_game_ending_holdback with long_dissolve
                    julia "(I just barely peeled myself away from him!)"
                    julia "(I really wanted to stay!)"
                    show ep2 fri_game_ending_yousure with d
                    simon "Are you sure?"
                    simon "Is there anything I could do to change your mind?"
                    show ep2 fri_game_ending_noneed with d
                    julia "You don't need to do anything."
                    julia "But if you want to see me again and spend more time together..."
                    show ep2 fri_game_ending_letgo with medium_dissolve
                    julia "You have to let me go."
                    julia "I mean, she can't ground me or anything."
                    julia "But I really don't want to listen to another one of her speeches about some guy knocking me up."
                    play sound dress volume 0.5
                    show ep2 fri_game_ending_soclose with long_dissolve
                    simon "(Damn!)"
                    show ep2 fri_game_ending_moretime with long_dissolve
                    julia "But I'll definitely be back, and we'll have longer next time."
                    stop music fadeout 6
                    show ep2 fri_game_ending_begreat with wiperight
                    simon "That would be great!"
                    julia "See you, [name]!"
                    $ points_julia += 1
                "Let her go":
                    show ep2 fri_game_ending_shame with long_dissolve
                    simon "It's a shame you have to go."
                    play sound dress volume 0.5
                    show ep2 fri_game_ending_behave with long_dissolve
                    julia "If you behave, I might be able to come back another day."
                    stop music fadeout 3
                    show ep2 fri_game_ending_begreat with wipeleft
                    julia "See you, [name]!"
                    simon "See you, Julia!"
        "Don't kiss her":
            $ ep2_julia_kiss = False
            $ player_choice("ep2_julia_kiss:false")
            $ points_julia -= 1
            show ep2 fri_game_ending_badidea with d
            simon "(Right...)"
            simon "(That's not a great idea.)"
            show ep2 fri_game_ending_focus with d
            simon "(Better to just focus on the movie.)"
            show ep2 fri_game_ending_didntgo with long_dissolve
            julia "That didn't go how I expected."
            show ep2 fri_game_ending_themovie with d
            simon "You mean the movie?"
            play sound dress2 volume 0.5
            show ep2 fri_game_ending_yesmovie with long_dissolve
            julia "Sure, the movie..."
            julia "It's getting late. I'd better be going."
            play sound dress volume 0.5
            show ep2 fri_game_ending_youok with long_dissolve
            simon "Is everything all right?"
            show ep2 fri_game_ending_worry with d
            julia "Yeah, everything's fine!"
            julia "I had a great time."
            show ep2 fri_game_ending_seeyou with long_dissolve
            julia "See you, [name]!"
            simon "See you!"
    jump ep2_06_night_job