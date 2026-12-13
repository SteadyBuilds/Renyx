label ep3_05_dylan_bike:
    play music so_fine volume 0.3 fadein 2 fadeout 2
    show ep3 sat_dylan_bike_001 with long_fade
    simon "So... what will you do now that you're a free man?"
    show ep3 sat_dylan_bike_002 with d
    dylan "Let's see..."
    show ep3 sat_dylan_bike_003 with d
    dylan "Hmm..."
    show ep3 sat_dylan_bike_004 with d
    dylan "Ah-ha! Found it!"
    show ep3 sat_dylan_bike_005 with d
    simon "Found... what?"
    simon "Is that your scooter?"
    show ep3 sat_dylan_bike_006 with d
    dylan "She's my treasure!"
    dylan "I love vintage wheels."
    show ep3 sat_dylan_bike_007 with d
    dylan "Bro..."
    if choice_made('ep3_04_challenge_won'):
        show ep3 sat_dylan_bike_008 with d
        dylan "Thanks for helping back there."
        dylan "It's nice to have someone you can count on."
        play sound brofist volume 0.5
        show ep3 sat_dylan_bike_009 with d
        simon "You can always count on me, bro."
    else:
        show ep3 sat_dylan_bike_010 with d
        dylan "Thanks for trying, dude."
    show ep3 sat_dylan_bike_011 with d
    dylan "As a token of my gratitude, I'd like to offer you a ride."
    show ep3 sat_dylan_bike_012 with d
    dylan "So, where can I take you?"
    show ep3 sat_dylan_bike_013 with d
    simon "Actually, I told Chloe I'd meet her at the mall later today..."
    simon "But I can just take the bus..."
    show ep3 sat_dylan_bike_014 with d
    simon "Shit! I'm already running late!"
    show ep3 sat_dylan_bike_015 with d
    dylan "Hmmm. Someone's got a date with Chloe..."
    if choice_made('let_dylan_help'):
        show ep3 sat_dylan_bike_016 with d
        dylan "Be honest with her."
        dylan "Explain why you were late, and she'll understand."
        dylan "Lying to Chloe is always a bad idea."
        show ep3 sat_dylan_bike_017 with d
        simon "But isn't that what you do every day? Lie to her?"
        show ep3 sat_dylan_bike_018 with d
        dylan "That's not exactly what I'm doing..."
        show ep3 sat_dylan_bike_016 with d
        dylan "Anyway, remember that. You've got to be honest with her, always."
    show ep3 sat_dylan_bike_019 with d
    dylan "Shall we?"
    show ep3 sat_dylan_bike_020 with d
    simon "Beats being late."
    show ep3 sat_dylan_bike_021 with d
    simon "Is this thing really safe?"
    show ep3 sat_dylan_bike_022 with d
    dylan "Of course she is."
    play sound scooter_start volume 0.8
    show ep3 sat_dylan_bike_023 with vpunch
    simon "WHOA! TAKE IT EASY, DYLAN!"
    show ep3 sat_dylan_bike_024 with d
    simon "AAAGGHH! WE'RE GONNA DIE... We're..."
    show ep3 sat_dylan_bike_025 with d
    dylan "Hehehe."
    simon "Shut up."
    play sound scooter_end volume 0.5
    show ep3 sat_dylan_bike_026 with d
    dylan "We're here, partner!"
    show ep3 sat_dylan_bike_027 with d
    dylan "Where's Chloe?"
    show ep3 sat_dylan_bike_028 with d
    simon "She's inside, sitting at a café."
    play sound brofist volume 0.5
    show ep3 sat_dylan_bike_029 with d
    simon "Thanks, bro."
    play sound scooter_start volume 0.5
    show ep3 sat_dylan_bike_030 with d
    dylan "(Go get her, tiger.)"
    stop music fadeout 7
    jump ep3_06_cafe