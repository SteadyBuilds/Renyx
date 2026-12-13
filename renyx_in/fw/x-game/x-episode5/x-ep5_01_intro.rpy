define episode_5_name = _("Episode 5 - Fresh Parties")
label ep5_01_intro:
    play sound school_crowd loop volume 0.3 
    $ validate_mods()
    scene ep5 intro_001 with long_fade
    mother "Oh, you know how boys are."
    stop sound fadeout 10
    mother "He only cares about hanging around with his girlfriend."
    play music want_to_dance fadein 2 volume 0.3
    show ep5 intro_002 with d
    susan "I don't think I've exchanged a single word with him yet!"
    show ep5 intro_003 with d
    susan "And it's almost time for us to put on our costumes."
    susan "After that, I don't know if I'll be able to recognize him!"
    show ep5 intro_004 with d
    mother "Son, at least come take a picture with mommy's friend."
    show ep5 intro_005 with d
    simon "Why? I'm not even in my costume yet."
    show ep5 intro_006 with d
    mother "He's just excited about his costume."
    mother "So much so that he won't stop talking about it."
    show ep5 intro_007 with d
    mother "He's even got me curious about it!"
    show ep5 intro_008 with d
    susan "Oh really?"
    susan "What did you pick out?"
    show ep5 intro_009 with d
    simon "I'm going to wear the mask I found in my dad's things."
    show ep5 intro_010 with d
    susan "Oh..."
    show ep5 intro_011 with d
    mother "[name]..."
    show ep5 intro_012 with d
    simon "It's a masquerade ball."
    simon "I just wanted to be in character."
    show ep5 intro_013 with d
    susan "Well..."
    show ep5 intro_014 with d
    emily "[name]! Come on. We've got to get ready."
    show ep5 intro_015 with d
    mother "Not before we take a picture together!"
    show ep5 intro_016 with d
    emily "No time, [name]'s mom!"
    show ep5 intro_017 with d
    play sound photo 
    show ep5 intro_017 with flash
    mother "These children..."
    show ep5 intro_018 with d
    susan "Did you take it already?"
    show ep5 intro_019 with d
    mother "Yep."
    show ep5 intro_020 with d
    mother "Aww, you look so pretty!"
    show ep5 intro_021 with d
    susan "You're a terrible photographer, Deb."
    show ep5 intro_022 with d
    mother "Does that mean you don't want a copy?"
    show ep5 intro_023 with d
    susan "No, I do. Send me one."
    show ep5 intro_024 with d
    mother "Will do."
    show ep5 intro_025 with d
    stop music fadeout 5
    susan "Who's the girl?"
    susan "She looks familiar."
    show ep5 intro_026 with d
    mother "I don't know where he gets these girls from."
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