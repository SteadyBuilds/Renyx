label ep1_20_alyssa_streets:
    show ep1 tue_street_simonout with long_fade
    simon "Wow, it's getting pretty late."
    show ep1 tue_street_simonbike with d
    simon "I should head home. This has been a weird day."
    show ep1 tue_street_simonhuh with d
    simon "Huh?"
    play music alyssa volume 0.15
    show ep1 anim_alyssarun with d
    simon "Alyssa?"
    pause
    show ep1 tue_street_alyssa_sawme with d
    simon "I think she saw me."
    menu:
        "Wave"(True):
            show ep1 tue_street_simon_wave with d
            pause
        "Do nothing":
            pass
    show ep1 tue_street_alyssa_hi with fade
    alyssa "Oh, hey! [name], right?"
    simon "Yup. "
    show ep1 tue_street_alyssa_question with d
    alyssa "Do you live around here?"
    simon "Nope. I was just making a delivery for my boss."
    show ep1 tue_street_alyssa_wow with d
    alyssa "Wow. First days on your own, and you already have a job?"
    alyssa "That's impressive!"
    simon "How about you? You live around here?"
    show ep1 tue_street_alyssa_goinghome with d
    alyssa "Actually, I was just heading home. I live that way."
    simon "So do I. We can walk back together."
    simon "So, no dance lessons tonight?"
    alyssa "Nope. They're the day after tomorrow."
    show ep1 tue_street_alyssa_question with d
    if chose('ep1_joindance'):
        alyssa "You're still coming, right?"
        simon "Yep. Wouldn't miss it."
    else:
        alyssa "Speaking of which, have you decide if you're coming or not?"
        show ep1 tue_street_simon_thinks with d
        simon "I haven't given it much thought yet."
        simon "Can I get back to you later?"
        show ep1 tue_street_alyssa_sure with d
        alyssa "Sure."
    show ep1 tue_street_alyssa_number with fade
    alyssa "Give me your number. I'll text you later to remind you."
    alyssa "You're not getting off the hook that easily, [name]."
    show ep1 tue_street_alyssa_question2 with d
    alyssa "Hey, can I ask you something?"
    simon "Sure."
    alyssa "Why did you move to this town?"
    show ep1 tue_street_alyssa_imean with d
    alyssa "I mean, you told me it was for college."
    alyssa "But people usually want to leave this town, not come here."
    show ep1 tue_street_simon_city with d
    simon "Is there something wrong with this place?"
    show ep1 tue_street_alyssa_city with d
    alyssa "I wouldn't say there's anything particularly wrong about it..."
    alyssa "The weather is nice, and there's the beach, which is all right..."
    show ep1 tue_street_alyssa_silent with d
    simon "But?"
    alyssa "But... that's it."
    alyssa "There isn't a whole lot more to do here, you know?"
    show ep1 tue_street_alyssa_question2 with d
    alyssa "What was it like in your old town?"
    show ep1 tue_street_simon_guess with d
    simon "It was fine, I guess."
    simon "I mean that as an actual guess too because I don't remember all that much."
    show ep1 tue_street_alyssa_what with d
    alyssa "What do you mean?"
    show ep1 tue_street_simon_accident with d
    simon "Well, about a year ago something happened, and I spent a lot of time in the hospital."
    simon "And now my memory's kinda fuzzy."
    show ep1 tue_street_alyssa_poorthing with d
    alyssa "Oh, you poor thing!"
    alyssa "So, you don't remember anything from before?"
    show ep1 tue_street_simon_remember with d
    simon "I remember some things."
    simon "People, emotions, places."
    simon "But they're all just flashes."
    show ep1 tue_street_simon_parents with d
    simon "My mother helped a lot."
    stop music fadeout 4
    simon "At first, I didn't remember her at all."
    simon "But the more time I spent with her, the more I remembered."
    show ep1 tue_street_alysa_tough with d
    alyssa "That must have been so tough."
    alyssa "Come here."
    show ep1 tue_street_alyssa_hug with long_dissolve
    play music light_storm volume 0.15
    queue music light_song
    pause
    alyssa "You can always make new memories at least."
    show ep1 tue_street_alyssa_whathappened with d
    alyssa "But what happened to you? If you don't mind my asking..."
    show ep1 tue_street_alyssa_silent2 with d
    simon "Promise you won't laugh?"
    show ep1 tue_street_alyssa_serious with d
    alyssa "Why would I laugh? It sounds deadly serious."
    show ep1 tue_street_alyssa_silent2 with d
    simon "I was struck by lightning."
    show ep1 tue_street_alyssa_lightning with d
    alyssa "Are you serious? I've never met anyone who could say that happened to them."
    show ep1 tue_street_alyssa_silent2 with d
    simon "It's not really something that happens on a day-to-day basis."
    show ep1 tue_street_alyssa_serious with d
    alyssa "You are being serious though, right?"
    show ep1 tue_street_alyssa_silent2 with d
    simon "Of course I am."
    show ep1 tue_street_simon_scars with d
    simon "I've even got the scars to prove it."
    alyssa "Oh, really?!"
    menu:
        "Take shirt off"(True):
            show ep1 tue_street_simon_shirtoff with d
            simon "Check them out."
            show ep1 tue_street_alyssa_omg with d
            alyssa "Oh my god!"
            alyssa "You didn't have to do that! Haha!"
            alyssa "I believe you."
            show ep1 tue_street_simon_shirton with d
            simon "Right. Now you do!"
            alyssa "Hahaha!"
            $ ep1_shirt_off_alyssa = True
            $ player_choice("ep1_shirt_off_alyssa:true")
        "Don't take it off":
            $ player_choice("ep1_shirt_off_alyssa:false")
    show ep1 tue_street_alyssa_battlescars with d
    alyssa "Battle scars. I like that."
    show ep1 tue_street_simon_twothings with d
    simon "Hey. That's two embarrassing things you know about me now!"
    simon "We need to even the score."
    show ep1 tue_street_alyssa_wasnt with d
    alyssa "What?! That's not embarrassing!"
    alyssa "It was quite personal though."
    show ep1 tue_street_alyssa_seedance with d
    alyssa "Come see me dance. That should make things fair."
    simon "I will. That's a promise."
    show ep1 tue_street_alyssa_really with d
    alyssa "Really?"
    simon "Really!"
    show ep1 tue_street_alyssa_seeyou with d
    alyssa "Great! I'll see you soon then."
    show ep1 tue_street_alyssa_me with d
    alyssa "So, uh, this is my place."
    show ep1 tue_street_simon_good with d
    simon "P.S. It's got to be good to even the score!"
    alyssa "What's got to be good?"
    simon "The dance."
    stop music fadeout 4
    show ep1 tue_street_alyssa_nopromise with d
    alyssa "I'm not making any promises!"
    menu:
        "Check Alyssa out"(True):
            show ep1 tue_street_alyssa_ass with d
            pause
        "Don't check her out":
            pass
    show ep1 tue_street_simon_goodday with medium_fade
    simon "(Today was a good day.)"
    call ask_for_purcharse from _call_ask_for_purcharse
    call ask_for_review from _call_ask_for_review_1
    scene ep1 tue_simonhome_night with long_dissolve
    pause
    jump ep1_21_wakeup_sue