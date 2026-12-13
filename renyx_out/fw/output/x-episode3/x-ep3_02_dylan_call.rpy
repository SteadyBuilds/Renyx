label ep3_02_dylan_call:
    show black as ep3 with long_fade
    pause 1
    play sound phone_vibrate volume 0.15
    show ep3 sat_home_morning_phone_vibrating with d
    "*Bzzzzt.*"
    show ep3 sat_home_morning_simon_people with d
    simon "Subah-subah sabko mujhe hi phone karne ki kya aadat hai?"
    play sound phone_vibrate volume 0.15
    "*Bzzzt.*"
    simon "(Kya ye phir se Chloe hai?)"
    show ep3 sat_home_morning_simon_hello with d
    simon "Hello?"
    show ep3 sat_home_morning_dylan_bro with d
    dylan "Bro! Aakhirkar tumne phone utha hi liya!" (what_italic=True)
    show ep3 sat_home_morning_simon_wokeup with d
    simon "Sorry yaar, main bas abhi utha hu."
    simon "Meri raat kaafi tough thi."
    show ep3 sat_home_morning_simon_newinfo with d
    simon "Tum kaise ho?"
    show ep3 sat_home_simon_mouthclosed with d
    dylan "Oh, ye sunke mujhe bada maza aaya ki tumhari raat kitni tough thi." (what_italic=True)
    dylan "Main toh bohot khushi se tumhare saath join karta." (what_italic=True)
    dylan "Agar main... pata hai na..." (what_italic=True)
    show ep3 sat_home_morning_dylan_jail with fade
    dylan "Jail mein na hota!"
    show ep3 sat_home_morning_simon_whatmean with fade
    simon "Kya? Jail ka kya matlab hai tumhara?"
    simon "Tumne kya kiya?"
    show ep3 sat_home_morning_dylan_youdid with fade
    dylan "Sach kahun toh, ye tumne kiya hai."
    dylan "Ab tumhe mujhe chhudane ke liye The Station aana padega."
    show ep3 sat_home_morning_simon_idid with fade
    simon "Huh?! Maine kya kiya hai?"
    show ep3 sat_home_morning_simon_station with d
    simon "Hold up, police station?"
    simon "Tum usi police station ki baat kar rahe ho?"
    show ep3 sat_home_morning_dylan_yeah with fade
    dylan "Haan."
    dylan "Mujhe laga tha tumhe ye sab pehle se pata hoga."
    dylan "Main tumhara wait kar raha hu."
    stop music fadeout 2
    show ep3 sat_home_morning_simon_damnit with fade
    simon "Damn it."
    jump ep3_03_back_to_the_station