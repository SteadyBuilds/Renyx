label ep5_18_afterlily:
play music sprawling fadein 5 volume 0.45
show ep5 afterlily_001 with wipeleft
simon "(What a huge waste of time.)"
simon "(At least I returned the apartment key.)"
simon "(I'm free of it now.)"
show ep5 afterlily_002 with d
simon "(But I still have Emily's key.)"
simon "(She's crazy... but if she really knew me from before...)"
simon "(There might still be clues about my past at her apartment.)"
show ep5 afterlily_003 with wipeup
simon "(It might not be my best idea, but it's worth a shot.)"
show ep5 afterlily_004 with wipedown
play sound lock2 volume 0.7
simon "(I just hope she's not here.)"
simon "(Although this time, I'd be surprising her.)"
simon "(That would be nice for a change.)"
play sound opening_door_1 volume 0.7
show ep5 afterlily_005 with d
simon "(Not today, I guess.)"
simon "(So, what else are you hiding here, Emily?)"
play sound door volume 0.7
show ep5 afterlily_006 with d
simon "(Hmmmm...)"
simon "(Another gift for me, is that it?)"
show ep5 afterlily_007 with d
simon "(A towel, some clothes... and a note.)"
show ep5 afterlily_008 with d
simon "(Have fun at the party.)"
simon "(Which party? Is she talking about tonight's party?)"
simon "(Or about the charity ball?)"
show ep5 afterlily_009 with d
simon "(Um... That's a masquerade ball. She wouldn't be giving me these clothes for that.)"
simon "(I think...)"
show ep5 afterlily_010 with d
simon "(But how would she know about the party tonight?)"
simon "(Aaahh... How enigmatic you are, Emily.)"
stop music fadeout 10
show ep5 afterlily_011 with d
simon "(But at the same time...)"
simon "(I could always take a shower and change here without having to bother anyone.)"
simon "(Speaking of...)"
if chose("ep4_livingsituation_julia"):
    show ep5 afterlily_012 with d
    simon "Hey, Julia!"
    show ep5 afterlily_013 with d
    julia "Hello, you!" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I wanted to ask if I could leave my stuff at your place just a tiny bit longer."
    show ep5 afterlily_013 with d
    julia "Of course! I hid everything really well so my mom wouldn't find it." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I'll need my bag for the ball tomorrow though."
    show ep5 afterlily_014 with d
    julia "I can bring it to you tomorrow if you want, Twinkle Toes!" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Thanks."
    simon "See you at the party later on."
elif chose("ep4_livingsituation_chloe"):
    show ep5 afterlily_012 with d
    simon "Hey, Chloe!"
    show ep5 afterlily_013 with d
    chloe "Hey!" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I wanted to ask if I could leave my stuff at your place just a tiny bit longer."
    show ep5 afterlily_014 with d
    chloe "Of course! Not a problem." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I'll need my bag for the ball tomorrow though."
    show ep5 afterlily_014 with d
    chloe "I'll bring it to you tomorrow then!" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Thanks."
    show ep5 afterlily_013 with d
    chloe "By the way, did Dylan tell you about the party?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Yeah, I heard about it."
    show ep5 afterlily_014 with d
    chloe "Excellent! See you there!" (what_italic=True)
elif chose("ep4_livingsituation_sue"):
    show ep5 afterlily_012 with d
    simon "Hey, Sue."
    show ep5 afterlily_016 with d
    sue "Hey, dipshit. Where are you?" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "You were worrying about me, weren't you?"
    show ep5 afterlily_014 with d
    sue "I was just worried because it's getting late, and someone has to clean my room soon." (what_italic=True)
    show ep5 afterlily_015 with d
    simon "I'll have to get back to you on that."
    simon "I called to let you know I'm going to a party later on, so I won't be back early."
    show ep5 afterlily_013 with d
    sue "Oh... A party, huh?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "It's Dylan's thing. I shouldn't be too long."
    show ep5 afterlily_013 with d
    sue "That's cool." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Please don't throw away my stuff."
    show ep5 afterlily_012 with d
    simon "I need my bag for the ball tomorrow."
    show ep5 afterlily_013 with d
    sue "I'll think about it." (what_italic=True)
    sue "If I don't toss it, I guess I could bring you your bag tomorrow." (what_italic=True)
    show ep5 afterlily_017 with d
    simon "Thanks."
    sue "See you soon, [name]." (what_italic=True)
elif chose("ep4_livingsituation_here"):
    show ep5 afterlily_017 with d
    simon "Hi, Alyssa!"
    show ep5 afterlily_014 with d
    alyssa "Hi, [name]!" (what_italic=True)
    alyssa "How are things going with college?" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "They're going well."
    simon "I actually called to let you know I'm going to a party later."
    show ep5 afterlily_012 with d
    simon "It's Dylan's thing, so I don't know if I'll make it back too early."
    show ep5 afterlily_013 with d
    alyssa "Oh, thanks for letting me know!" (what_italic=True)
    alyssa "Don't worry, I'll take care of your things." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I'll need my bag for the ball tomorrow."
    show ep5 afterlily_014 with d
    alyssa "I can bring it by tomorrow if you want." (what_italic=True)
    show ep5 afterlily_018 with d
    simon "Thanks."
    show ep5 afterlily_014 with d
    alyssa "Just don't go getting into trouble, okay?" (what_italic=True)
    show ep5 afterlily_019 with d
    simon "Haha. I'll try not to."
    show ep5 afterlily_014 with d
    alyssa "See you later then!" (what_italic=True)
    show ep5 afterlily_020 with d
    simon "See ya."
else:
    show ep5 afterlily_012 with d
    simon "Hey, dude."
    show ep5 afterlily_013 with d
    dylan "My bro! Where you at?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Just sorting some things out."
    simon "I wanted to ask if I could leave my stuff at your place just a tiny bit longer."
    show ep5 afterlily_014 with d
    dylan "Of course, bro! You and your stuff are always welcome at my place." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "I'll need my bag for the ball tomorrow though."
    show ep5 afterlily_014 with d
    dylan "I'll bring it to you tomorrow, bro!" (what_italic=True)
    show ep5 afterlily_018 with d
    simon "Thanks."
    simon "See you at the party later."
$ debug_other_path()
show ep5 afterlily_021 with d
simon "(That's that.)"
show ep5 afterlily_022 with d
simon "(Now for you...)"
simon "(Emily really knows my tastes.)"
simon "(Next time we meet, she's got a lot of explaining to do.)"
show ep5 afterlily_023 with wipedown
simon "(Time to go to the party.)"
jump ep5_19_fratparty