label ep2_06_night_job:
    show ep2 fri_night_simonhome_wondering with long_fade
    simon "(Another strange day in the life of [name].)"
    simon "(Between Julia, what happened with Lily, and my missing underwear, I barely had any time to catch my breath.)"
    show ep2 fri_night_simonhome_susanjob with medium_dissolve
    simon "(Plus, Susan's got a job for me later.)"
    simon "(As if I didn't have anything better to do on a Friday night.)"
    simon "(I've still got a bit of time to take a nap at least.)"
    show ep2 fri_night_simonhome_goodrest with medium_fade
    simon "Ahhhh."
    simon "(Finally, a bit of rest.)"
    show ep2 fri_night_simonhome_mall with d
    simon "(I've got to get going to the mall soon.)"
    show ep2 fri_night_simonhome_underwear with d
    simon "(Whoa. My missing underwear!)"
    simon "(And it looks like someone washed them!)"
    simon "(This is insane!)"
    show ep2 fri_night_susans_bike with medium_fade
    simon "(How did they end up there?)"
    play music util_paisagem fadein 5 volume 0.15
    show ep2 fri_night_susans_sense with medium_fade
    simon "None of this makes any sense!"
    show ep2 fri_night_susans_susan_what with medium_dissolve
    susan "None of what doesn't make any sense, [name]?"
    show ep2 fri_night_susans_susan_silent with d
    simon "Umm... I'm sorry, but what were we talking about again?"
    show ep2 fri_night_susans_susan_talks with d
    susan "I was explaining that you're going to stay here and help Sue organize our backstock."
    susan "Are you up for the task?"
    show ep2 fri_night_susans_susan_silent with d
    simon "Yeah, sure."
    show ep2 fri_night_susans_susan_what with d
    susan "Is everything all right, [name]?"
    show ep2 fri_night_susans_susan_silent with d
    simon "(Susan's actually kind of sweet.)"
    simon "(She seems to really care, despite the serious businesswoman look.)"
    simon "Everything's fine."
    stop music fadeout 4
    show ep2 fri_night_susans_susan_back with d
    susan "Good, because Sue is waiting for you in the back."
    susan "You can go ahead and get started."
    play music it_was_never_enough fadein 3 volume 0.15 
    play sound door volume 0.7
    show ep2 fri_storage_suethere with fade
    simon "Hey, Sue!"
    sue "I'm almost done back here."
    show ep2 fri_storage_sue_helpme with d
    sue "Are you here to help?"
    show ep2 fri_storage_simon_ahand with medium_dissolve
    simon "Yep. Susan asked me to lend you a hand."
    show ep2 fri_storage_sue_boxes with medium_dissolve
    sue "Well then, you can start by helping me with that box down there."
    sue "I don't want to tweak my back."
    show ep2 fri_storage_sue_breasts with d
    simon "(With melons as heavy as those, I bet she has all sorts of back pain.)"
    show ep2 fri_storage_sue_so with fade
    sue "So..."
    play sound lock volume 0.8
    "*Click.*"
    sue "Have you learned anything I might find of use?"
    show ep2 fri_storage_simon_shelisten with d
    simon "Shhh... Isn't she going to overhear?"
    sue "No. This room is far enough away that she won't be able to hear us."
    if not chose('ep1_agree_help_sue'):
        show ep2 fri_storage_simon_nohelp with medium_dissolve
        simon "Look, I said I didn't want to get involved."
        show ep2 fri_storage_sue_yousure with d
        sue "Are you sure about that?"
        menu:
            "Help Sue"(True):
                show ep2 fri_storage_simon_fine with d
                simon "All right, fine. I'll tell you."
                simon "But I don't think it's a good idea to talk about that here."
                simon "We'd better just finish the job and talk later."
                show ep2 fri_storage_sue_whatever with d
                sue "All right."
                $ points_sue += 1
                $ ep1_agree_help_sue = True
                pass
            "Yes, I'm sure":
                show ep2 fri_storage_simon_nohelp with d
                simon "We're better off keeping our heads down and finishing the job."
                simon "Plus, I wouldn't want to discuss that here."
                show ep2 fri_storage_simon_myjob with medium_dissolve
                simon "I don't feel like losing my job today!"
                show ep2 fri_storage_sue_whatever with medium_dissolve
                sue "Whatever you say."
                show ep2 fri_storage_simon_friendship with medium_dissolve
                simon "(It's going to be hard to strike up a friendship with Sue.)"
                simon "(She's absolutely obsessed with Susan.)"
                $ ep1_agree_help_sue = False
    else:
        show ep2 fri_storage_simon_fine with d
        simon "All right. I'll fill you in."
        simon "But I don't think it's a good idea to talk about it here."
        simon "We'd better just finish the job and talk later."
        show ep2 fri_storage_sue_whatever with d
        sue "Okay."
    jump ep2_07_sue_conversation