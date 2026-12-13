define episode_4_name = _("Episode 4 - Refresh")
label ep4_01_lunch2:
    $ validate_mods()
    play music little_touch_of_heaven fadein 3 volume 0.55
    scene ep4 lunch_001 with long_fade
    sam "Oye, tum meri baat sun rahi ho kya?"
    show ep4 lunch_002 with d
    sam "Tum cleaning staff se ho kya? Woh log peeche wale room mein rehte hain."
    simon "(Shit... Mujhe pata nahi tha ki yeh yahan hoga.)"
    show ep4 lunch_004 with d
    simon "(Shayad mujhe chup rehna chahiye aur bas...)"
    lily "Sam, kaun hai yeh?" (what_italic=True)
    show ep4 lunch_005 with d
    simon "..."
    show ep4 lunch_006 with d
    lily "Oh... Tum ho, [name]."
    show ep4 lunch_007 with d
    sam "[name]? Bilkul nahi!"
    show ep4 lunch_008 with d
    sam "Fred ka beta?"
    sam "Tum toh kaafi bade ho gaye ho!"
    show ep4 lunch_009 with d
    sam "Kitna time ho gaya humein mile hue."
    sam "Shayad tumhe toh main yaad bhi nahi hounga."
    show ep4 lunch_010 with d
    sam "Mujhe bas Sam bulao."
    menu:
        "Shake his hand"(True):
            $ ep4_lunch_shake_his_hand = True
            $ player_choice("ep4_lunch_shake_his_hand:true")
            $ points_lily += 1
            show ep4 lunch_011 with d
            simon "(Toh yeh Sam hai... Iske baare mein kuch toh ajeeb hai.)"
            show ep4 lunch_012 with d
            simon "(Yeh aisi harkatein kyun kar raha hai?)"
            simon "(Yeh woh Sam nahi hai jise main janta tha.)"
            simon "(Jab hum aakhri baar mile the, tab usne...)"
            simon "(... He...)"
        "Isse haath mat milao":
            $ ep4_lunch_dont_shake_his_hand = True
            $ player_choice("ep4_lunch_dont_shake_his_hand:true")
            show ep4 lunch_013 with d
            simon "Sam..."
            show ep4 lunch_014 with d
            sam "Ah, matlab tumhe yaad hoon main."
            show ep4 lunch_015 with d
            simon "Kya mujhe yaad ho tum?"
            simon "Haan, bilkul..."
            simon "Mujhe yaad hai ki tum..."
            simon "...Tum..."
    stop music fadeout 2
    play sound_2 heartbeat_distant volume 0.5
    show ep4 lunch_016_1 with Dissolve(1)
    sam "[name]?"
    show black as ep4 with Dissolve(1.5)
    play sound body_fall volume 0.5
    pause 1
    lily "[name!u]!"
    pause 4
    lily "[name!u], UTHO!"
    pause 0.5
    stop sound_2 fadeout 4
    show ep4 lunch_017 with Dissolve(4)
    lily "[name]?"
    show ep4 lunch_018 with d
    simon "Kya hua?"
    show ep4 lunch_019 with d
    lily "Pata nahi..."
    lily "Tum bas mere ghar ke samne aaye aur fir behosh ho gaye."
    show ep4 lunch_020 with d
    simon "Oh, right. Mujhe yaad hai..."
    show ep4 lunch_021 with d
    simon "(Shayad maine hi sab kuch imagine kar liya tha.)"
    show ep4 lunch_022 with d
    simon "Mujhe laga maine aapke husband ko dekh liya tha."
    simon "Achha hai woh sach mein yahan nahi hain."
    show ep4 lunch_023 with d
    lily "[name]!"
    play music they_already_knew_it fadein 1 volume 0.3
    show ep4 lunch_024 with d
    sam "Wow... Main kuch seconds ke liye room se kya gaya, tumne meri wife ko line marni shuru kar di?"
    show ep4 lunch_025 with d
    simon "Shit."
    show ep4 lunch_026 with d
    sam "Hahaha! Tumhara chehra dekhne laayak tha!"
    sam "Relax! Main bas mazak kar raha tha."
    show ep4 lunch_027 with d
    sam "Meri Lily kisi kid ki adaon par kabhi impress nahi hogi."
    show ep4 lunch_028 with d
    pause
    show ep4 lunch_029 with d
    lily "Haah..."
    show ep4 lunch_030 with d
    lily "Excuse me, tum dono. Mujhe ready hona hai."
    show ep4 lunch_031 with d
    sam "Oh, right!"
    sam "Sun... mere sath chal, [name]."
    show ep4 lunch_031_1 with d
    sam "Toh, tumhe barbecue pasand hai?"
    show ep4 lunch_032 with d
    lily "Huh?"
    show ep4 lunch_033 with d
    lily "Yeh kya hai?"
    show ep4 lunch_034 with fade
    sam "Tum yahan aaye ho, toh tumhe hamare sath lunch join karna chahiye."
    show ep4 lunch_035 with d
    simon "(Mujhe yakeen nahi ho raha yeh wahi Sam hai jisse main pehle mila tha.)"
    simon "(Ab woh mere samne khada hokar acche husband hone ka natak kar raha hai.)"
    show ep4 lunch_036 with d
    simon "(Kyonki Lily yahan nahi hai, hum aaram se baat kar payenge.)"
    show ep4 lunch_037 with d
    simon "Sam, main kuch kehna chahta tha..."
    show ep4 lunch_038 with d
    sam "Beer loge?"
    show ep4 lunch_039 with d
    simon "Um, okay."
    show ep4 lunch_040 with d
    sam "Kehte hain bina cheers kiye peena bura luck hota hai."
    play sound wineglass volume 0.5
    show ep4 lunch_041 with d
    sam "Jab hum aakhri baar mile the, tab tum alcohol peene ki age ke bhi nahi the."
    show ep4 lunch_042 with d
    simon "Toh tumhe yaad hai."
    show ep4 lunch_043 with d
    sam "Haan, bilkul yaad hai."
    show ep4 lunch_044 with d
    sam "Us waqt jo tamasha tumhe dekhna pada, uske liye sorry."
    show ep4 lunch_045 with d
    simon "Oh, ab yaad aa raha hai tumhe?"
    show ep4 lunch_046 with d
    sam "Haan, aa raha hai. Woh mera sabse proud moment toh nahi tha."
    sam "Woh sach mein mera best roop nahi tha."
    show ep4 lunch_047 with d
    sam "Aur jahan tak tumhare father ki baat hai... Well, woh..."
    show ep4 lunch2_001 with d
    simon "Mujhe pata hai ki jo kuch mere father ke saath hua, usme tumhara bhi haath tha."
    show ep4 lunch2_002 with d
    sam "Acha aisa kya?"
    sam "Aur tumhe kya lagta hai ki tumhe kya pata hai?"
    show ep4 lunch2_003 with d
    simon "Chahe tumhe mere accident ke baare mein pata ho aur memory loss ke baare mein suna ho, par mujhe ab cheezein yaad aa rahi hain."
    show ep4 lunch2_004 with d
    simon "Jaise ki hum aakhri baar kab mile the."
    simon "Mujhe yaad hai tumne kya kiya tha."
    show ep4 lunch2_005 with d
    simon "Aur mujhe yeh bhi pata hai ki tumne, Lily aur Susan ne milke mere father ke saath kuch kiya tha."
    simon "Phir, tum sabne jo bhi kiya, uske baad woh gayab ho gaye."
    show ep4 lunch2_006 with d
    sam "Aisi baat hai kya?"
    sam "Aur yeh sab tumhe kisne bataya? Kya meri Lily ne?"
    show ep4 lunch2_007 with d
    simon "Nahi..."
    show ep4 lunch2_008 with medium_fade
    simon "Maine..." (what_italic=True)
    show ep4 lunch2_009 with d
    simon "...maine un dono ko baat karte hue sun liya tha." (what_italic=True)
    show ep4 lunch2_010 with d
    lily "(Oho...)"
    show ep4 lunch2_011 with medium_fade
    sam "Sachi...? Tum unki baatein chupke se sun rahe the?"
    show ep4 lunch2_012 with d
    simon "Yeah..."
    show ep4 lunch2_013 with d
    simon "Par baat ye nahi hai!"
    show ep4 lunch2_014 with d
    sam "Nahi, nahi. Mujhe lagta hai yehi important hai."
    show ep4 lunch2_015 with d
    sam "Tum kaafi smart ladke lagte ho, champ."
    sam "Tumhare jaise kids kuch cheezon mein acche hote hain, ye toh main maanunga."
    show ep4 lunch2_016 with d
    sam "Jaise ye grill hi dekh lo. Mujhse ye fix hi nahi ho rahi."
    sam "Main in sab kaam mein ekdum bekaar hu."
    show ep4 lunch2_017 with d
    sam "Is ghar mein aisi bahut si cheezein hain jo mujhe theek karni hain."
    show ep4 lunch2_018 with d
    simon "Tum kehna kya chahte ho?"
    show ep4 lunch2_019 with d
    sam "Mazedaar baat ye hai..."
    sam "Jab main ghar aaya toh dekha ki sink already theek ho chuka tha."
    sam "Meri Lily ne bataya ki ye sab tumne kiya tha."
    show ep4 lunch2_020 with d
    sam "Aur ab tum mujhe bata rahe ho ki tumne use aur Susan ko baat karte hue sun liya."
    sam "Jab main ghar par nahi tha, tab tumne kaafi time spend kiya meri wife ke sath."
    show ep4 lunch2_021 with d
    sam "Hah!"
    show ep4 lunch2_022 with d
    sam "Main samajhta hu. Sach mein."
    sam "Main bhi tumhari age ka tha."
    sam "Aur mujhe bhi badi umar ki auratein pasand thin."
    show ep4 lunch2_023 with d
    sam "Par ek hi nazar mein main samajh gaya hu ki tumme woh baat nahi hai jo unhe pasand aaye."
    show ep4 lunch2_024 with d
    sam "Tum kuch nahi ho."
    show ep4 lunch2_025 with d
    sam "Bilkul apne baap ki tarah."
    play sound slap volume 2
    show ep4 lunch2_026 with hpunch
    simon "Tumne kya kaha abhi?"
    show ep4 lunch2_027 with d
    sam "Uski bhi nazar Lily par hi thi."
    sam "Woh hot hai. Main samajhta hu."
    show ep4 lunch2_028 with d
    sam "Par usne kabhi tumhare baap ko bhaav nahi diya, aur na hi woh tumhe koi bhaav degi."
    sam "Baap pe gaya hai bilkul, hai na?"
    show ep4 lunch2_029 with d
    simon "Tumhe pata hai, Sam...?"
    menu:
        "Maine tumhari biwi ko choda hai":
            $ ep4_lunch2_i_fucked_your_wife = True
            $ player_choice("ep4_lunch2_i_fucked_your_wife:true")
            $ points_lily -= 1
            show ep4 lunch_065 with d
            simon "Mujhe Lily se baat karne aana tha, toh maine socha tumhare kuch chhoote hue kaam main poore kar deta hu..."
            show ep4 lunch_066 with d
            simon "... jaise tumhara sink theek karna aur tumhari biwi ko chodna."
            play sound punch_miss 
            show ep4 lunch_067 with hpunch
            sam "MADARCHOD KAHIN KE!"
            play sound body_fall volume 0.5
            show ep4 lunch_068 with vpunch
            simon "(Kaisa laga?)"
            show ep4 lunch_069 with d
            simon "(Oh, fuck.)"
            show ep4 lunch_070 with d
            lily "SAM!"
            show ep4 lunch2_030 with d
            lily "Bas karo! Tum dono!"
            show ep4 lunch2_031 with d
            simon "Lily, main-"
            show ep4 lunch2_032 with d
            lily "Please, [name]."
            lily "Ek word aur nahi."
            show ep4 lunch2_033 with d
            lily "Ye sab... ek mistake thi."
            lily "In sab ki koi zaroorat nahi thi."
            show ep4 lunch2_034 with d
            lily "Mujhe lagta hai ki tumhare liye koi doosri jagah dhoondna behtar hoga, [name]."
            lily "Jitni jaldi ho sake tum yahan se shift ho jao, wahi sabse best hoga."
            show ep4 lunch2_035 with d
            lily "Tumhe itna close aane dena meri galti thi."
            show ep4 lunch2_036 with d
            simon "Ek galti?"
            show ep4 lunch2_037 with d
            simon "Tum theek keh rahi ho. Galti toh tumne hi ki thi, Lily."
            simon "Par us galti ka mujhse koi lena-dena nahi tha."
            show ep4 lunch2_038 with d
            lily "[name]..."
            show ep4 lunch2_039 with d
            lily "Main koi aur jagah dhoond sakti hu tumhare rehne ke liye agar tum -"
            show ep4 lunch2_040 with d
            simon "Is baare mein mat socho."
            show ep4 lunch2_041 with d
            simon "Main khud sambhal lunga ye sab."
            simon "Jaise main hamesha karta aaya hu."
            stop music fadeout 2
            show ep4 lunch2_042 with d
            simon "Main khud hi chala jaunga."
            show ep4 lunch2_043 with d
            lily "[name]..."
            show black as ep4 with fade
        "It's you she doesn't give a shit about"(True):
            $ ep4_lunch2_its_you_who_is_shit = True
            $ player_choice("ep4_lunch2_its_you_who_is_shit:true")
            $ points_lily += 1
            show ep4 lunch2_044 with d
            simon "Kam se kam main andha toh nahi hu."
            show ep4 lunch2_045 with d
            simon "Tumhari biwi kitni acchi hai, par tum use kho rahi ho kyunki tumhe apne aage ki cheezein dikh hi nahi rahi."
            show ep4 lunch2_046 with d
            simon "Ho sakta hai tum theek keh rahe ho aur mere paas woh sab na ho jo tumhare paas hai."
            simon "Par mujhe lagta hai aise rehna behtar hai bajaye iske ki bilkul andhe ban kar raho."
            show ep4 lunch2_047 with d
            sam "Sale chote kamine..."
            show ep4 lunch2_048 with d
            sam "Tum kis se baat kar rahi ho samajh bhi rahi ho?"
            show ep4 lunch2_049 with d
            lily "Sam!"
            show ep4 lunch2_050 with d
            lily "Use abhi ke abhi chodo!"
            show ep4 lunch2_051 with d
            sam "Kya? Tum ab is chote se bachhe ko bachha rahe ho?"
            show ep4 lunch2_052 with d
            lily "Woh galat nahi keh raha, Sam."
            lily "Aur usne aisi koi baat nahi ki jisse bura lage."
            show ep4 lunch2_053 with d
            lily "Wahin dusri taraf, tumhare paas is ladke ke liye sirf buri baatein hi hain."
            show ep4 lunch2_054 with d
            lily "Woh tumse kahin zyada behtar insaan hai."
            show ep4 lunch2_055 with d
            sam "Acha ji?"
            show ep4 lunch2_056 with d
            sam "Agar woh itna hi bada mard hai, toh khud apne bills kyun nahi bharta, hein?"
            sam "Kaisa rahega yeh?"
            show ep4 lunch2_057 with d
            sam "Kyun na tum apne liye koi alag jagah dhoond lo?"
            show ep4 lunch2_058 with d
            simon "Kya? Woh mujhe aise nahi nikal sakta!"
            show ep4 lunch2_059 with d
            lily "Asal mein... Sam ne hi ye building kharid li hai... Ab ye usi ki hai."
            show ep4 lunch2_060 with d
            simon "Kya?"
            show ep4 lunch2_061 with d
            lily "Main... main tumhari koi madad nahi kar sakti, [name]."
            show ep4 lunch2_062 with d
            simon "Damn it!"
            show ep4 lunch2_063 with d
            sam "Niklo yahan se, chutiye."
            show ep4 lunch2_064 with d
            lily "Mujhe lagta hai tumhe chale jana chahiye."
            lily "Main kuch sochne ki koshish karti hu."
            show ep4 lunch2_065 with d
            sam "Kuch nahi kar paogi tum."
            stop music fadeout 2
            show ep4 lunch2_066 with d
            lily "[name]... Bas chale jao."
            show ep4 lunch2_067 with d
            simon "Sahi hai, fuck..."
            show black as ep4 with fade
    play music you_cant_stop_me fadein 4 volume 0.3
    show black as ep4 with None
    show oppaiman_presents with medium_fade
    pause 2
    scene black as ep4 with medium_fade
    show black_screen as ep4 with d
    show ep4 titlecard with None
    $ on_screen_translation(episode_4_name, interact=False)
    pause 4
    $ on_screen_translation(episode_4_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_4_name, interact=False)
    pause 4
    jump ep4_02_phonemom