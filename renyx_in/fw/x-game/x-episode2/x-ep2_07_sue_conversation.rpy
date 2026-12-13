label ep2_07_sue_conversation:
    show ep2 fri_storage_b_sue_college with fade
    sue "So, how's college life?"
    show ep2 fri_storage_b_simon_smalltalk with medium_dissolve
    simon "(Is she really making small talk right now?)"
    simon "(That's weird.)"
    simon "(Is she trying to trick me into letting something slip?)"
    show ep2 fri_storage_b_simon_talks with medium_dissolve
    simon "I guess you could say it's going well."
    simon "But classes don't start till next week."
    show ep2 fri_storage_b_sue_talks with d
    sue "Oh, really?"
    sue "Auntie Susan said you had to go there this week."
    show ep2 fri_storage_b_sue_silent with d
    simon "I had to go sort some things out."
    simon "A friend helped."
    show ep2 fri_storage_b_sue_talks with d
    sue "You're already making friends then?"
    show ep2 fri_storage_b_sue_silent with d
    simon "Just two. They're both freshmen."
    show ep2 fri_storage_b_sue_talks with d
    sue "What are these friends like?"
    simon "(She seems genuinely curious!)"
    show ep2 fri_storage_b_simon_talks with d
    simon "They're nice. Their names are Chloe and Dylan..."
    show ep2 fri_storage_b_simon_dylan with d
    simon "(Speaking of Dylan, I wonder where he even is...)"
    show ep2 fri_storage_b_sue_simon with d
    sue "Umm, Earth to [name]."
    show ep2 fri_storage_b_simon_right with d
    simon "Oh, right!"
    simon "I forgot to ask."
    show ep2 fri_storage_b_simon_talks with d
    simon "Are you going to college too?"
    show ep2 fri_storage_b_sue_waiting with d
    sue "I'm still waiting to hear back from the colleges I applied to."
    show ep2 fri_storage_b_simon_dylan with d
    simon "(Colleges? Plural?)"
    simon "(She must be really smart if she applied to several.)"
    show ep2 fri_storage_b_simon_talks with d
    simon "Did you also apply to Minerva Bay College?"
    show ep2 fri_storage_b_sue_mad with d
    sue "Not in your wildest dreams. I wouldn't be any classmate of yours!"
    show ep2 fri_storage_b_simon_sorry with d
    stop music fadeout 4
    simon "All right. Doesn't hurt to ask."
    show ep2 fri_storage_b_simon_all with medium_fade
    simon "I think that's everything."
    show ep2 fri_storage_b_sue_seemsso with d
    sue "So it seems..."
    play sound door_heavy volume 0.5
    show ep2 fri_storage_b_simon_what with d
    simon "What was that?"
    play music the_fight volume 0.15
    show ep2 fri_storage_b_sue_auntie with d
    sue "I think that was auntie."
    show ep2 fri_storage_b_simon_auntie with d
    simon "(Auntie. That never gets old.)"
    show ep2 fri_storage_b_simon_lock with None
    simon "Wait, did she just lock us in here?"
    show ep2 fri_storage_b_sue_not with medium_dissolve
    play sound lock2 volume 0.7
    sue "No way!"
    show ep2 fri_storage_b_simon_yousaid with d
    simon "You were saying...?"
    show ep2 fri_storage_b_sue_forgot with d
    sue "I can't believe she forgot me back here again!"
    show ep2 fri_storage_b_simon_again with d
    simon "Again?"
    show ep2 fri_storage_b_sue_forgot with d
    sue "Yes. It's happened before."
    show ep2 fri_storage_b_sue_minute with medium_dissolve
    sue "She'll be back in just a minute."
    sue "She'll remember before she gets to her car."
    show ep2 fri_storage_b_simon_wait with medium_dissolve
    simon "We just have to wait..."
    show ep2 fri_storage_b_sue_yes with d
    sue "I see."
    play sound engine volume 0.5
    show ep2 fri_storage_b_simon_sue with d
    pause
    play sound car_pass_by_3 volume 0.5
    show ep2 fri_storage_b_simon_forgot with wipeleft
    simon "I think she actually forgot you this time."
    show ep2 fri_storage_b_sue_cantbe with d
    sue "That can't be..."
    simon "What now?"
    show ep2 fri_storage_f_sue_beback with d
    sue "She'll be back for us. I'm sure of it."
    sue "She even left the AC on."
    stop sound fadeout 2
    show ep2 fri_storage_f_simon_callher with d
    simon "Can't we — I don't know — call her?"
    show ep2 fri_storage_f_sue_talks with d
    sue "I get no signal in here."
    show ep2 fri_storage_f_sue_silent with d
    simon "What about Wi-Fi?"
    show ep2 fri_storage_f_sue_talks with d
    sue "Nothing."
    sue "She always remembers to turn off the router before she leaves."
    show ep2 fri_storage_f_sue_silent with d
    simon "Yet she forgets the air conditioning."
    show ep2 fri_storage_f_sue_talks with d
    sue "She only forgot the AC in here."
    sue "The one in the store is probably off."
    show ep2 fri_storage_f_simon_tool with medium_dissolve
    simon "There must be something in one of these boxes that can help!"
    simon "I should be able to find something to get that door open..."
    show ep2 fri_storage_f_sue_cant with d
    sue "We can't open the boxes!"
    show ep2 fri_storage_f_sue_horrible with medium_dissolve
    simon "Okay then. I guess I'll find something else and improvise..."
    sue "Is it really so horrible..."
    show ep2 fri_storage_f_sue_withme with d
    sue "... to be stuck here with me?"
    show ep2 fri_storage_f_simon_what with d
    simon "Huh?!"
    show ep2 fri_storage_f_sue_angry with d
    sue "Why don't you just break the door down if you're so desperate to get away?"
    show ep2 fri_storage_f_simon_what with d
    simon "It's not that. I just..."
    show ep2 fri_storage_f_simon_fine with long_dissolve
    simon "All right. We'll wait for Susan to come back."
    simon "She's bound to remember soon, right?"
    show ep2 fri_storage_f_sue_fine with d
    sue "That's better."
    show ep2 fri_storage_f_simon_thinking with d
    simon "(Well that change came out of nowhere.)"
    show ep2 fri_storage_f_sue_so with d
    sue "So..."
    if chose('ep1_agree_help_sue'):
        sue "What did you find out?"
        show ep2 fri_storage_f_night with fade
        simon "Well, I guess now's as good a time as any..."
        show ep2 fri_storage_f_night_after with long_fade
        simon "... And that's all I heard."
        show ep2 fri_storage_n_sue_surprised with fade
        sue "Wow, so your friend thinks auntie might have had something to do with Uncle Charlie's death?"
        show ep2 fri_storage_f_simon_talks with d
        simon "It's not that simple."
        simon "But the whole thing is very odd."
        show ep2 fri_storage_n_sue_thinking with d
        sue "This is a lot to process..."
        show ep2 fri_storage_n_shaking with d
    else:
        sue "How can I convince you to help me?"
        show ep2 fri_storage_f_simon_talks with d
        simon "I don't understand your obsession with your aunt."
        simon "She seems like a pretty normal person to me."
        show ep2 fri_storage_f_sue_intuition with d
        sue "Call it intuition."
        show ep2 fri_storage_f_sue_talks with d
        sue "Haven't you ever been so curious about something that it just takes over?"
        sue "Something you need to know so badly that it pushes you to the extremes?"
        show ep2 fri_storage_f_sue_silent with d
        simon "(I get you, Sue.)"
        show ep2 fri_storage_f_night with fade
        simon "(More than you know.)"
        show ep2 fri_storage_f_night_after with long_dissolve
        pause 0.5
        show ep2 fri_storage_n_shaking with medium_fade
    simon "You're shivering."
    show ep2 fri_storage_n_sue_acon with d
    sue "I told you, she left the AC on!"
    show ep2 fri_storage_f_sue_silent with d
    simon "And there's no way for us to turn it off?"
    show ep2 fri_storage_f_sue_talks with d
    sue "Not from in here."
    sue "Only from the store."
    show ep2 fri_storage_f_sue_silent with d
    simon "I don't think Susan's coming."
    show ep2 fri_storage_n_simon_opendoor with medium_dissolve
    stop music fadeout 3
    simon "Time to get that door open!"
    play music unto_thee fadein 3 volume 0.15
    show ep2 fri_storage_n_sue_dont with d
    sue "Don't!"
    sue "Stay with me!"
    sue "I don't want to be cold."
    sue "And you won't be able to get that door open anyway."
    show ep2 fri_storage_n_simon_fine with medium_dissolve
    simon "All right."
    simon "But it's only going to get colder."
    show ep2 fri_storage_f_sue_talks with d
    sue "Aren't you cold too?"
    show ep2 fri_storage_n_simon_hot with d
    simon "Not a chance."
    simon "My body's always been on the warm side."
    show ep2 fri_storage_n_sue_heh with d
    sue "Hmm..."
    show ep2 fri_storage_n_simon_thinks with medium_dissolve
    simon "(Was that a grin I saw?)"
    show ep2 fri_storage_h_sue_hugs with d
    simon "(What's going on??)"
    show ep2 fri_storage_h_sue_staywarm with d
    sue "No need to stare. Just huddling together for warmth."
    menu:
        "Hold her"(True):
            $ ep2_sue_hug = True
            show ep2 fri_storage_h_sue_what with medium_dissolve
            sue "What do you think you're doing?"
            show ep2 fri_storage_h_simon_warm with d
            simon "Huddling together for warmth?"
            show ep2 fri_storage_h_simon_youreright with d
            simon "You're right though. I should have asked first."
            show ep2 fri_storage_h_sue_wait with long_dissolve
            sue "Wait!"
            sue "It's okay..."
            show ep2 fri_storage_h_sue_notcold with long_dissolve
            sue "You really don't feel cold?"
            show ep2 fri_storage_h_simon_mother with d
            simon "My mother told me the house I grew up in was always freezing, so I guess I just adapted to it."
            $ points_sue += 1
        "Stay how you are":
            $ ep2_sue_hug = False
            sue "You shouldn't just sit there doing nothing either."
            show ep2 fri_storage_h_sue_wait with d
            sue "Bring it in!"
            simon "You just said not to stare. How am I supposed to know what to do?"
            show ep2 fri_storage_h_sue_what with d
            sue "True, but it's freezing in here!"
    jump ep2_08_sue_sexy