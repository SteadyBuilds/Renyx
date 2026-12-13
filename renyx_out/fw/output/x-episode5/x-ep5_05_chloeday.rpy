label ep5_05_chloeday:
    show black as ep5 with Dissolve(1)
    pause 1
    play music hard_wired fadein 2 volume 0.3
    show ep5 chloeday_001 with Dissolve(2)
    chloe "[name]?"
    show black as ep5 with fast_fade
    pause 0
    show ep5 chloeday_002 with Dissolve(1)
    simon "K-kya...?"
    show ep5 chloeday_003 with d
    simon "Oh. Good morning, Chloe."
    simon "Tum subah-subah jaldi uth gayi."
    show ep5 chloeday_004 with d
    chloe "Haan, aur mujhe abhi bhi shock lag raha hai ki tum yahan aate hi seedha so gaye the."
    show ep5 chloeday_005 with d
    chloe "Lagta hai ek sath bahut kuch process karna pad gaya hoga tumhe."
    show ep5 chloeday_006 with d
    chloe "Tumhara dimaag bilkul hang ho gaya hoga."
    show ep5 chloeday_007 with d
    simon "Shayad wahi hua hoga."
    simon "Humein theek se baat karne ka mauka hi kahan mila."
    show ep5 chloeday_008 with d
    simon "Uske liye sorry."
    show ep5 chloeday_009 with d
    chloe "Theek hai. Tum bahut thake hue lag rahe the."
    show ep5 chloeday_010 with d
    chloe "Toh, toh breakfast?"
    show ep5 chloeday_011 with d
    simon "Oooh. Ye toh kaafi accha lag raha hai."
    show ep5 chloeday_012 with d
    chloe "Maine apne special guest ke liye best try kiya hai."
    show ep5 chloeday_013 with d
    simon "Thanks, Chloe."
    simon "Main ummeed karta hu ki main tumhe zyada pareshan nahi kar raha hu."
    show ep5 chloeday_013_2 with d
    chloe "Bilkul nahi!"
    show ep5 chloeday_014 with d
    chloe "Idhar dekho."
    chloe "Tumhe kuch khana chahiye."
    show ep5 chloeday_015 with d
    chloe "Main jaldi uth gayi thi, toh socha breakfast bana deti hu."
    chloe "Phir maine thodi research bhi ki."
    show ep5 chloeday_016 with d
    simon "Wow, tumhe ye sab karne ki zaroorat nahi thi."
    simon "Par thank you."
    show ep5 chloeday_017 with d
    chloe "Ye toh main kar hi sakti thi."
    show ep5 chloeday_018 with d
    chloe "Jab se wo bhaloo wala hadsa hua hai, tab se mere andar ek ajeeb sa feel ho raha hai."
    show ep5 chloeday_019 with d
    chloe "Pehle wo scary tha, phir funny laga, aur ab... well..."
    if choice_made('ep4_university_its_fine'):
        show ep5 chloeday_020 with d
        simon "Hum is baare mein pehle bhi baat kar chuke hain."
        simon "Sab theek hai."
        show ep5 chloeday_021 with d
        chloe "Pata hai, par..."
    show ep5 chloeday_022 with d
    simon "(Lagta hai isne ek pal bhi neend nahi li.)"
    simon "(Poori raat isi baare mein soch rahi hogi.)"
    show ep5 chloeday_023 with d
    chloe "Us sab ke baad, mujhe kisi cheez par dhyan dena zaroori laga."
    chloe "Toh maine apni chhan-been phir se shuru ki."
    play sound keyboard
    show ep5 chloeday_024 with d
    chloe "Par kuch fayda nahi hua."
    chloe "Is Emily ladki ka online koi record hi nahi hai."
    show ep5 chloeday_025 with d
    chloe "Par ye dekho."
    show ep5 chloeday_026 with d
    simon "Kya hai ye?"
    show ep5 chloeday_027 with d
    chloe "Ye charity party ki guest list hai."
    show ep5 chloeday_028 with d
    chloe "Aur dekho ismein kiska naam hai."
    show ep5 chloeday_029 with d
    simon "Emily."
    show ep5 chloeday_030 with d
    simon "Ruko, yeh tumhe kahan se mili?"
    show ep5 chloeday_031 with d
    chloe "Main ek achi investigator hu, yaad hai na?"
    show ep5 chloeday_032 with d
    simon "Sahi mein ho."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep5 chloeday_033 with d
        simon "Alyssa ka dance group bhi is list mein hai."
        show ep5 chloeday_034 with d
        simon "Main unke sath wahan jaunga aur apne dad ke baare mein pata lagaunga."
        show ep5 chloeday_035 with d
        chloe "Wow, toh ab tum hamare andar ke khabri ban gaye ho!"
        chloe "Kitna exciting hai!"
        show ep5 chloeday_036 with d
        simon "Umeed hai kaam kare."
    else:
        show ep5 chloeday_037 with d
        simon "Kya koi tarika hai ki tum mujhe bhi us list mein dal sako?"
        show ep5 chloeday_038 with d
        chloe "Um... Main koshish kar sakti hu."
        chloe "Par yeh aasan nahi hoga."
        chloe "Susan ke paas shayad ek printed list hogi, aur wohi official wali hogi."
        show ep5 chloeday_039 with d
        chloe "Agar tum woh list arrange kar sake, toh shayad main tumhari help kar sakti hu."
        if not (not choice_made('ep2_sue_stop') and not choice_made_skip_debug('ep4_susanhome_suespy1') and not choice_made_skip_debug('ep4_susanhome_suespy2')):
            show ep5 chloeday_040 with d
            simon "Main Sue se baat karke dekh sakta hu."
            simon "Shayad woh help kar sake."
            show ep5 chloeday_041 with d
            chloe "Yeh toh sahi rahega!"
        else:
            if choice_made ('ep4_susanhome_accept_the_job'):
                show ep5 chloeday_040 with d
                simon "Susan ne mujhe party wale din ek delivery karne ko kaha hai, toh mujhe wahan waise bhi jana padega. Shayad wahan mujhe kuch mil jaye?"
                show ep5 chloeday_041 with d
                chloe "Sahi plan lag raha hai!"
            else:
                show ep5 chloeday_042 with d
                simon "Pata nahi... Mera aur Sue ka abhi kuch theek scene nahi chal raha hai."
                simon "Aur mujhe nahi lagta Susan mera chehra bhi dekhna chahegi."
                show ep5 chloeday_043 with d
                chloe "Main samajh gayi."
                chloe "Fir theek hai, main dekhti hu kya kar sakti hu."
            $ debug_other_path()
        $ debug_other_path()
    $ debug_other_path()
    show ep5 chloeday_044 with d
    simon "Waise, lagta hai ab humein class ke liye chalna chahiye, hai na?"
    show ep5 chloeday_045 with d
    chloe "Oh, right!"
    show ep5 chloeday_046 with d
    chloe "Tumhe pata hai na yahan se wahan kaise jana hai?"
    chloe "Main tumse baad mein milti hu."
    show ep5 chloeday_047 with d
    simon "Haan. Sahi hai."
    simon "Baad mein milte hain, Chloe."
    jump ep5_08_universitydylan