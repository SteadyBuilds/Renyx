label ep2_03b_memories:
    play music different_kind_of_love volume 0.2 fadein 3
    show ep2 thu_photos_doing with medium_fade
    simon "(What am I doing?)"
    show ep2 thu_photos_dylan with d
    simon "(I must not have fully recovered after last night.)"
    simon "(I wonder how Dylan's feeling right now.)"
    show ep2 thu_photos_right with d
    simon "(Right... Dylan!)"
    play sound phone_ringing volume 0.5
    show ep2 thu_photos_pickup with medium_dissolve
    simon "(Come on. Pick up.)"
    show ep2 thu_photos_weird with d
    simon "(Where's this weird feeling coming from all of a sudden?)"
    simon "(I remember getting there.)"
    simon "(Then everything's just a blur.)"
    stop sound
    show ep2 thu_photos_nothing with d
    simon "(He's not answering.)"
    simon "(Should I be worried?)"
    show ep2 thu_photos_notexts with d
    simon "(No texts from him either...)"
    show ep2 thu_photos_pictures with d
    simon "(Wait! Where'd these pictures come from?)"
    if not chose('red_drink'):
        show ep2 thu_photos_blue_pic1 with medium_dissolve
        simon "(This was right after I downed that weird drink.)"
        simon "(I remember very little from then on.)"
        show ep2 thu_photos_blue_pic2 with None
        simon "(I certainly don't remember doing that.)"
        show ep2 thu_photos_blue_pic3 with None
        simon "(Seems like I crossed the line there.)"
        show ep2 thu_photos_blue_pic4 with None
        simon "(Or maybe not!)"
    else:
        show ep2 thu_photos_red_pic1 with d
        simon "(This was right after I had that drink.)"
        simon "(Hehe. Devilla has an awesome rack.)"
        show ep2 thu_photos_red_pic2 with None
        simon "(Oh, she saw me!)"
        show ep2 thu_photos_red_pic3 with None
        simon "(I figured she'd be okay with me looking.)"
        show ep2 thu_photos_red_pic4 with None
        simon "(And she was!)"
    show ep2 thu_photos_pic5 with None
    simon "(Oh, no. And I was doing so well.)"
    simon "(That explains the headache.)"
    show ep2 thu_photos_pic6 with None
    simon "(Oh...)"
    simon "(That explains it even more.)"
    show ep2 thu_photos_pic7 with None
    simon "(I couldn't turn down an offer like that.)"
    simon "(It looks like I just kept drinking until I blacked out.)"
    simon "(But Dylan looks fine.)"
    show ep2 thu_photos_pic8 with None
    simon "(Was he fine...?)"
    show ep2 thu_photos_pic9 with None
    simon "(Oh, okay. He's definitely fine.)"
    simon "(He must have had a great night. Maybe that's why he isn't picking up.)"
    stop music fadeout 3
    show ep2 thu_photos_sleep with medium_dissolve
    simon "(If only my memories from before the accident could come back so easily...)"
    jump ep2_04_the_dance