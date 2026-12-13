label ep5_28_blackout:
    show ep5 blackout_001 with longer_fade
    deliveryman "Why is he taking so long?"
    play music ritual_mole_sacrifice volume 0.3
    scene black with longer_fade
    pause 1
    show ep5 blackout_002 with longer_fade
    emily "Wakey-wakey!"
    simon "What the ...?"
    show ep5 blackout_003 with long_dissolve
    simon "Emily!"
    show ep5 blackout_004 with d
    emily "It's me, all right!"
    show ep5 blackout_003 with d
    simon "What happened? I felt so dizzy and..."
    show ep5 blackout_005 with d
    simon "Sam?!"
    simon "Is he — ?"
    show ep5 blackout_004 with d
    emily "Yeah, he's alive."
    emily "For now at least..."
    simon "At least? What do you mean by that?"
    show ep5 blackout_006 with d
    simon "And why am I tied up?"
    simon "What's going on, Emily?"
    show ep5 blackout_007 with d
    emily "That? It's for your own safety."
    emily "I didn't want you to hurt yourself when you came to."
    show ep5 blackout_008 with d
    simon "So... what's this all about?"
    show ep5 blackout_009 with d
    emily "You really don't remember me, do you?"
    show ep5 blackout_010 with d
    simon "I... I remember a few things."
    emily "Like what?"
    show ep5 blackout_011 with d
    simon "I remember us at the ball a few years back."
    show ep5 blackout_012 with d
    emily "Glad the photo kick-started your memory."
    show ep5 blackout_013 with d
    simon "What do you want, Emily?"
    emily "What I've always wanted!"
    emily "To help you!"
    show ep5 blackout_014 with d
    simon "And tying me up helps how?!"
    play sound rope_untie_knot volume 0.5
    show ep5 blackout_015 with d
    emily "You're right. Here. Let me help."
    simon "Good. Thanks."
    show ep5 blackout_016 with d
    simon "Now untie him."
    emily "What?"
    show ep5 blackout_017 with d
    emily "But now's your chance!"
    show ep5 blackout_018 with d
    simon "I'm not going to kill him, Emily!"
    show ep5 blackout_019 with d
    emily "But isn't that what you wanted?!"
    emily "For what he did to your father!"
    show ep5 blackout_020 with d
    simon "Do you know what he did to my father?"
    show ep5 blackout_021 with d
    emily "Of course!"
    emily "It was you who told me. Before your accident."
    emily "Him, Charlie, Susan... They're all to blame."
    emily "And I'm going to help you end them all."
    show ep5 blackout_018 with d
    simon "No, Emily! That's not what I want!"
    simon "I want answers."
    show ep5 blackout_022 with d
    simon "The person I was before..."
    simon "... He was impulsive and destructive."
    simon "I don't want to be like that anymore."
    simon "Also, these people are dangerous. We're risking our lives if we do this."
    show ep5 blackout_023 with d
    emily "Okay. But I won't be the one to let him go."
    emily "If you want answers, they're right here in front of you."
    emily "Are you really going to let him go?"
    menu:
        "Interrogate Sam":
            $ save("ep5_blackout_interrogate_sam")
            show ep5 blackout_024 with d
            simon "Fine. I won't hurt him, but I think I can get some information out of him."
            simon "Are you sure no one will come back here while I do?"
            show ep5 blackout_025 with d
            emily "I can keep watch."
            play sound jail_door_cell4 volume 0.7
            show ep5 blackout_026 with vpunch
            emily "Oh."
            emily "Looks like someone's already here."
            emily "Sooner than I expected."
            show ep5 blackout_027 with d
            deliveryman "What's going on?"
            show ep5 blackout_028 with d
            simon "Oh! This isn't what it looks like!"
            show ep5 blackout_029 with d
            deliveryman "What is it then?"
            deliveryman "I-Is he..."
            simon "He's alive."
            simon "He's fine."
            show ep5 blackout_030 with d
            deliveryman "Good. Sam plays a very important role in this."
            show ep5 blackout_031 with d
            deliveryman "And you, girl."
            deliveryman "You're the one who arranged for the delivery, aren't you?"
        "Release Sam":
            $ save("ep5_blackout_release_sam")
            show ep5 blackout_032 with d
            simon "Let him go, Emily."
            simon "This is all wrong."
            show ep5 blackout_033 with d
            emily "I'm the one who should be saying that to you!"
            show ep5 blackout_034 with d
            emily "It's really a shame you can't see things for what they are, [name]."
            emily "Our delivery man has arrived."
            play sound jail_door_cell4 volume 0.7
            show ep5 blackout_035 with vpunch
            simon "Who?!"
            show ep5 blackout_036 with d
            emily "Hello, Mr. Delivery Man. Your package is right here."
            show ep5 blackout_037 with d
            deliveryman "What? What's going on?"
            show ep5 blackout_038 with d
            simon "She's insane. Please, help me."
            show ep5 blackout_039 with d
            deliveryman "Is that Sam?"
            show ep5 blackout_040 with d
            simon "Yeah, you were about to get a delivery from him, weren't you?"
            show ep5 blackout_030 with d
            deliveryman "Yes."
            show ep5 blackout_031 with d
            deliveryman "So you're the girl who organized all this?"
    $ debug_other_path()
    show ep5 blackout_041 with d
    emily "Yep, it was all me."
    show ep5 blackout_042 with d
    deliveryman "Then you should leave."
    deliveryman "And you, boy. You're coming with me."
    show ep5 blackout_043 with d
    deliveryman "I'm sorry to drag you into this, but this goes way deeper than you could ever imagine."
    simon "What are you talking about?!"
    play sound body_thud volume 0.7
    show ep5 blackout_044 with hpunch
    simon "Wait, I —"
    simon "Mmmph..."
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_045 with medium_fade
    pause
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_046 with medium_fade
    pause
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_047 with medium_fade
    pause
    play sound jeep_start_idle volume 0.3
    show ep5 blackout_049 with medium_fade
    deliveryman "Look, girl. I don't know who you are or who you're working for..."
    deliveryman "But thanks for bringing me to Sam."
    deliveryman "And more importantly..."
    stop music fadeout 3
    show ep5 blackout_050 with medium_fade
    play sound_2 horror_ghostly volume 0.5
    deliveryman "... to my son."
    stop sound fadeout 3
jump ep5_31_finale