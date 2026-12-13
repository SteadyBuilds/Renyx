default ep1_susan_key = False
default ep1_tried_susan_key = False
label ep1_fr_bh:
    $ renpy.block_rollback()
    $ ep1_bh_queue_musics()
    show screen cellphone
    $ move_to('ep1_fr_bh_multi_ent')
label ep1_fr_bh_multi_ent:
    show tutorial_text_bar with d
    show black_fade with d
    $ renpy.music.set_volume(0.15)
    "Objective: Suitcase dhoondho!"
    "Explore karne ke liye doors aur objects par click karo."
    $ renpy.music.set_volume(0.3)
    hide tutorial_text_bar with d
    hide black_fade with d
    $ call_next_screen()
label ep1_24_bhfr_suitglass:
    simon "(Mil gayi!)"
    simon "(Us room ke andar hai...)"
    simon "(Mujhe aas-paas se koi rasta dhoondhna padega.)"
    return
label ep1_fr_bh_multi_maindoor:
    $ call_next_screen()
label ep1_fr_bh_multi_hall2:
    $ call_next_screen()
label ep1_fr_bh_multi_hall3:
    $ call_next_screen()
label ep1_fr_bh_multi_smallbathroom:
    $ call_next_screen()
label ep1_24_bhfr_mask:
    show ep1 fr_bh_multi_mask_idle with d
    simon "(Masquerade party ke liye mask lag raha hai.)"
    simon "(Aur kapde bhi kafi interesting hain.)"
    simon "(Kya Susan ne ye sab pehna hoga?)"
    play music lessons_learned volume 0.15 fadein 2
    show ep1 fr_bh_susan_mask1 with d
    simon "(yaar, ismein ye pakki hot lagti hogi.)"
    show ep1 fr_bh_susan_mask2 with d
    simon "(Iski body hai bhi us type ki.)"
    show ep1 fr_bh_susan_mask3 with d
    simon "(Aur iske apne alag hi kinks hain.)"
    show ep1 fr_bh_susan_mask4 with d
    simon "(Maine kabhi socha nahi tha.)"
    $ ep1_bh_queue_musics()
    return
label ep1_fr_bh_multi_storage:
    play sound door_open volume 0.4
    $ enter_room_event('ep1_24_bhfr_dylan')
    $ call_next_screen()
label ep1_24_bhfr_mannequin:
    simon "(Lagta hai Susan ke bhi apne kuch fetishes hain.)"
    return
label ep1_24_bhfr_dildos:
    simon "(Itne saare kyu hain?)"
    return
label ep1_24_bhfr_boxes:
    simon "(Boxes pack hain. Inhe kholna theek nahi hoga.)"
    return
label ep1_24_bhfr_see_susan:
    show ep1 fr_bh_multi_susan_leaving with d
    $ renpy.music.set_volume(0.15)
    simon "(Umm, ye yahi hai abhi tak?!)"
    show ep1 fr_bh_multi_susan_catch with d
    susan "(Huh?)"
    show ep1 fr_bh_multi_simon_hiding with d
    simon "(Oh, shit!)"
    show ep1 fr_bh_multi_susan_looking with d
    susan "(Mujhe laga kuch dikha tha...)"
    show ep1 fr_bh_multi_susan_nothing with d
    susan "(Shayad kuch nahi.)"
    show ep1 fr_bh_multi_livingroom_idle with d
    simon "(Dekh kar lagta hai ye abhi nikal rahi hai.)"
    simon "(Baal-baal bache.)"
    $ renpy.music.set_volume(0.3)
    return
label ep1_fr_bh_multi_livingroom:
    $ enter_room_event('ep1_24_bhfr_see_susan')
    $ call_next_screen()
label ep1_fr_bh_multi_piano:
    $ call_next_screen()
label ep1_24_bhfr_painting:
    simon "(Model homes mein jo random paintings hoti hain, ye waisi hi lag rahi hai.)"
    return
label ep1_24_bhfr_portrait:
    simon "(Yahan pehle ek picture thi. Shayad iske late husband ki?)"
    return
label ep1_fr_bh_multi_kitchen:
    $ call_next_screen()
label ep1_24_bhfr_kitchen2:
    simon "(Khali hai...)"
    return
label ep1_24_bhfr_trash:
    simon "(Takeout boxes... lagta hai isne kal khana nahi banaya.)"
    return
label ep1_fr_bh_multi_bedroom:
    $ call_next_screen()
label ep1_24_bhfr_phone:
    show ep1 fr_bh_multi_phone_key with d
    simon "(Ek key! Shayad ye kisi important cheez ka tala kholti hai.)"
    play sound keys_jangling volume 0.4
    $ ep1_susan_key = True
    show ep1 fr_bh_multi_phone_idle with d
    simon "(Kisi ne apna phone yahan chhod diya hai.)"
    simon "(Main iska lock toh nahi khol sakta, par iska latest notification zaroor padh sakta hu.)"
    show ep1 fr_bh_phone_notification with d
    if not_english():
        unknown_sender "Last night bahut achhi thi. Agli baar ka wait nahi ho raha." (what_italic=True)
    simon "(Hmm...)"
    return
label ep1_24_bhfr_vibrator:
    show ep1 fr_bh_multi_vibrator_idle with d
    simon "(Lagta hai ye iska favorite toy hai.)"
    simon "(Ye akele rehti hai, toh aisi cheezein paas rakhna normal hi hai.)"
    return
label ep1_fr_bh_multi_outside:
    $ call_next_screen()
label ep1_24_bhfr_stairs:
    show ep1 fr_bh_multi_stairs_idle with d
    simon "(Toh ye yahan gayi thi.)"
    simon "(Us taraf mujhe koi kaam ki cheez nahi dikh rahi.)"
    return
label ep1_24_bhfr_book:
    show ep1 fr_bh_multi_book_idle with d
    simon "(Ek notebook jis par Susan ki handwriting hai.)"
    simon "(Store ke baare mein kaafi saari cheezein likhi hain.)"
    simon "(Neeche ek note likha hua hai.)"
    show ep1 fr_bh_book_creepy with d
    if not_english():
        "Us ladke par dhyan rakhna." (what_italic=True)
    simon "(Ladka? Kya ye meri baat ho rahi hai?)"
    simon "(Ye sunne mein thoda creepy lag raha hai.)"
    return
label ep1_24_bhfr_view:
    show ep1 fr_bh_view_idle with d
    simon "(Kitna acha view hai.)"
    simon "(Ruko. Woh kaun hai?)"
    show ep1 fr_bh_view_sue with d
    simon "(Sue?!)"
    show ep1 fr_bh_view_sue2 with d
    simon "(Main yakeen nahi kar pa raha!)"
    simon "(Isse toh Susan par nazar rakhni chahiye thi.)"
    return
label ep1_24_bhfr_playpiano:
    play music living_piano volume 0.7
    show ep1 fr_bh_playingpiano1 with d
    simon "(Mere haath apne aap chalne lage.)"
    show ep1 fr_bh_playingpiano2 with d
    simon "(Pata nahi kaise, par inhe pata hai ki kya karna hai.)"
    show ep1 fr_bh_playingpiano3 with d
    simon "(Mujhe ye dhun yaad hai... pehle kabhi suni thi maine.)"
    $ ep1_bh_queue_musics()
    return
label ep1_fr_bh_multi_suitcaseroom:
    $ call_next_screen()
label ep1_fr_bh_multi_hall2_locked:
    play sound locked_door volume 0.7
    simon "(Lock hai. Sue ne jo keys di thi, unmein se koi bhi kaam nahi kar rahi.)"
    simon "(Ghar mein kahin na kahin doosri key zaroor hogi.)"
    return
label ep1_fr_bh_multi_hall2_unlock:
    play sound door_open volume 0.4
    $ ep1_tried_susan_key = True
    simon "(Key kaam kar gayi!)"
    $ move_to('ep1_fr_bh_multi_suitcaseroom')
label ep1_24_bhfr_exit:
    "Kya tumhe sach mein free roam khatam karna hai?"
    menu:
        "Haan, free roam khatam karo":
            stop music fadeout 1.0
            jump ep1_25_sue_beach
        "Abhi nahi":
            return