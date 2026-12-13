label ep5_22_juliaroof:
play music tired volume 0.37
show ep5 juliaroof_001 with wiperight
simon "Hey... I finally found you!"
show ep5 juliaroof_002 with d
julia "[name]! Take a look at this view."
show ep5 juliaroof_003 with d
simon "Wow... not bad."
simon "(This must be the balcony of Bruce's bedroom.)"
simon "How'd you end up here?"
show ep5 juliaroof_004 with d
julia "Oh, the door was open, so I just let myself in."
julia "If I wasn't supposed to come in, they would've locked it, right?"
show ep5 juliaroof_005 with d
simon "I guess so."
show ep5 juliaroof_004_1 with d
julia "Did you give up on the short shorts?"
julia "I liked them."
show ep5 juliaroof_005 with d
simon "Dylan lent me a change of clothes."
show ep5 juliaroof_007 with d
julia "This way it'll be easier to hide it if you get turned on because of a certain competition."
show ep5 juliaroof_006 with d
simon "I think I've had enough competition for today."
if not chose("ep2_julia_glitch_2"):
    show ep5 juliaroof_008 with d
    julia "Yup. Losing all the time must be really tiring."
else:
    show ep5 juliaroof_008 with d
    julia "Playing a game without taking advantage of a controller glitch isn't so fun, is it?"
$ debug_other_path()
show ep5 juliaroof_006 with d
simon "No, that's not it... I think Dylan's really pissed at me."
simon "He asked me to help him make friends, and I didn't take him serious enough."
simon "I've been too worried about my own problems."
show ep5 juliaroof_007 with d
julia "I don't think you should blame yourself too much."
julia "Dylan is a bit of a goof, for real."
julia "And you're a nice guy, [name]."
if chose("ep2_julia_kiss"):
    if chose("ep4_livingsituation_julia"):
        show ep5 juliaroof_006 with d
        simon "Your mom doesn't seem to agree."
        show ep5 juliaroof_008 with d
        julia "Hahaha."
        show ep5 juliaroof_009 with d
        julia "She's not here to disturb us right now."
        simon "Are you thinking about..."
        julia "... Continuing where we left off?"
        julia "Again."
    else:
        show ep5 juliaroof_006 with d
        simon "You think so?"
        show ep5 juliaroof_008 with d
        julia "Yup. Only a cool kid would own a Super System 64."
        show ep5 juliaroof_009 with d
        julia "In fact... I have really fond memories of our day together."
        simon "If you want, we could..."
        julia "... Continue where we left off?"
    $ debug_other_path()
    show ep5 juliaroof_010 with d
    pause
    show ep5 juliaroof_011 with d
    boy "Hey, get a room!"
    play sound wood_hit volume 0.2
    show ep5 juliaroof_012 with vpunch
    simon "Do you think many people saw us?"
    show ep5 juliaroof_013 with d
    julia "I don't think so. There weren't that many people down there."
    julia "But, is there a problem if someone does see us together?"
    show ep5 juliaroof_014 with d
    simon "No, of course not."
    simon "I just don't want to draw attention."
    show ep5 juliaroof_015 with d
    julia "We can head inside."
    show ep5 juliaroof_016 with d
    simon "What if someone walks in on us?"
    show ep5 juliaroof_015 with d
    julia "The key's in the door. I already checked."
    julia "Shall we?"
    menu:
        "Let's"(True):
            $ save("ep5_juliaroof_we_will")
            show ep5 juliaroof_017 with d
            simon "Let's."
            jump ep5_23_juliasex
        "Better not":
            $ save("ep5_juliaroof_best_not")
            show ep5 juliaroof_014 with d
            simon "Better not."
            simon "Your first time needs to be special, not some drunken night at a frat party."
            show ep5 juliaroof_013 with d
            julia "I'm not drunk, but... I guess you're right."
            julia "I think I'd better go. My mom doesn't even know I'm here."
            julia "Will we see each other around campus?"
            show ep5 juliaroof_018 with d
            simon "Definitely."
            show ep5 juliaroof_019 with wipeup
            simon "(I think I blew it today.)"
            show ep5 juliaroof_020 with d
            simon "(Everyone I know already left.)"
            simon "(I guess I could head back to the party, drink some more, and meet other people.)"
            show ep5 juliaroof_021 with d
            simon "(After all, this is a college party!)"
            jump ep5_24_nextday
    $ debug_other_path()
else:
    show ep5 juliaroof_006 with d
    simon "I think you're the only one who thinks that."
    show ep5 juliaroof_007 with d
    julia "Why would you say that?"
    show ep5 juliaroof_006 with d
    simon "I don't know. Everyone got a little weird after beer pong."
    show ep5 juliaroof_007 with d
    julia "Do you think that's something you can fix right now?"
    show ep5 juliaroof_006 with d
    simon "They've already left."
    show ep5 juliaroof_008 with d
    julia "Then relax."
    show ep5 juliaroof_022 with d
    simon "Thanks, Julia."
    show ep5 juliaroof_023 with d
    pause
    show ep5 juliaroof_011 with d
    boy "Hey, get a room!"
    play sound wood_hit volume 0.2
    show ep5 juliaroof_012 with vpunch
    simon "Do you think a lot of people saw us?"
    show ep5 juliaroof_013 with d
    julia "I don't think so. There weren't that many people down there."
    julia "But, is there a problem if someone were to see us kissing?"
    show ep5 juliaroof_014 with d
    simon "No, of course not."
    simon "I just don't want to draw attention."
    show ep5 juliaroof_013 with d
    julia "Gotcha. Maybe we'd better just head downstairs."
    julia "In fact, it's getting late. I think I'd better go."
    julia "My mom doesn't even know I'm here."
    julia "See you around campus?"
    show ep5 juliaroof_018 with d
    simon "Definitely."
    show ep5 juliaroof_019 with wipeup
    simon "(I think I blew it today.)"
    show ep5 juliaroof_020 with d
    simon "(Everyone I know already left.)"
    simon "(I should just head back to the party, drink some more, and meet other people.)"
    show ep5 juliaroof_021 with d
    simon "(After all, this is a college party!)"
    jump ep5_24_nextday
$ debug_other_path()
jump ep5_23_juliasex