label ep3_02_dylan_call:
    show black as ep3 with long_fade
    pause 1
    play sound phone_vibrate volume 0.15
    show ep3 sat_home_morning_phone_vibrating with d
    "*Bzzzzt.*"
    show ep3 sat_home_morning_simon_people with d
    simon "What's with people always calling me in the morning?"
    play sound phone_vibrate volume 0.15
    "*Bzzzzt.*"
    simon "(Is it Chloe again?)"
    show ep3 sat_home_morning_simon_hello with d
    simon "Hello?"
    show ep3 sat_home_morning_dylan_bro with d
    dylan "Bro! You finally picked up!" (what_italic=True)
    show ep3 sat_home_morning_simon_wokeup with d
    simon "Sorry, dude. I just woke up."
    simon "I had a rough night last night."
    show ep3 sat_home_morning_simon_newinfo with d
    simon "How are you?"
    show ep3 sat_home_simon_mouthclosed with d
    dylan "Oh, it's great to hear you had it so rough." (what_italic=True)
    dylan "I'd be sooo happy to join you." (what_italic=True)
    dylan "If I weren't, you know..." (what_italic=True)
    show ep3 sat_home_morning_dylan_jail with fade
    dylan "In jail!"
    show ep3 sat_home_morning_simon_whatmean with fade
    simon "What? What do you mean jail?"
    simon "What did you do?"
    show ep3 sat_home_morning_dylan_youdid with fade
    dylan "Actually, it's what you did."
    dylan "Now you have to come to The Station to bail me out."
    show ep3 sat_home_morning_simon_idid with fade
    simon "Huh?! What did I do?"
    show ep3 sat_home_morning_simon_station with d
    simon "Hold up, the station?"
    simon "Are you talking about that station?"
    show ep3 sat_home_morning_dylan_yeah with fade
    dylan "Yeah."
    dylan "I thought you'd already have that part figured out."
    dylan "I'm waiting for you."
    stop music fadeout 2
    show ep3 sat_home_morning_simon_damnit with fade
    simon "Goddammit."
    jump ep3_03_back_to_the_station