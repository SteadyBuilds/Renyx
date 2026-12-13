label ep1_28_lily_sink:
    show ep1 wed_simonhome_aft_phone_hello with d
    play sound analog_beep volume 0.5
    simon "Hey, Lily."
    show ep1 wed_lilyhome_phone_simon with d
    lily "[name]."
    lily "I was wondering if you could come by later if you're not too busy."
    show ep1 wed_lilyhome_phone_silent with d
    simon "Oh, is this about the sink?"
    show ep1 wed_lilyhome_phone_sink with d
    play music stunned_man volume 0.35
    lily "Yeah... Sure... The sink."
    lily "So, what do you say?"
    show ep1 wed_lilyhome_phone_silent with d
    simon "Sure, I'll drop by later on."
    show ep1 wed_lilyhome_phone_time with d
    lily "Don't make it too much later."
    simon "All right. See you soon then."
    show ep1 wed_lilyhome_outside with long_fade
    simon "(Looks like her husband isn't back yet.)"
    show ep1 wed_lilyhome_simonbuzz with d
    play sound intercom_ring
    "*Ring.*"
    show ep1 wed_lilyhome_buzzer with d
    play sound phone_receive_unhook
    "*Click.*"
    simon "Umm, Lily?"
    lily "Who is it?"
    simon "It's me, [name]."
    lily "Oh, right. The sink."
    play sound gate_open
    show ep1 wed_lilyhome_gate_open with d
    lily "Come in."
    show ep1 wed_lilyhome_lily_atdoor with fade
    lily "Hey."
    menu:
        "Everything all right?"(True):
            show ep1 wed_lilyhome_lily_imfree with d
            lily "I'm free right now, or did you forget?"
            lily "I don't need a reason to drink."
        "Rough day?":
            show ep1 wed_lilyhome_lily_something with d
            lily "Something like that."
    show ep1 wed_lilyhome_lily_points with d
    lily "Well, you know the way to the kitchen."
    simon "What's wrong with the sink exactly?"
    show ep1 wed_lilyhome_lily_sink_clogged with d
    lily "Probably clogged."
    simon "Okay. Shouldn't be a hard fix then."
    lily "Do your thing then. I'll go top off my glass."
    lily "Should I pour you some?"
    menu:
        "Yes, thanks"(True):
            show ep1 wed_lilyhome_simon_sure with d
            simon "Sure."
            show ep1 wed_lilyhome_lily_old with d
            lily "You're old enough to drink, right?"
            simon "Yeah, I'm 21."
            lily "Good."
            show ep1 wed_lilyhome_lily_morewine with d
            lily "I'll be right back with the wine."
            $ wine_lily = True
        "No, thank you":
            show ep1 wed_lilyhome_simon_no with d
            simon "No, thank you."
            show ep1 wed_lilyhome_lily_beer with d
            lily "More of a beer guy?"
            simon "Something like that."
            show ep1 wed_lilyhome_lily_beback with d
            lily "More for me then."
            lily "Be right back."
            $ wine_lily = False
    simon "I'll get to fixing then."
    show ep1 wed_lilyhome_simon_fixing with d
    pause
    if chose('wine_lily'):
        show ep1 wed_lilyhome_lily_yourwine with wipedown
        lily "Here's your glass."
    else:
        show ep1 wed_lilyhome_lily_back with wipedown
        lily "I'm back."
    show ep1 wed_lilyhome_lily_done with d
    lily "Done yet?"
    simon "Almost."
    show ep1 wed_lilyhome_lily_difficult with d
    lily "Looks complicated."
    show ep1 wed_lilyhome_lily_close with d
    lily "Did you do this sort of thing often?"
    menu:
        "Check her out for a moment"(True):
            show ep1 wed_lilyhome_lily_checkher with d
            pause
            if chose('wine_lily'):
                show ep1 wed_lilyhome_lily_yourglass with d
                lily "Your glass is over there."
            else:
                show ep1 wed_lilyhome_lily_yousure with d
                lily "Sure you don't want a glass?"
        "Not now":
            pass
    show ep1 wed_lilyhome_sink_clogged with d
    simon "Our sink used to get backed up all the time."
    if chose('wine_lily'):
        menu:
            "Drink wine"(True):
                show ep1 wed_lilyhome_simon_drink with d
                pause
                $ drank_wine = True
            "Hold off for now":
                $ drank_wine = False
                pass
    show ep1 wed_lilyhome_simon_done with d
    simon "There. All done."
    show ep1 wed_lilyhome_lily_wait with d
    simon "Just have to wait until —"
    show ep1 wed_lilyhome_lily_cantwait with d
    lily "Can't wait to try it out!"
    simon "Wait! You shouldn't —"
    play sound pipe_burst_sink volume 0.8
    stop music
    show ep1 wed_lilyhome_lily_splash with vpunch
    "*Splash.*"
    stop sound fadeout 1
    show ep1 wed_lilyhome_lily_tits with d
    play music so_good_instrumental volume 0.35
    simon "(Wow... They're gorgeous.)"
    show ep1 wed_lilyhome_simon_hard with d
    lily "(Whoa. He suddenly got rock hard. I wonder why —)"
    show ep1 wed_lilyhome_lily_notices with d
    lily "Huh?"
    show ep1 wed_lilyhome_lily_turnaround with d
    lily "I'll get you a towel. "
    show ep1 wed_lilyhome_lily_thinking with d
    lily "(Was that just because of my boobs?)"
    lily "(Either way, I've got to change.)"
    stop music fadeout 4
    show ep1 wed_lilyhome_simon_thinking with fade
    simon "(I think she saw my boner.)"
    simon "(Maybe she didn't mind since she's had a few glasses of wine.)"
    show ep1 wed_lilyhome_simon_takinglong with wipedown
    simon "(Why is she taking so long?)"
    show ep1 wed_lilyhome_simon_lily with wipedown
    simon "Lily?"
    simon "(Is something the matter?)"
    show ep1 wed_lilyhome_lily_answer with fade
    play music confrontation volume 0.30
    lily "Come on. Answer..."
    female_voice_at_phone "Hello?"
    show ep1 wed_lilyhome_lily_who with d
    lily "Who's this?"
    play sound phone_call_end
    show ep1 wed_lilyhome_lily_hungup with d
    lily "That bitch hung up on me."
    lily "I'll try him again."
    show ep1 wed_lilyhome_husband_hi with d
    mr_alderson "Sorry, Lily! That was my secretary."
    show ep1 wed_lilyhome_lily_phone_angry with d
    lily "(Secretary. Right.)"
    mr_alderson "I'm still at the office, working on a few things."
    show ep1 wed_lilyhome_lily_phone_talking with d
    lily "Is that so?"
    show ep1 wed_lilyhome_lily_phone_angry with d
    mr_alderson "It is. By the way, I might have to stay here a little longer."
    show ep1 wed_lilyhome_lily_phone_talking with d
    lily "How much longer?"
    show ep1 wed_lilyhome_lily_phone_angry with d
    mr_alderson "Another week at the very least."
    show ep1 wed_lilyhome_lily_phone_think with d
    lily "Okay. But I think you'd better reconsider your priorities."
    lily "By next week, I might not be around anymore."
    show ep1 wed_lilyhome_lily_hangsup with d
    mr_alderson "Lily, hold on. We can always —"
    stop music fadeout 2
    show ep1 wed_lilyhome_lily_wine with d
    "*Gulp.*"
    show ep1 wed_lilyhome_lily_simon_spooked with vpunch
    lily "[name]! You startled me!"
    show ep1 wed_lilyhome_simon_sorry with d
    simon "Sorry, I didn't want to interrupt. It's just that you were taking a while..."
    show ep1 wed_lilyhome_lily_onthephone with d
    lily "I was on the phone..."
    show ep1 wed_lilyhome_simon_isee with d
    simon "I see."
    simon "Well, I'm not really that wet, so there's no need for a towel."
    show ep1 wed_lilyhome_lily_silly with d
    lily "Don't be silly."
    play music rain_heavy fadein 7 volume 0.25
    lily "You're going to catch a cold if you go home like that."
    show ep1 wed_lilyhome_lily_rain with d
    lily "Besides, it's starting to rain."
    show ep1 wed_lilyhome_simon_walking with d
    lily "Well, you could use a towel, and..."
    show ep1 wed_lilyhome_lily_hearme with d
    lily "[name]? Are you hearing me? "
    show ep1 wed_lilyhome_simon_yeahsorry with d
    simon "Uh? Yeah, sorry."
    play sound thunder volume 0.7
    show ep1 wed_lilyhome_thunder with thunder
    pause 1
    show ep1 wed_lilyhome_lily_ohright with d
    lily "Oh... That's right..."
    lily "(Susan told me about his accident.)"
    show ep1 wed_lilyhome_lily_stay with d
    lily "You know what? Why don't you just stay here tonight?"
    show ep1 wed_lilyhome_simon_really with d
    simon "Would that be okay?"
    show ep1 wed_lilyhome_lily_stay with d
    lily "Well, not in here of course. You can stay in the guest room."
    show ep1 wed_lilyhome_lily_soak with d
    lily "But you're not going to sleep in those clothes."
    lily "You'd soak through the sheets if you did."
    show ep1 wed_lilyhome_lily_clothes with d
    lily "Here. It's not like my husband is going to need these for the foreseeable future."
    lily "You know what to do."
    stop music fadeout 2
    jump ep1_28b_lily_sexy