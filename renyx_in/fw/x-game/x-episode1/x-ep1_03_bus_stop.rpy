define episode_1_name = _("Episode 1 - A Fresh Start")
label ep1_03_bus_stop:
    play music you_cant_stop_me fadein 4 
    show oppaiman_presents with medium_fade
    pause 2
    scene black with medium_fade
    show black as ep1 with d
    show ep1 titlecard with None
    $ on_screen_translation(episode_1_name, interact=False)
    pause 4
    $ on_screen_translation(episode_1_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_1_name, interact=False)
    pause 2
    show ep1 mon_busstop_simon with long_fade
    simon "(The mall isn't all that far from here.)"
    simon "I could probably get there quickly if I had a bike to ride.)"
    show ep1 mon_busstop_simonsit with d
    simon "(For today, I'd better take the bus.)"
    simon "(Just like my new landlady suggested.)"
    show ep1 mon_busstop_simonreact with d
    simon "(Damn...)"
    play music hell_yeah volume 0.1
    show ep1 anim_sue_pan with d
    pause 13
    simon "(... She's smoking hot!)"
    simon "(Is she waiting for the bus too?)"
    simon "(Maybe I can strike up a conversation.)"
    show ep1 mon_busstop_buscoming with d
    simon "(There's the bus I need to take. Doesn't look like she's getting on this one.)"
    simon "(What should I do?)"
    menu:
        "Wait and talk to the girl"(True):
            show ep1 mon_busstop_suelooking with d
            simon "(Is she looking at me?)"
            simon "(Maybe we know each other...)"
            show ep1 mon_busstop_suelooking_closer with d
            simon "(From before...)"
            simon "(Now's my chance.)"
            show ep1 mon_busstop_simon_hi with d
            simon "Hi, I'm —"
            show ep1 mon_busstop_mam with None
            ep1_busstop_man "Here, ma'am."
            simon "(Huh?)"
            show ep1 mon_busstop_sue_car with d
            simon "(Ma'am?)"
            show ep1 mon_busstop_sue_car_ass with d
            simon "(Oh, great. She's getting in her car!)"
            play sound car_start volume 0.2
            show ep1 mon_busstop_sue_leaving with fade
            stop music fadeout 4
            simon "(And now she's gone forever...)"
            simon "(... She sure did remind me of someone though.)"
            show ep1 mon_busstop_simonsad with d
            simon "(At least I tried...)"
            play sound bus_stop_arrival volume 0.3
            show ep1 mon_busstop_newbus with wipeup
            "A few minutes later..." (what_italic=True)
            $ ep1_tried_talk_sue = True
            simon "(Finally, the next bus is here.)"
        "Take the bus":
            stop music fadeout 2
            $ ep1_tried_talk_sue = False
            pass
    show ep1 mon_bus_simon with fade
    simon "(All right, [name]. Focus.)"
    show ep1 mon_bus_simon_deepthought with long_dissolve
    simon "(Remember what you're here for.)"
    jump ep1_04_flashbacks