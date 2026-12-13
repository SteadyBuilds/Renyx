label ep1_21_wakeup_sue:
    stop music fadeout 2
    play sound morning_birds fadein 1
    show ep1 wed_simonhome_morning with longest_dissolve
    pause
    show ep1 wed_simonhome_voice with long_fade
    play sound knock_knock
    pause 0.5
    sue_secret "[name]..."
    simon "Huh?"
    sue_secret "[name]..."
    show ep1 wed_simonhome_simonlooks with Dissolve(1.5)
    simon "(Someone's calling my name...)"
    simon "(... Sounds like Susan.)"
    sue_secret "Get up, dipshit!" (what_bold=True)
    simon "(What the fuck?!)"
    show ep1 wed_simonhome_simonup with d
    menu:
        "Who is it?"(True):
            sue "It's Sue."
            sue "Get dressed. Time to go!"
        "Shut up!":
            sue_secret "..."
            sue_secret "Just open the damn door."
    play sound opening_door_1
    show ep1 wed_simonhome_sue with d
    play music morning_rise volume 0.25
    simon "Sue?!"
    simon "(She speaks!)"
    simon "(And she sounds just like Susan!)"
    simon "(... Uncanny.)"
    show ep1 wed_simonhome_sue_auntie with d
    sue "C'mon, auntie has a job for you."
    menu:
        "Make fun of her for saying 'auntie'":
            simon "(Auntie, huh? All right. Haha.)"
        "Ignore it"(True):
            $ points_sue += 1
    show ep1 wed_simonhome_sue_silent with d
    simon "Didn't she say she'd let me know in advance?"
    show ep1 wed_simonhome_sue_speaks with d
    sue "Consider me being here her letting you know in advance."
    simon "(What a bitch!)"
    show ep1 wed_simonhome_sue_trip with d
    sue "Get your things. We're going on a little trip."
    simon "A trip? I have to be back by tonight though."
    show ep1 wed_simonhome_sue_angry with d
    sue "You think I don't have anything better to do?"
    sue "Of course we'll be back before then."
    show ep1 wed_simonhome_sue_silent with d
    simon "All right then..."
    show ep1 wed_simonhome_whereto with d
    simon "Where are we going?"
    sue "To The Beach House."
    show ep1 wed_simonhome_bhouse with d
    simon "A beach house?"
    show ep1 wed_simonhome_sue_beachhouse with d
    sue "Not a beach house. The Beach House."
    sue "It belongs to Auntie Susan."
    sue "She needs us to fetch her something."
    show ep1 wed_simonhome_needyou with d
    simon "You mean, she needs you to fetch her something."
    show ep1 wed_simonhome_youcoming with d
    sue "You work for us now, smartass."
    sue "So, you're coming with me."
    show ep1 wed_simonhome_gotit with d
    simon "Okay. I got you."
    simon "The thing is... I just woke up."
    show ep1 wed_simonhome_sue_leaving with d
    sue "Yeah, yeah. We'll get you some coffee to go."
    sue "I'll be waiting downstairs."
    stop music fadeout 4
    sue "Don't take too long."
    jump ep1_22_chloe_call