label ep1_08_mall_games:
    hide screen cellphone
    stop music fadeout 4
    play sound door_shop_bell
    show ep1 mon_arcade_arcade_entrance with fade
    simon "(Whoa. This place looks nice!)"
    simon "I wonder if they have Dance Dance Supreme here."
    show ep1 mon_arcade_julia_shows with hpunch
    j "Did you just say DANCE DANCE SUPREME?!"
    show ep1 mon_arcade_simon_jumps with d
    simon "(Holy shit! That girl just popped out of nowhere!)"
    j "HAHAHA!"
    play music red_light_boogie volume 0.15
    show ep1 mon_arcade_julia_ent_talks_laugh with d
    j "Pretty jumpy there, aren't ya?"
    show ep1 mon_arcade_julia_ent_silent_reg with d
    simon "Wh-who are you?!"
    simon "(She almost gave me a heart attack!)"
    show ep1 mon_arcade_julia_ent_silent_checkedout with d
    simon "(She is kind of pretty though.)"
    show ep1 mon_arcade_simon_ent_talks_sorry with d
    simon "Sorry, it's just that I'm new here, so I wasn't expecting anyone to talk to me..."
    show ep1 mon_arcade_julia_ent_talks_reg with d
    j "I heard you mention Dance Dance Supreme..."
    j "... So I couldn't miss the opportunity to find a worthy opponent!"
    show ep1 mon_arcade_julia_ent_talks_smiles with d
    julia "Name's Julia by the way."
    show ep1 mon_arcade_julia_ent_talks_teasing with d
    julia "Remember it when I wipe the floor with your ass in a 1v1 match."
    show ep1 mon_arcade_julia_ent_silent_reg with d
    simon "(What...?)"
    show ep1 mon_arcade_julia_ent_talks_reg with d
    julia "I'm the best Dance Dance Supreme player this world has ever seen!"
    show ep1 mon_arcade_julia_ent_talks_points with d
    julia "See those losers over there? They thought they could beat me."
    julia "Then I showed them what's what."
    show ep1 mon_arcade_kids with d
    simon "(Those three guys over there...?)"
    show ep1 mon_arcade_kids2 with d
    simon "(... They look like their souls have been ripped from their bodies.)"
    show ep1 mon_arcade_kids3 with d
    simon "(The joys of life seem unknown to them.)"
    show ep1 mon_arcade_kids4 with d
    simon "(Their gazes are lifeless and lost.)"
    show ep1 mon_arcade_kids with d
    simon "(Is she THAT good?)"
    show ep1 mon_arcade_julia_ent_talks_teasing with d
    stop music fadeout 2
    julia "Oh? Are you gonna chicken out?"
    show ep1 mon_arcade_simonmind_1 with fade
    play music free_will_possession volume 0.4
    simon "Silly, silly Julia..."
    simon "So confident."
    simon "I may not remember much from before my accident..."
    show ep1 mon_arcade_simonmind_hospital with d
    simon "But as soon as I got back from the hospital, I felt the urge to play."
    show ep1 mon_arcade_simonmind_2 with d
    simon "Oh, the hours I've spent on this game..."
    simon "The skills I've learned..."
    show ep1 mon_arcade_simonmind_3 with hpunch
    simon "When it comes to Dance Dance Supreme..."
    show ep1 mon_arcade_simonmind_4 with vpunch
    simon "I AM A GOD!"
    stop music
    show ep1 mon_arcade_simon_ent_talks_confident with None
    simon "Sure, let's play."
    play music slime_time volume 0.15
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "I'll enter our names into the machine. What's your name?"
    simon "I'm [name]."
    julia "[name]... Done!"
    show ep1 mon_arcade_julia_play_talks_teasing with d
    julia "Not like your name is going to show up when I'm done with you anyway."
    julia "Hahahaha!"
    show ep1 mon_arcade_julia_play_talks_curious with d
    julia "Interesting... Not even a blink in response."
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "You know what? We should make this more interesting..."
    show ep1 mon_arcade_julia_play_silent_reg with d
    simon "How so?"
    show ep1 mon_arcade_julia_play_talks_happy with d
    julia "A prize for the winner of course!"
    show ep1 mon_arcade_julia_play_talks_sexy with d
    julia "If you win, I'll give you something you won't want to miss out on."
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "But that's not gonna happen."
    julia "And when I win, I get to pick my prize."
    julia "How's that?"
    show ep1 mon_arcade_julia_play_silent_reg with d
    simon "You've got yourself a deal."
    show ep1 mon_arcade_simon_play_silent_thinking with d
    simon "(She seems pretty confident, but I am VERY GOOD at this game...)"
    "(How should I play?)"
    menu:
        "Fair game"(True):
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "Show me what you're made of!"
            jump ep1_08_mall_games_fair
        "Crush her":
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "You're going to regret betting against me!"
            jump ep1_08_mall_games_crush
        "Maybe I should just let her win":
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "Let's see how this goes!"
            jump ep1_08_mall_games_lose
    return
    label ep1_08_mall_games_fair:
        show ep1 mon_arcade_both_play_talking with wipeup
        play sound game_sfx_1 volume 0.5
        simon "Whoa, you're pretty good!"
        pause 0.5
        play sound game_sfx_2 volume 0.5
        julia "You're not half bad yourself!"
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        simon "Here comes the tough part..."
        pause 0.5
        play sound game_sfx_error volume 3
        julia "Ugh... No way!"
        show ep1 mon_arcade_both_play_simonwins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "[name!u] WINS!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "I'll admit, I didn't think you'd be that good."
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "You move like the wind, Twinkle Toes."
        julia "But you're just lucky I was out of practice."
        show ep1 mon_arcade_simon_play_silent_thinking2 with d
        simon "(Huh? Didn't she say she just played against those other guys?)"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Well, I should get going..."
        show ep1 mon_arcade_simon_play_talks_prize with d
        simon "Wait. What about my prize?"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Oh, I haven't forgotten."
        show ep1 mon_arcade_julia_play_talks_service with d
        julia "I've got something wet and velvety just for you."
        julia "How's that sound?"
        show ep1 mon_arcade_simon_play_silent_surprised with d
        simon "*Gulp.*"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Be right back."
        show ep1 mon_arcade_simon_play_silent_happy with d
        simon "(Oh, boy. This is too good!)"
        simon "(Most people would make fun of me for playing a game like this.)"
        simon "(I wish they could all see me now!)"
        show ep1 mon_arcade_julia_ent_silent_ice with wipeup
        simon "(She's back!)"
        stop music fadeout 4
        simon "What have you got there?"
        stop music
        show ep1 mon_arcade_julia_ent_talks_giveice with None
        julia "Ice cream for the winner!"
        play music red_light_boogie volume 0.17
        show ep1 mon_arcade_simon_ent_talks_looksice with d
        simon "Oh..."
        show ep1 mon_arcade_simon_ent_silent_disappointed with d
        simon "(Should have seen that coming...)"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "You look like you've been playing this game your entire life."
        julia "I only started playing it when I lived in Japan last year."
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Oh, you lived abroad? That must have been nice."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "It was fun, but I got homesick."
        show ep1 mon_arcade_julia_ent_silent_ice_happy with d
        simon "What were you doing over there? You must be really smart if it was for an exchange program!"
        show ep1 mon_arcade_julia_ent_talks_ice_unsure with d
        julia "I don't know if smart's the right word..."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "I studied the language and got a part-time job there."
        julia "But none of that helped me land a good job once I returned."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Is her job that bad?)"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Don't get me wrong. I have a good job, but I'm in charge of all the boring stuff."
        show ep1 mon_arcade_flashback_01 with d
        julia "It's all spreadsheets and reports."
        julia "Big numbers. Lots of math."
        show ep1 mon_arcade_flashback_02 with d
        julia "And nonstop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Sounds like a decent job to me.)"
        show ep1 mon_arcade_julia_ent_talks_ice_unsure with d
        julia "Plus, my schedule is a mess."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "That's why I come here so often."
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Does that mean I'll get to see you again?"
        show ep1 mon_arcade_julia_ent_talks_ice_happy with d
        julia "Is that something you'd be interested in?"
        julia "Next time, how about we spice up the bet?"
        julia "With something more..."
        show ep1 mon_arcade_julia_ent_talks_ice_service with d
        julia "... interesting."
        show ep1 mon_arcade_julia_ent_talks_ice_confident with d
        julia "I won't back down until I beat you."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "For now though, I gotta go. I'm probably late for a meeting or something."
        show ep1 mon_arcade_julia_ent_silent_ice_happy with d
        simon "Same time next week?"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Give me your number. I'll call you for a rematch!"
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Okay!"
        show ep1 mon_arcade_julia_ent_talks_ice_happy with d
        julia "It's a date!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "See you, Twinkle Toes!"
        $ ep1_win_arcade = True
        $ player_choice("ep1_win_arcade:true")
        jump ep1_08_mall_games_finale
    label ep1_08_mall_games_crush:
        show ep1 mon_arcade_both_play_talking with wipedown
        play sound game_sfx_1 volume 0.5
        julia "Damn, you're fast!"
        pause 0.5
        play sound game_sfx_2 volume 0.5
        simon "I'm just getting started."
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        julia "Oh, boy. Here comes the tough part!"
        show ep1 mon_arcade_both_play_simonwins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "[name!u] WINS!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_sad with d
        julia "Ouch..."
        julia "It seems I've underestimated you..."
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "How'd you do it?"
        julia "Were you cheating or something?"
        show ep1 mon_arcade_simon_ent_talks_confident with d
        simon "I'm just that good."
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Then you don't deserve a prize!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "It wasn't a fair game."
        show ep1 mon_arcade_simon_play_talks_prize with d
        simon "Oh, come on. I didn't cheat!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "No, but from the way you move, you must be a pro or something."
        show ep1 mon_arcade_simon_play_talks_reg with d
        simon "I've been playing this game forever."
        show ep1 mon_arcade_simon_play_silent_thinking with d
        simon "(I think...)"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Well, that explains it!"
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "I only really started playing last year."
        julia "... It's pretty big in Japan, you know."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Oh, yeah. I bet they're pretty good over there."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "They are. I learned from the best."
        stop music fadeout 2
        julia "I got really good when I lived in Tokyo."
        show ep1 mon_arcade_simon_play_talks_surprised with d
        simon "You went to Japan to learn a game?"
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "No, of course not!"
        play music red_light_boogie volume 0.2
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "I went there to study the language."
        julia "I also tried to get a part-time job while I was at it."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Oh, that sounds cool."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Yeah, but things didn't work out as planned."
        julia "So, it's back to work here."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Which reminds me, I've probably got a meeting or something."
        show ep1 mon_arcade_flashback_01 with d
        julia "Another day of spreadsheets and reports."
        julia "Big numbers. Lots of math."
        show ep1 mon_arcade_flashback_02 with d
        julia "And nonstop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Sounds like any old job to me.)"
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "It was cool playing with you though."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Next time, I'll be better. You can count on that!"
        julia "Then we can talk prizes."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Give me your number. I'll call you for a rematch!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Okay!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "See you around!"
        show ep1 mon_arcade_julia_ent_silent_leaving with d
        simon "Yep, see you..."
        $ ep1_win_arcade = True
        $ player_choice("ep1_win_arcade:true")
        jump ep1_08_mall_games_finale
    label ep1_08_mall_games_lose:
        show ep1 mon_arcade_both_play_talking with wipeleft
        play sound game_sfx_1 volume 0.5
        julia "Hahaha. I thought you might at least TRY!"
        pause 0.5
        play sound game_sfx_error  volume 3
        simon "..."
        pause 0.5
        play sound game_sfx_2 volume 0.5
        julia "This is like taking candy from a baby!"
        pause 0.5
        play sound game_sfx_error volume 3
        simon "..."
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        julia "Bwahahaha. If I had known you'd be this bad, I would have played with my eyes shut!"
        show ep1 mon_arcade_both_play_juliawins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "JULIA WINS!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "I hope you're not a sore loser!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "(This girl's got an attitude on her!)"
        menu:
            "Ask for a rematch":
                show ep1 mon_arcade_simon_play_talks_reg with d
                simon "All right. Let's go once more."
                show ep1 mon_arcade_julia_play_talks_teasing with d
                julia "Isn't one public humiliation enough?"
                julia "Well, your funeral."
                jump ep1_08_mall_games_crush
            "Don't say anything":
                pass
        show ep1 mon_arcade_julia_play_talks_queen with d
        julia "Still the queen, baby!"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "But you've got talent. That, I can see."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Maybe we should give it another go."
        stop music fadeout 4
        julia "Another time, that is."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "I should be getting back to work."
        show ep1 mon_arcade_flashback_01 with d
        julia "Another day of spreadsheets and reports awaits."
        julia "Big numbers. Lots of math."
        show ep1 mon_arcade_flashback_02 with d
        julia "And nonstop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Sounds like a pretty ordinary job.)"
        play music red_light_boogie volume 0.15
        julia "But I'm not going anywhere without my prize, of course."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Oh, I forgot all about that."
        simon "So, what is thy bidding, my queen?"
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Oh, that's just how I like it!"
        julia "You were holding back, weren't you?"
        show ep1 mon_arcade_simon_play_talks_oops with d
        simon "Whaaat? No way..."
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "Sure you weren't..."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Let's play again next week."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "That's my bidding."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Your wish is my command."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Give me your number. I'll call you for a rematch!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Okay!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "All right. Gotta go now."
        show ep1 mon_arcade_julia_ent_silent_leaving with d
        julia "See you, Twinkle Toes!"
        simon "See you, Julia!"
        $ ep1_win_arcade = False
        $ player_choice("ep1_win_arcade:false")
        jump ep1_08_mall_games_finale
label ep1_08_mall_games_finale:
    show ep1 mon_arcade_simon_ent_leaving with d
    stop music fadeout 4
    simon "(I'd better get going too.)"
    simon "(I still have some time to kill.)"
    play sound door_shop_bell
    $ went_games = True
    jump ep1_05_mall_fr
    return