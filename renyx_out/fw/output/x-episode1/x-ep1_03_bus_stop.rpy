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
    simon "(Yahan se mall kuch zyada door nahi hai.)"
    simon "Main shayad jaldi pahunch jata agar mere paas chalane ke liye ek bike hoti.)"
    show ep1 mon_busstop_simonsit with d
    simon "(Aaj ke liye, bus se jana hi theek rahega.)"
    simon "(Bilkul waise hi jaise meri new landlady ne bola tha.)"
    show ep1 mon_busstop_simonreact with d
    simon "(Damn...)"
    play music hell_yeah volume 0.1
    show ep1 anim_sue_pan with d
    pause 13
    simon "(...Ye toh bohot hot hai!)"
    simon "(Kya ye bhi bus ka wait kar rahi hai?)"
    simon "(Shayad main isse baat shuru kar sakta hu.)"
    show ep1 mon_busstop_buscoming with d
    simon "(Woh bus aa gayi jo mujhe leni thi. Par lagta nahi ye usme chadne wali hai.)"
    simon "(Main kya karu?)"
    menu:
        "Wait and talk to the girl"(True):
            show ep1 mon_busstop_suelooking with d
            simon "(Kya ye mujhe dekh rahi hai?)"
            simon "(Shayad hum ek-dusre ko jaante hain...)"
            show ep1 mon_busstop_suelooking_closer with d
            simon "(Pehle kabhi...)"
            simon "(Yahi sahi mauka hai.)"
            show ep1 mon_busstop_simon_hi with d
            simon "Hi, main hoon-"
            show ep1 mon_busstop_mam with None
            ep1_busstop_man "Yeh lijiye."
            simon "(Huh?)"
            show ep1 mon_busstop_sue_car with d
            simon "(Ma'am?)"
            show ep1 mon_busstop_sue_car_ass with d
            simon "(Oh, great. Yeh apni car mein ja rahi hai!)"
            play sound car_start volume 0.2
            show ep1 mon_busstop_sue_leaving with fade
            stop music fadeout 4
            simon "(Aur ab yeh hamesha ke liye chali gayi...)"
            simon "(...Par yeh kisi ki yaad zaroor dila rahi thi.)"
            show ep1 mon_busstop_simonsad with d
            simon "(Kam se kam maine try toh kiya...)"
            play sound bus_stop_arrival volume 0.3
            show ep1 mon_busstop_newbus with wipeup
            "Kuch minutes baad..." (what_italic=True)
            $ ep1_tried_talk_sue = True
            simon "(Finally, agli bus aa gayi.)"
        "Bus lo":
            stop music fadeout 2
            $ ep1_tried_talk_sue = False
            pass
    show ep1 mon_bus_simon with fade
    simon "(Sahi hai, [name]. Focus kar.)"
    show ep1 mon_bus_simon_deepthought with long_dissolve
    simon "(Yaad rakh tu yahan kisliye aaya hai.)"
    jump ep1_04_flashbacks