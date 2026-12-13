label ep5_27_chase:
    play music mystical_tension volume 0.35 if_changed
    show ep5 chase_001 with wiperight
    simon "(Mujhe lagta hai Susan ko mere baare mein pata chal gaya hai.)"
    simon "(Thoda smart banna padega.)"
    show ep5 chase_002 with d
    simon "(Mask ki wajah se thoda bachav hai, par agar woh zyada paas aayi toh mujhe pehchaan legi.)"
    simon "(Mujhe dhyan rakhna hoga ki -)"
    play sound hitting_leather volume 0.7
    show ep5 chase_003 with hpunch
    simon "Ouch!"
    simon "Sorry!"
    show ep5 chase_004 with d
    woman_customer "Nahi, galti meri hai. Tum fikar mat karo."
    woman_customer "Wow, tum kitne tense ho!"
    woman_customer "Relax karo. Koi badi baat nahi hai!"
    show ep5 chase_005 with d
    simon "(Tense...? Oh no.)"
    show ep5 chase_006 with d
    customer "Kya hua? Tumhe dekh ke lag raha hai jaise koi bhoot dekh liya ho."
    show ep5 chase_007 with d
    simon "(Shit, ye Mae hai? Ye wahi Susan ki client hai jisko maine pehle delivery di thi, hai na?)"
    show ep5 chase_006 with d
    customer "[name], kya yeh tum ho?"
    show ep5 chase_007 with d
    simon "(Ise mera naam yaad hai!)"
    show ep5 chase_008 with d
    customer "Mujhe laga hi tha ki yeh strong arms kahin dekhe hue hain!"
    customer "Maine socha nahi tha ki tum yahan miloge."
    customer "Kitni achhi surprise hai."
    show ep5 chase_009 with d
    simon "Dekho Mae. Tumse mil ke achha laga, par mujhe kuch kaam hai -"
    show ep5 chase_010 with d
    customer "Kaam? Ye toh mujhe kaam waale kapde nahi lag rahe."
    customer "Kaam ki baat yaad aayi, humari last meeting ke baad, maine Susan se tumhare baare mein pucha tha."
    customer "Usne aisa kuch nahi bataya tha ki tum yahan ho."
    show ep5 chase_011 with d
    customer "Tumne bina usko bataye chupke se entry toh nahi li, hai na?"
    show ep5 chase_012 with d
    simon "Bilkul nahi."
    show ep5 chase_011 with d
    customer "Wahi mujhe laga."
    show ep5 chase_013 with d
    customer "Toh kya tumhe koi problem nahi hogi agar tum mere sath wahan sabke samne ek drink peene chaloge?"
    show ep5 chase_014 with d
    customer "Ya firr, agar tum chaho toh hum kisi zyada private jagah par bhi ja sakte hain."
    show ep5 chase_015 with d
    simon "(Kamini!)"
    show ep5 chase_014 with d
    customer "Yeh tumhare upar hai."
    menu:
        "Mae ke sath jao":
            $ save("ep5_chase_go_with_mom")
            show ep5 chase_016 with d
            simon "Thik hai. Chalo kisi private jagah chalte hain."
            show ep5 chase_017 with d
            customer "Aah, ye party aur bhi zyada mazedaar hoti ja rahi hai!"
            customer "Chalo."
            show ep5 chase_018 with d
            sam "Suniye, Mae?"
            simon "(Holy shit.)"
            simon "(Yeh nahi yaar.)"
            show ep5 chase_019 with d
            customer "Oh, Sam! Maine tumhe wahan dekha hi nahi."
            show ep5 chase_020 with d
            sam "Susan tumhe dhoond rahi thi. Lagta hai koi zaroori kaam hai."
            customer "Achha..."
            show ep5 chase_021 with d
            customer "Mujhe lagta hai hamari baat baad mein hogi, [name]."
            customer "Main tumse baad mein milti hu."
            play sound high_heels_walk_on_wooden_floor volume 0.7
        "Uske sath mat jao":
            $ save("ep5_chase_dont_go_with_mae")
            show ep5 chase_022 with d
            simon "Main kuch nahi karne wala."
            simon "Tumhe jo karna hai karo. Mujhe koi farq nahi padta."
            show ep5 chase_023 with d
            customer "Wow. Bade tevar hain tumhare."
            customer "Mujhe pasand hai."
            show ep5 chase_024 with d
            customer "Dekhte hain tum ye attitude kab tak chala pate ho."
            show ep5 chase_025 with d
            sam "Mujhe nahi lagta tumhari pick-up line zyada kaam aayi."
            show ep5 chase_026 with d
            simon "Fuck! Sam?!"
            simon "Tum yahan kitni der se ho?"
            show ep5 chase_027 with d
            sam "Bas abhi aaya hu."
    $ debug_other_path()
    stop sound fadeout 5
    show ep5 chase_028 with d
    sam "Lagta hai tumhara ek hi type hai."
    sam "Married auratein."
    show ep5 chase_029 with d
    simon "Kya Mae married hai?"
    show ep5 chase_030 with d
    sam "Nahi."
    sam "Lekin tumhare jawaab se samajh aa gaya ki tumhe ye baat pata nahi thi."
    sam "Aur tumhe isse koi fark bhi nahi pada."
    show ep5 chase_031 with d
    sam "Kamina."
    show ep5 chase_032 with d
    simon "Sam, tum yahan kya kar rahe ho?"
    show ep5 chase_033 with d
    sam "Main yahan kya kar raha hu? Maine Susan ke sath ye event organize kiya hai."
    sam "Aur abhi main ek delivery supervise kar raha hu."
    sam "Toh main tumhari yahan public mein baj nahi raha hu, sirf isliye kyunki hum log bheed mein hain."
    show ep5 chase_034 with d
    sam "Lekin main kahunga ki tum yahan se nikal lo kyunki mera sabr khatam ho raha hai."
    show ep5 chase_035 with d
    simon "(Ek delivery? Sam kisi delivery ki dekh-rekh kyun kar raha hai?)"
    simon "(Kuch toh bohot important hoga. Mujhe check karna chahiye.)"
    show ep5 chase_032 with d
    simon "Sam, mujhe koi panga nahi lena."
    show ep5 chase_036 with d
    sam "Oh, par mujhe lena hai. Bas abhi sabke saamne nahi."
    show ep5 chase_037 with d
    emily "Boys!"
    emily "Ladai nahi!"
    show ep5 chase_038 with d
    simon "Kya? Emily?!"
    emily "Hello, [name]!"
    show ep5 chase_039 with d
    emily "Sam."
    show ep5 chase_040 with d
    simon "Emily, tum yahan kya kar rahi ho?"
    show ep5 chase_041 with d
    sam "Kya tum itne dumb ho? Woh Susan ke liye kaam karti hai, chutiya kahin ke."
    show ep5 chase_042 with d
    emily "Sam! Usse aise baat mat karo."
    show ep5 chase_043 with d
    emily "Wow, tum dono ke beech kitni negative energy hai."
    emily "Kya hua, huh?"
    show ep5 chase_044 with d
    sam "Emily, na yeh time hai aur na hi jagah is baare mein baat karne ki."
    show ep5 chase_045 with d
    simon "Haan, Emily, mujhe toh start hi mat karo..."
    show ep5 chase_043 with d
    emily "Mujhe laga tha tum dono acche dost banoge!"
    show ep5 chase_046 with d
    emily "Aakhirkar, kya ye tumhari wife, Lily hi nahi thi, jisne [name] ko room diya tha?"
    show ep5 chase_047 with d
    sam "Meri wife..."
    show ep5 chase_048 with d
    simon "(Inki shaadi ki toh waat lagi padi hai!)"
    show ep5 chase_049 with d
    emily "Aur tum, [name]? Kya tumhare father Sam ke acche dost nahi the?"
    show ep5 chase_050 with d
    simon "Dost?"
    show ep5 chase_051 with d
    emily "Tumhe lagta hai yahan Emily is baare mein kuch nahi jaanti."
    emily "Lekin woh bohot kuch jaanti hai."
    show ep5 chase_052 with d
    sam "Tum kis baare mein baat kar rahe ho?"
    play sound glasses_clink_toasting_thick volume 0.7
    show ep5 chase_053 with d
    emily "Wow, tum dono kitne tense ho."
    emily "Tum dono ko ek drink ki zaroorat hai."
    show ep5 chase_054 with d
    emily "Ta-da."
    emily "Yeh lo."
    show ep5 chase_055 with d
    simon "Oh, bhaad mein jaaye..."
    show ep5 chase_056 with d
    sam "Mmm..."
    show ep5 chase_057 with d
    sam "Mujhe iski sach mein zaroorat thi."
    show ep5 chase_058 with d
    emily "Wow, tum dono ne ek hi baar mein gatak liya!"
    show ep5 chase_057 with d
    sam "Bas yahi ek tarika hai iska dumb chehra bardasht karne ka."
    play sound door_heavy volume 0.5
    show ep5 chase_059 with d
    sam "Ab mujhe kaam par wapas jaana padega. Delivery wala aate hi hoga."
    show ep5 chase_060 with d
    simon "Main bhi tumhare saath aa raha hu!"
    sam "Tum kya bakwaas kar rahe ho?"
    stop music
    play sound tinnitus loop volume 0.05
    show ep5 chase_061 with vpunch
    sam "Ugh... Mera sir dard kar raha hai."
    play sound_2 heartbeat_distant volume 0.7 loop
    show ep5 chase_063 with d
    simon "Kuch toh... gadbad hai..."
    show ep5 chase_062 with d
    emily "Tum dono ki halat bilkul theek nahi lag rahi."
    emily "Ek kaam karo, mere saath chalo aur thoda aaram karo."
    stop music fadeout 5
    scene black with long_dissolve
    play sound_2 body_fall_mat8 volume 0.7
    pause 0.5
    play sound_2 body_fall volume 0.7
    pause 1
    stop sound fadeout 2
jump ep5_28_blackout