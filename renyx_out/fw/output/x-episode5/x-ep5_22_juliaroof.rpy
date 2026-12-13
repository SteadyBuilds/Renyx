label ep5_22_juliaroof:
play music tired volume 0.37
show ep5 juliaroof_001 with wiperight
simon "Hey... main aakhirkaar tumhe dhoond hi liya!"
show ep5 juliaroof_002 with d
julia "[name]! Ek baar yeh view dekho."
show ep5 juliaroof_003 with d
simon "Wow... bura nahi hai."
simon "(Lagta hai yeh Bruce ke bedroom ki balcony hai.)"
simon "Tum yahan kaise pahunchi?"
show ep5 juliaroof_004 with d
julia "Arre, darwaza khula tha, toh main bas andar aa gayi."
julia "Agar mujhe yahan nahi aana chahiye tha, toh woh lock kar dete, na?"
show ep5 juliaroof_005 with d
simon "Haan, shayad."
show ep5 juliaroof_004_1 with d
julia "Kya tumne woh chhote shorts pehnnna chhod diya kya?"
julia "Mujhe woh bohot pasand aaye the."
show ep5 juliaroof_005 with d
simon "Dylan ne mujhe apne kapde diye hain pehnne ke liye."
show ep5 juliaroof_007 with d
julia "Isse yeh hoga ki agar kisi match ki wajah se tumhara khada ho gaya, toh chupana aasan rahega."
show ep5 juliaroof_006 with d
simon "Mujhe lagta hai aaj ke liye mera competition quota poora ho gaya hai."
if not chose("ep2_julia_glitch_2"):
    show ep5 juliaroof_008 with d
    julia "Sahi hai. Har baar haarte rehna sach mein thakaane wala hota hoga."
else:
    show ep5 juliaroof_008 with d
    julia "Bina kisi controller glitch ka fayda uthaye game khelna utna mazedaar nahi hota, hai na?"
$ debug_other_path()
show ep5 juliaroof_006 with d
simon "Nahi, aisi baat nahi hai... mujhe lagta hai Dylan mujhse sach mein gussa hai."
simon "Usne mujhe naye dost banane mein help karne ko kaha tha, aur maine uski baat ko seriously nahi liya."
simon "Main kuch zyada hi apni problems mein busy ho gaya tha."
show ep5 juliaroof_007 with d
julia "Mujhe nahi lagta ki tumhe khud ko itna blame karna chahiye."
julia "Dylan thoda pagal kisam ka hai, sach mein."
julia "Aur tum ek acche ladke ho, [name]."
if chose("ep2_julia_kiss"):
    if chose("ep4_livingsituation_julia"):
        show ep5 juliaroof_006 with d
        simon "Par tumhari mom ko aisa nahi lagta."
        show ep5 juliaroof_008 with d
        julia "Hahaha."
        show ep5 juliaroof_009 with d
        julia "Woh abhi yahan humein disturb karne ke liye nahi hain."
        simon "Kya tum soch rahi ho..."
        julia "...jahan se humne choda tha, wahan se continue karein?"
        julia "Phirse."
    else:
        show ep5 juliaroof_006 with d
        simon "Tumhe aisa lagta hai?"
        show ep5 juliaroof_008 with d
        julia "Haan. Ek cool kid ke paas hi Super System 64 ho sakta hai."
        show ep5 juliaroof_009 with d
        julia "Sach kahun toh... mujhe hamara woh din bahut achha laga tha."
        simon "Agar tum kaho, toh hum..."
        julia "...Wahin se wapas shuru karein jahan humne choda tha?"
    $ debug_other_path()
    show ep5 juliaroof_010 with d
    pause
    show ep5 juliaroof_011 with d
    boy "Oye, koi room mein jao!"
    play sound wood_hit volume 0.2
    show ep5 juliaroof_012 with vpunch
    simon "Tumhe kya lagta hai, kisi ne hume dekha?"
    show ep5 juliaroof_013 with d
    julia "Mujhe nahi lagta. Niche itne log nahi the."
    julia "Par agar koi hume sath dekh le, toh koi problem hai kya?"
    show ep5 juliaroof_014 with d
    simon "Nahi, bilkul nahi."
    simon "Main bas unwanted attention nahi chahta."
    show ep5 juliaroof_015 with d
    julia "Hum andar chal sakte hain."
    show ep5 juliaroof_016 with d
    simon "Agar koi andar aa gaya toh?"
    show ep5 juliaroof_015 with d
    julia "Chabhi darwaze mein hi hai. Maine check kar liya tha."
    julia "Chalein?"
    menu:
        "Let's"(True):
            $ save("ep5_juliaroof_we_will")
            show ep5 juliaroof_017 with d
            simon "Chalo."
            jump ep5_23_juliasex
        "Rehne hi dete hain":
            $ save("ep5_juliaroof_best_not")
            show ep5 juliaroof_014 with d
            simon "Rehne hi dete hain."
            simon "Tumhara pehla experience special hona chahiye, kisi frat party ki nashe wali raat jaisa nahi."
            show ep5 juliaroof_013 with d
            julia "Main nashe mein nahi hu, par... lagta hai tum theek keh rahe ho."
            julia "Mujhe lagta hai ab mujhe nikalna chahiye. Meri mom ko pata bhi nahi hai ki main yahan hu."
            julia "Kya hum campus mein milte rahenge?"
            show ep5 juliaroof_018 with d
            simon "Bilkul."
            show ep5 juliaroof_019 with wipeup
            simon "(Lagta hai aaj maine sab kharaab kar diya.)"
            show ep5 juliaroof_020 with d
            simon "(Jise main jaanta tha, sab chale gaye.)"
            simon "(Shayad mujhe party mein wapas chalna chahiye, thodi aur peeni chahiye aur naye logon se milna chahiye.)"
            show ep5 juliaroof_021 with d
            simon "(Aakhirkar, ye college party hai!)"
            jump ep5_24_nextday
    $ debug_other_path()
else:
    show ep5 juliaroof_006 with d
    simon "Mujhe lagta hai tum hi ho jo aisa sochti ho."
    show ep5 juliaroof_007 with d
    julia "Tum aisa kyun keh rahe ho?"
    show ep5 juliaroof_006 with d
    simon "Pata nahi. Us beer game ke baad sab thode ajeeb ho gaye the."
    show ep5 juliaroof_007 with d
    julia "Kya tumhe lagta hai ye aisi cheez hai jise tum abhi theek kar sakte ho?"
    show ep5 juliaroof_006 with d
    simon "Woh toh pehle hi chale gaye."
    show ep5 juliaroof_008 with d
    julia "Toh phir relax karo."
    show ep5 juliaroof_022 with d
    simon "Thanks, Julia."
    show ep5 juliaroof_023 with d
    pause
    show ep5 juliaroof_011 with d
    boy "Oye, koi room mein jao!"
    play sound wood_hit volume 0.2
    show ep5 juliaroof_012 with vpunch
    simon "Tumhe kya lagta hai, humein bahut logon ne dekha hoga?"
    show ep5 juliaroof_013 with d
    julia "Mujhe nahi lagta. Wahan neeche itne log nahi the."
    julia "Par kya koi problem hai agar koi humein kiss karte hue dekh le?"
    show ep5 juliaroof_014 with d
    simon "Nahi, bilkul nahi."
    simon "Main bas dhyan apni taraf nahi khinchna chahta."
    show ep5 juliaroof_013 with d
    julia "Samjh gayi. Shayad hamare liye neeche chalna hi behtar hoga."
    julia "Asal mein, der ho rahi hai. Mujhe lagta hai ab mujhe chalna chahiye."
    julia "Meri mom ko pata bhi nahi hai ki main yahan hun."
    julia "Campus mein milte hain?"
    show ep5 juliaroof_018 with d
    simon "Bilkul."
    show ep5 juliaroof_019 with wipeup
    simon "(Lagta hai aaj maine sab kharaab kar diya.)"
    show ep5 juliaroof_020 with d
    simon "(Jise main jaanta tha, sab chale gaye.)"
    simon "(Mujhe wapas party mein chale jana chahiye, thodi aur peeni chahiye, aur naye logon se milna chahiye.)"
    show ep5 juliaroof_021 with d
    simon "(Aakhirkar, ye ek college party hai!)"
    jump ep5_24_nextday
$ debug_other_path()
jump ep5_23_juliasex