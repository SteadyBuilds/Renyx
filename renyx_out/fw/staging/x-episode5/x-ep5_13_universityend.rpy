label ep5_13_universityend:
    play music one_chance volume 0.45
    if choice_made("ep5_gabbyclass_ready"):
        show ep5 universityend_001 with d
        simon "AAAAAAGGGGHHHH!!!"
        show ep5 universityend_002 with d
        simon "Aaaaaggghhhh..."
        play sound door_open_hard 
        show ep5 universityend_003 with d
        simon "(Woh ek bohot hi bekaar idea tha.)"
        play sound dress_shirt_unroll volume 0.7 
        simon "(Par ummeed karte hain ki kaam kar gaya ho.)"
        show ep5 universityend_004 with d
        simon "(Kaash kisi ne mujhe na dekha ho.)"
        simon "(Ab rasta saaf hona chahiye.)"
        show ep5 universityend_005 with d
        simon "(Bas normal act karo.)"
        show ep5 universityend_006 with d
        student_uni_male "Mujhe lagta hai woh us taraf gaya hai!"
        show ep5 universityend_007 with d
        student_uni_male "Are, buddy!"
        student_uni_male "Tumne yahan kisi nange bande ko bhaagte hue dekha hai kya?"
        show ep5 universityend_008 with d
        simon "Um, kya?"
        show ep5 universityend_009 with d
        student_uni_male "Woh pakka us taraf gaya hoga!"
    $ debug_other_paths()
    play sound highschool_crowd1 volume 0.2
    show ep5 universityend_010 with d
    simon "(Sab theek hai.)"
    simon "(Bas ek normal college friend ke sath normal baat ho rahi hai.)"
    simon "([name] ki life ka ek aur aam din. )"
    show ep5 universityend_011 with d
    simon "(Mujhe poora yakeen hai ki aaj ke liye meri classes khatam ho chuki hain.)"
    simon "(Toh ab bas ghar jaana aur -)"
    stop sound fadeout 5
    show ep5 universityend_012 with d
    simon "(Oh, haan...)"
    simon "(Waise bhi, kal charity ball hai, toh subah uthte hi mera schedule busy hone wala hai.)"
    show ep5 universityend_013 with d
    simon "(Shayad mujhe aaj ka din dosto ke sath spend karna chahiye.)"
    show ep5 universityend_014 with d
    simon "Hmmmm..."
    simon "(Dylan aur Chloe abhi bhi class mein hain.)"
    show ep5 universityend_015 with d
    simon "(Shayad mujhe Julia se milna chahiye.)"
    if choice_made("ep5_juliaday_hide_under_the_bed"):
        show ep5 universityend_016 with d
        simon "Sun, Ju -"
        show ep5 universityend_017 with d
        julia "TWINKLE TOES!" (what_italic=True)
        julia "Tum zinda ho!" (what_italic=True)
        show ep5 universityend_018 with d
        simon "Haan, bilkul."
        show ep5 universityend_019 with d
        simon "Par agar tumhari mom ki chalti, toh main kab ka upar ja chuka hota."
        show ep5 universityend_020 with d
        julia "Haan." (what_italic=True)
        julia "Uske liye sorry." (what_italic=True)
        show ep5 universityend_018 with d
        simon "Tumhari koi galti nahi thi. Relax karo."
    else:
        show ep5 universityend_016 with d
        simon "Hi, Julia!"
        julia "Sunno!" (what_italic=True)
    $ debug_other_paths()
    show ep5 universityend_021 with d
    simon "Kya chal raha hai?"
    simon "Meri aaj ki class khatam ho gayi hai, toh maine socha hum thoda ghumte hain ya kuch karte hain."
    show ep5 universityend_022 with d
    julia "Oh..." (what_italic=True)
    show ep5 universityend_023 with d
    julia "Problem yeh hai ki meri abhi bhi class chal rahi hai."
    julia "Mujhe lagta hai yahan se nikalne mein thoda time lagega."
    show ep5 universityend_024 with d
    julia "Par hum baad mein party mein mil sakte hain. Kaisa rahega?"
    show ep5 universityend_025 with d
    simon "Party? Kaunsi party?"
    show ep5 universityend_026 with d
    julia "Wahi party jiske liye tumhare dost ne mujhe invite kiya hai."
    show ep5 universityend_025 with d
    simon "Mere dost ne tumhe invite kiya hai?"
    show ep5 universityend_026 with d
    julia "Haan, wahi book club wala tumhara Russian dost."
    show ep5 universityend_025 with d
    simon "Oooh. Matlab Dylan ki baat kar rahi ho."
    show ep5 universityend_027 with d
    julia "Wahi hai!"
    show ep5 universityend_028 with d
    julia "Humare beech ek baat bolu..."
    julia "Kuch toh gadbad hai usmein."
    show ep5 universityend_029 with d
    simon "Arre, Dylan mein toh bohot kuch gadbad hai."
    simon "Par theek-thaak banda hai, I guess."
    show ep5 universityend_028 with d
    julia "Acha lagta hai waise. Bas yeh hai ki..."
    julia "Pata nahi kyu, mujhe lagta nahi woh sach mein Russian hai."
    show ep5 universityend_030 with d
    simon "(Yeh genius hone ka natak nahi kar rahi thi, sach mein hai.)"
    show ep5 universityend_031 with d
    simon "Mujhe nahi pata tum kis baare mein baat kar rahi ho."
    show ep5 universityend_032 with d
    julia "Sahi hai. Waise bhi utna zaroori nahi hai."
    julia "Baad mein party mein milte hain?"
    show ep5 universityend_033 with d
    simon "Pakka." (what_italic=True)
    julia "Great! Chalo wapas class chalte hain."
    jump ep5_14_angels