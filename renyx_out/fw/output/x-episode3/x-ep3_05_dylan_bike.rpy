label ep3_05_dylan_bike:
    play music so_fine volume 0.3 fadein 2 fadeout 2
    show ep3 sat_dylan_bike_001 with long_fade
    simon "Toh... ab tum ek free man ban chuke ho, toh aage kya plan hai?"
    show ep3 sat_dylan_bike_002 with d
    dylan "Dekhte hain..."
    show ep3 sat_dylan_bike_003 with d
    dylan "Hmm..."
    show ep3 sat_dylan_bike_004 with d
    dylan "Aha! Mil gaya!"
    show ep3 sat_dylan_bike_005 with d
    simon "Kya mil gaya...?"
    simon "Yeh tumhari gaadi hai kya?"
    show ep3 sat_dylan_bike_006 with d
    dylan "Yeh meri jaan hai, bhai!"
    dylan "Mujhe vintage wheels kaafi pasand hain."
    show ep3 sat_dylan_bike_007 with d
    dylan "Bro..."
    if choice_made('ep3_04_challenge_won'):
        show ep3 sat_dylan_bike_008 with d
        dylan "Wahan us time help karne ke liye thanks."
        dylan "Achha lagta hai jab koi aisa dost ho jispe tum bharosa kar sako."
        play sound brofist volume 0.5
        show ep3 sat_dylan_bike_009 with d
        simon "Tum mujhpe hamesha bharosa kar sakte ho, bro."
    else:
        show ep3 sat_dylan_bike_010 with d
        dylan "Try karne ke liye thanks, dude."
    show ep3 sat_dylan_bike_011 with d
    dylan "Apne thank you ke taur pe, main tumhe lift dena chahta hu."
    show ep3 sat_dylan_bike_012 with d
    dylan "Toh bolo, kahan drop karu tumhe?"
    show ep3 sat_dylan_bike_013 with d
    simon "Actually, maine Chloe ko bola tha ki main aaj mall mein milunga usse..."
    simon "Par main bus se bhi ja sakta hu..."
    show ep3 sat_dylan_bike_014 with d
    simon "Shit! Main pehle hi late ho raha hu!"
    show ep3 sat_dylan_bike_015 with d
    dylan "Hmmm. Lagta hai kisi ki Chloe ke sath date hai..."
    if choice_made('let_dylan_help'):
        show ep3 sat_dylan_bike_016 with d
        dylan "Usse sach bol dena."
        dylan "Explain kar dena ki kyu late ho gaye, woh samajh jayegi."
        dylan "Chloe se jhoot bolna hamesha galat decision hota hai."
        show ep3 sat_dylan_bike_017 with d
        simon "Par kya tum roz wahi nahi karte? Jhoot bolte ho usse?"
        show ep3 sat_dylan_bike_018 with d
        dylan "Waisa kuch nahi hai yaar..."
        show ep3 sat_dylan_bike_016 with d
        dylan "Khair, yeh yaad rakhna. Tumhe hamesha sach bolna chahiye usse."
    show ep3 sat_dylan_bike_019 with d
    dylan "Chalein?"
    show ep3 sat_dylan_bike_020 with d
    simon "Late hone se toh behtar hi hai."
    show ep3 sat_dylan_bike_021 with d
    simon "Ye cheez sach mein safe hai na?"
    show ep3 sat_dylan_bike_022 with d
    dylan "Haan bilkul, wo waisi hi hai."
    play sound scooter_start volume 0.8
    show ep3 sat_dylan_bike_023 with vpunch
    simon "WOAH! AARAM SE, DYLAN!"
    show ep3 sat_dylan_bike_024 with d
    simon "AAAGGHH! HUM MARNE WALE HAIN... Hum..."
    show ep3 sat_dylan_bike_025 with d
    dylan "Hehehe."
    simon "Chup kar."
    play sound scooter_end volume 0.5
    show ep3 sat_dylan_bike_026 with d
    dylan "Pohch gaye hum, partner!"
    show ep3 sat_dylan_bike_027 with d
    dylan "Chloe kahan hai?"
    show ep3 sat_dylan_bike_028 with d
    simon "Woh andar hai, coffee shop mein baithi hai."
    play sound brofist volume 0.5
    show ep3 sat_dylan_bike_029 with d
    simon "Thanks, bro."
    play sound scooter_start volume 0.5
    show ep3 sat_dylan_bike_030 with d
    dylan "(Jaa ke impress kar de ise, champion.)"
    stop music fadeout 7
    jump ep3_06_cafe