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
    "Objective: Find the suitcase!"
    "Click on doors and objects to explore."
    $ renpy.music.set_volume(0.3)
    hide tutorial_text_bar with d
    hide black_fade with d
    $ call_next_screen()
label ep1_24_bhfr_suitglass:
    simon "(I found it!)"
    simon "(It's inside that room...)"
    simon "(I've got to find a way around.)"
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
    simon "(Looks like a mask for a masquerade.)"
    simon "(And an interesting choice in clothes.)"
    simon "(Has Susan worn these?)"
    play music lessons_learned volume 0.15 fadein 2
    show ep1 fr_bh_susan_mask1 with d
    simon "(Man, I bet she looked hot in them.)"
    show ep1 fr_bh_susan_mask2 with d
    simon "(She definitely has the body for it.)"
    show ep1 fr_bh_susan_mask3 with d
    simon "(And her share of interesting kinks.)"
    show ep1 fr_bh_susan_mask4 with d
    simon "(I never would have imagined.)"
    $ ep1_bh_queue_musics()
    return
label ep1_fr_bh_multi_storage:
    play sound door_open volume 0.4
    $ enter_room_event('ep1_24_bhfr_dylan')
    $ call_next_screen()
label ep1_24_bhfr_mannequin:
    simon "(I guess Susan has a fetish or two.)"
    return
label ep1_24_bhfr_dildos:
    simon "(Why so many?)"
    return
label ep1_24_bhfr_boxes:
    simon "(The boxes are sealed. Better not open them.)"
    return
label ep1_24_bhfr_see_susan:
    show ep1 fr_bh_multi_susan_leaving with d
    $ renpy.music.set_volume(0.15)
    simon "(Umm, she's still here?!)"
    show ep1 fr_bh_multi_susan_catch with d
    susan "(Huh?)"
    show ep1 fr_bh_multi_simon_hiding with d
    simon "(Oh, shit!)"
    show ep1 fr_bh_multi_susan_looking with d
    susan "(I thought I saw something...)"
    show ep1 fr_bh_multi_susan_nothing with d
    susan "(Probably nothing.)"
    show ep1 fr_bh_multi_livingroom_idle with d
    simon "(She's just leaving now from the look of it.)"
    simon "(That was a close one.)"
    $ renpy.music.set_volume(0.3)
    return
label ep1_fr_bh_multi_livingroom:
    $ enter_room_event('ep1_24_bhfr_see_susan')
    $ call_next_screen()
label ep1_fr_bh_multi_piano:
    $ call_next_screen()
label ep1_24_bhfr_painting:
    simon "(Looks like one of those random paintings you see in model homes.)"
    return
label ep1_24_bhfr_portrait:
    simon "(There was a picture here before. Maybe her late husband?)"
    return
label ep1_fr_bh_multi_kitchen:
    $ call_next_screen()
label ep1_24_bhfr_kitchen2:
    simon "(Empty...)"
    return
label ep1_24_bhfr_trash:
    simon "(Takeout cartons... I guess she didn't want to cook yesterday.)"
    return
label ep1_fr_bh_multi_bedroom:
    $ call_next_screen()
label ep1_24_bhfr_phone:
    show ep1 fr_bh_multi_phone_key with d
    simon "(A key! It probably opens something important.)"
    play sound keys_jangling volume 0.4
    $ ep1_susan_key = True
    show ep1 fr_bh_multi_phone_idle with d
    simon "(Someone left their phone here.)"
    simon "(I can't unlock it, but I can read the latest notification.)"
    show ep1 fr_bh_phone_notification with d
    if not_english():
        unknown_sender "Last night was great. Can't wait for next time." (what_italic=True)
    simon "(Hmm...)"
    return
label ep1_24_bhfr_vibrator:
    show ep1 fr_bh_multi_vibrator_idle with d
    simon "(This is probably her favorite toy.)"
    simon "(She seems lonely. It makes sense she'd keep one of these close by.)"
    return
label ep1_fr_bh_multi_outside:
    $ call_next_screen()
label ep1_24_bhfr_stairs:
    show ep1 fr_bh_multi_stairs_idle with d
    simon "(So that's where she went.)"
    simon "(I don't see anything important that way.)"
    return
label ep1_24_bhfr_book:
    show ep1 fr_bh_multi_book_idle with d
    simon "(A notebook with Susan's handwriting on it.)"
    simon "(Lots of stuff about the store.)"
    simon "(There's a note at the bottom.)"
    show ep1 fr_bh_book_creepy with d
    if not_english():
        "Keep an eye on the boy." (what_italic=True)
    simon "(Boy? Is that me?)"
    simon "(That's not at all ominous.)"
    return
label ep1_24_bhfr_view:
    show ep1 fr_bh_view_idle with d
    simon "(What a nice view.)"
    simon "(Wait. Who's that?)"
    show ep1 fr_bh_view_sue with d
    simon "(Sue?!)"
    show ep1 fr_bh_view_sue2 with d
    simon "(I can't believe it!)"
    simon "(She's supposed to be keeping an eye out for Susan.)"
    return
label ep1_24_bhfr_playpiano:
    play music living_piano volume 0.7
    show ep1 fr_bh_playingpiano1 with d
    simon "(My hands just started moving on their own.)"
    show ep1 fr_bh_playingpiano2 with d
    simon "(Somehow, they know exactly what they're doing.)"
    show ep1 fr_bh_playingpiano3 with d
    simon "(I know this melody... from before.)"
    $ ep1_bh_queue_musics()
    return
label ep1_fr_bh_multi_suitcaseroom:
    $ call_next_screen()
label ep1_fr_bh_multi_hall2_locked:
    play sound locked_door volume 0.7
    simon "(It's locked. None of the keys Sue gave me seem to work.)"
    simon "(There's probably another key somewhere in the house.)"
    return
label ep1_fr_bh_multi_hall2_unlock:
    play sound door_open volume 0.4
    $ ep1_tried_susan_key = True
    simon "(The key worked!)"
    $ move_to('ep1_fr_bh_multi_suitcaseroom')
label ep1_24_bhfr_exit:
    "Are you sure you want to end free roam?"
    menu:
        "Yes, end free roam":
            stop music fadeout 1.0
            jump ep1_25_sue_beach
        "Not yet":
            return