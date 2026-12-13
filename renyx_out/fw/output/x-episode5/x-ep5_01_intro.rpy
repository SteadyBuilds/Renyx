define episode_5_name = _("Episode 5 - Fresh Parties")
label ep5_01_intro:
    play sound school_crowd loop volume 0.3 
    $ validate_mods()
    scene ep5 intro_001 with long_fade
    mother "Arre, tum toh jaanti hi ho ladke kaise hote hain."
    stop sound fadeout 10
    mother "Isko toh bas apni girlfriend ke saath ghumne se matlab hai."
    play music want_to_dance fadein 2 volume 0.3
    show ep5 intro_002 with d
    susan "Mujhe toh lagta hai maine abhi tak isse ek word bhi dhang se baat nahi ki hai!"
    show ep5 intro_003 with d
    susan "Aur ab humare costumes pehnne ka time bhi hone wala hai."
    susan "Uske baad pata nahi main ise pehchaan bhi paungi ya nahi!"
    show ep5 intro_004 with d
    mother "Beta, kam se kam meri friend ke sath ek photo toh khichwa lo."
    show ep5 intro_005 with d
    simon "Kyun? Maine abhi tak apna costume bhi nahi pehna hai."
    show ep5 intro_006 with d
    mother "Yeh bas apne costume ko lekar kuch zyada hi excited hai."
    mother "Aur woh bhi isliye kyunki ye iske baare mein chup hi nahi ho raha."
    show ep5 intro_007 with d
    mother "Isne toh mujhe bhi utsuk kar diya hai!"
    show ep5 intro_008 with d
    susan "Oh sach mein?"
    susan "Tumne kya select kiya hai?"
    show ep5 intro_009 with d
    simon "Main wohi mask pehnunga jo mujhe dad ke samaan mein mila tha."
    show ep5 intro_010 with d
    susan "Oh..."
    show ep5 intro_011 with d
    mother "[name]..."
    show ep5 intro_012 with d
    simon "Yeh ek masquerade ball hai."
    simon "Main bas character mein rehna chahta tha."
    show ep5 intro_013 with d
    susan "Well..."
    show ep5 intro_014 with d
    emily "[name]! Chalo jaldi. Humein taiyaar hona hai."
    show ep5 intro_015 with d
    mother "Pehle hum sab ek saath pic toh khinchwa lein!"
    show ep5 intro_016 with d
    emily "Time nahi hai, [name] ki Mom!"
    show ep5 intro_017 with d
    play sound photo 
    show ep5 intro_017 with flash
    mother "Yeh bachche bhi na..."
    show ep5 intro_018 with d
    susan "Kya tumne pic le li pehle hi?"
    show ep5 intro_019 with d
    mother "Haan."
    show ep5 intro_020 with d
    mother "Aww, tum kitni pretty lag rahi ho!"
    show ep5 intro_021 with d
    susan "Deb, tum sach mein bohot kharab photographer ho."
    show ep5 intro_022 with d
    mother "Iska matlab tumhe print nahi chahiye kya?"
    show ep5 intro_023 with d
    susan "Nahi, chahiye mujhe. Ek bhej dena."
    show ep5 intro_024 with d
    mother "Bhej dungi."
    show ep5 intro_025 with d
    stop music fadeout 5
    susan "Ye ladki kaun hai?"
    susan "Dekhi hui lag rahi hai."
    show ep5 intro_026 with d
    mother "Pata nahi kahan-kahan se le aata hai aisi ladkiyon ko."
    show black with long_fade
    play music you_cant_stop_me fadein 4
    show black as ep5 with None
    scene oppaiman_presents with medium_fade
    pause 2
    scene black as ep5 with medium_fade
    show black_screen as ep5 with d
    show ep5 titlecard as ep5 with None
    $ on_screen_translation(episode_5_name, interact=False)
    pause 4
    $ on_screen_translation(episode_5_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_5_name, interact=False)
    pause 4
    if choice_made_skip_debug('ep4_livingsituation_here'):
        jump ep5_07_alyssaday
    elif choice_made_skip_debug('ep4_livingsituation_julia'):
        jump ep5_03_juliaday
    elif choice_made_skip_debug('ep4_livingsituation_sue'):
        jump ep5_04_sueday
    elif choice_made_skip_debug('ep4_livingsituation_chloe'):
        jump ep5_05_chloeday
    else:
        $ ep4_livingsituation_dylan = True
        $ player_choice("ep4_livingsituation_dylan:true")
        jump ep5_02_dylanday