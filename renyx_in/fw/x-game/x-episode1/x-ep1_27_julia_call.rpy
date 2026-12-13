label ep1_27_julia_call:
    show ep1 wed_simonhome_aft_phone_ringing with d
    play sound phone_vibrating volume 0.3
    phone "*Bzzzzt.*"
    stop sound fadeout 0.5
    show ep1 wed_simonhome_aft_phone_hello with d
    simon "Hel —"
    show ep1 wed_juliaroom_julia_happy_talks with d
    play music grateful volume 0.35
    julia "Heeeyy, Twinkle Toes!"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Hi, Julia."
    simon "What's up?"
    show ep1 wed_juliaroom_julia_confident_talks with d
    julia "I'm calling to tell you I've been practicing. A lot!"
    if not chose('ep1_win_arcade'):
        julia "You tricked me, so I don't know how good you really are."
        julia "But I'm gonna beat you fair and square next time!"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "All right. Maybe I'll do some practicing myself!"
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "That's what I like to hear."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "So, when are we going to have our rematch?"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Well, I'm at the mall every Monday."
    julia "But we might be able to meet up before that."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "I mean, my boss works at the mall, so I'll probably be around there quite a bit."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "Cool. I'll hit you up next time I'm there then."
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "By the way, thanks for playing with me the other day."
    julia "Usually, people think that game is lame."
    julia "And my coworkers have no time to hang out."
    show ep1 wed_simonhome_phone_schoolgirl with d
    simon "(Yeah. Julia seems way too busy.)"
    simon "(I almost forgot about that.)"
    simon "(Should I really be taking so much of her time like this?)"
    menu:
        "Sure {#ep1_27_julia_call}"(True):
            show ep1 wed_simonhome_phone_answer with d
            simon "(I mean, what's the big deal, right?)"
            simon "(She seems to enjoy my company.)"
            $ ep1_hangout_julia = True
            $ player_choice("ep1_hangout_julia:true")
            $ points_julia += 1
        "No {#ep1_27_julia_call}":
            $ player_choice("ep1_hangout_julia:false")
            show ep1 wed_simonhome_phone_answer with d
            simon "(Hmm, maybe not.)"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "[name]?"
    julia "[name], are you there?"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Yeah, sorry. I'm here."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "You went silent on me there."
    show ep1 wed_simonhome_phone_checks with d
    play sound smartphone_notification volume 0.5
    simon "Huh?"
    simon "(Oh, shit. Lily's calling!)"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Hey, there's something else I've been meaning to talk to you about..."
    show ep1 wed_juliaroom_julia_reg_silent with d
    simon "Sorry, someone else is calling. What were you saying?"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "It's cool. Never mind."
    show ep1 wed_juliaroom_julia_reg_silent with d
    simon "No, it sounded important."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "We'll talk when I see you next time."
    julia "Don't worry about it."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "All right."
    show ep1 wed_juliaroom_julia_happy_talks with d
    stop music fadeout 4
    julia "Talk to you later."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "See you."
    jump ep1_28_lily_sink