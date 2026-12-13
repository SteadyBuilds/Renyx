label ep5_25_preball:
play music taking_my_time fadein 10 volume 0.4
show ep5 preball_001 with fast_fade
simon "(I should at least change before going to the ball.)"
if chose("ep3_07_cafe2_agree_to_help"):
    simon "(Alyssa will probably have my dance uniform ready.)"
$ debug_other_path()
show ep5 preball_002 with fast_fade
simon "(Let's see if Emily has any more surprises for me.)"
show ep5 preball_003 with wipeup
simon "(A place to rest and a warm shower. Even some clean clothes.)"
play sound shower volume 0.4
show ep5 preball_004 with d
simon "(If she weren't batshit crazy, Emily would make a good wife.)"
show ep5 preball_005 with d
simon "(What the fuck am I thinking?)"
simon "(I must be insane just for coming back here.)"
stop sound
show ep5 preball_006 with d
simon "(I've got to get out of here as quick as I can.)"
if chose("ep5_angels_accept_devillas_job"):
    show ep5 preball_007 with wiperight
    simon "(I should talk to my new boss.)"
    show ep5 preball_008 with d
    simon "Hey, Dev."
    show ep5 preball_009 with d
    devilla "What? Who the hell is this?"
    show ep5 preball_010 with d
    simon "It's me, [name]." (what_italic=True)
    show ep5 preball_011 with d
    devilla "Oh, my handsome boy."
    devilla "I didn't think you'd actually call."
    devilla "Are you ready to start work?"
    show ep5 preball_012 with d
    simon "I'm ready." (what_italic=True)
    show ep5 preball_013 with d
    devilla "Are you sure? It's a hard job."
    show ep5 preball_014 with d
    simon "I'm sure. This is very important to me."
    show ep5 preball_011 with d
    devilla "Excellent! Then you pass my test."
    devilla "I'll give you your ticket to the ball."
    show ep5 preball_012 with d
    simon "Seriously? This was all just a test?"
    show ep5 preball_011 with d
    devilla "Of course not. You're really going to be working for me."
    devilla "Just consider this a down payment."
    devilla "Come to the entrance and say the password."
    show ep5 preball_012 with d
    simon "What's the password?" (what_italic=True)
    show ep5 preball_015 with d
    devilla "Hell Angels rule!"
    show ep5 preball_016 with d
    simon "You really do."
    devilla "We know." (what_italic=True)
$ debug_other_path()
stop music fadeout 7
jump ep5_26_theball