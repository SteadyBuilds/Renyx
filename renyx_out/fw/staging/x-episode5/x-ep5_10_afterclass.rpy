label ep5_10_afterclass:
    play sound door_heavy volume 0.4
    play music fireside_chat fadein 3 volume 0.3
    show ep5 afterclass_001 with wipeleft
    dylan "Kya chal raha hai, bro?"
    show ep5 afterclass_002 with d
    simon "Oh. Hey, Dylan. Tum yahin ho abhi tak."
    show ep5 afterclass_003 with d
    simon "Mujhe laga tha un ladkiyon ke peeche bhaag gaya hoga."
    show ep5 afterclass_004 with d
    dylan "Jaane toh wala tha, par tumhe uske sath akele nahi chhodna chahta tha."
    show ep5 afterclass_005 with d
    simon "Wait karne ke liye thanks."
    show ep5 afterclass_006 with d
    dylan "Tumhe pata hai... Pichle sem usne mujhe bola tha ki woh mere liye cheezein tough karne wali hai."
    show ep5 afterclass_007 with d
    dylan "Mujhe laga tha mere dick ki baat kar rahi hai."
    show ep5 afterclass_008 with d
    simon "Yeh kya...?"
    show ep5 afterclass_009 with d
    dylan "Par ab samajh aaya ki uska matlab kya tha."
    dylan "Mujhe pata hi nahi tha ki woh mere baare mein aisa sochti hai."
    if choice_made('ep5_universityclass_defend_dylan'):
        show ep5 afterclass_010 with d
        dylan "Sahi hai ki tum ho mere paas, bro."
        dylan "Tumne mere liye usse muh tod jawab diya."
        show ep5 afterclass_011 with d
        simon "Main apne bro ke baare mein waisi baatein sun hi nahi sakta tha."
        show ep5 afterclass_012 with d
        dylan "Bro..."
        show ep5 afterclass_013 with d
        dylan "Chalo... kam se kam is baar hum sath mein fail toh honge!"
        show ep5 afterclass_014 with d
        simon "Ye kya tha?"
        show ep5 afterclass_015 with d
        dylan "Chalo, bro! Humein un ladkiyon ko dhundhna hai!"
    else:
        show ep5 afterclass_016 with d
        dylan "Tumne bilkul theek kiya."
        dylan "Warna woh mere jaisi tumhare peeche bhi padi rehti."
        show ep5 afterclass_017 with d
        dylan "Fir bhi... Mujhe tumse thodi aur ummeed thi."
        show ep5 afterclass_018 with d
        simon "Well, maine bas -"
        show ep5 afterclass_019 with d
        dylan "Tumne bas apna bachav kiya."
        dylan "Koi baat nahi."
        show ep5 afterclass_020 with d
        dylan "Chalo yaar. Humein un ladkiyon ko dhundhna hai."
        show ep5 afterclass_021 with d
        dylan "Tum is baar ek bro ki help kar sakte ho."
        show ep5 afterclass_022 with d
        simon "Dylan..."
        show ep5 afterclass_023 with d
        dylan "Chalo bhi!"
    $ debug_other_paths()
    show ep5 afterclass_024 with wipedown
    simon "Okay. Woh log kis taraf gaye?"
    show ep5 afterclass_025 with d
    dylan "Mujhe lagta hai woh..."
    show ep5 afterclass_026 with d
    dylan "Oh, woh toh wahin samne hain!"
    stop music fadeout 5
    show ep5 afterclass_027 with d
    simon "Ah. Ab hum unhe achhe se dekh sakte hain!"
    show ep5 afterclass_028 with d
    dylan "Sahi hai!"
    dylan "Main pehle us blondie ka face nahi dekh paaya tha."
    play music sunny_days volume 0.4
    show ep5 afterclass_029 with d
    simon "Kaafi pretty lag rahi hai."
    simon "Mujhe yaad dila rahi hai..."
    show ep5 afterclass_030 with d
    simon "... Angela?!"
    show ep5 afterclass_031 with d
    angela "Hmm?"
    show ep5 afterclass_032 with d
    angela "[name], kya yeh tum ho?"
    show ep5 afterclass_033 with d
    angela "Hey! Dylan bhi yahin hai."
    show ep5 afterclass_034 with d
    simon "Hey, Angela. Mujhe pata nahi tha ki tum bhi yahin college mein ho."
    show ep5 afterclass_035 with d
    angela "Strippers bhi padh sakti hain!"
    show ep5 afterclass_036 with d
    simon "Umm..."
    show ep5 afterclass_037 with d
    angela "Oh, relax karo! Yeh koi secret nahi hai!"
    show ep5 afterclass_038 with d
    angela "*Whispers.* Secret yeh hai ki main yahan apne night club ke liye girls hire karne aati hu."
    show ep5 afterclass_039 with d
    simon "Tum kya karti ho?!"
    show ep5 afterclass_040 with d
    angela "Main job deti hu!"
    show ep5 afterclass_041 with d
    dylan "Nice." (what_bold=True)
    show ep5 afterclass_042 with d
    angela "Hum apna club bada karne ka soch rahe hain, toh hame aur girls chahiye hongi."
    show ep5 afterclass_043 with d
    angela "Main tumhe apni pehli candidate se milati hu."
    show ep5 afterclass_044 with d
    angela "Gabby!"
    show ep5 afterclass_045 with d
    gabby "Hey. Kya chal raha hai, dosto?"
    show ep5 afterclass_046 with d
    angela "Isme bahut saari khoobiyaan hain, jinme se kuch tum jaldi hi jaan jaoge."
    show ep5 afterclass_047 with d
    simon "Mujhe laga tha tum aur Devilla milke woh good cop/bad cop style chalaati ho."
    simon "The Station mein Gabby kis tarah ki cop banegi?"
    show ep5 afterclass_048 with d
    angela "Ah. Well, hum log actually ek naya naam rakhne ka soch rahe hain!"
    angela "Apne badhne ke plans ke sath, ab club ka naam The Station nahi rahega. Ab hum hone wale hain..."
    show ep5 afterclass_049 with d
    angela "The Hell Angels!"
    show ep5 afterclass_050 with d
    dylan "Good, good, bahut sahi!" (what_bold=True)
    show ep5 afterclass_051 with d
    simon "Toh... tum log wahan kis tarah ka kaam karne wale ho?"
    show ep5 afterclass_052 with d
    gabby "Har tarah ke kaam... I guess?"
    show ep5 afterclass_053 with d
    gabby "Actually, Angela ne bola hai ki mujhe yahin se start karna padega."
    gabby "Sach baat toh ye hai ki abhi tak mera koi client nahi hai."
    show ep5 afterclass_054 with d
    angela "Tum iski help kyun nahi karte, [name]?"
    show ep5 afterclass_055 with d
    simon "Iski help? Kaise?"
    show ep5 afterclass_056 with d
    angela "Well, tum dono ki freshmen classes saath mein hi hoti hain, right?"
    angela "Bas isse thodi baat kar lo..."
    show ep5 afterclass_057 with hpunch
    simon "Yahin campus mein? Really?!"
    show ep5 afterclass_058 with d
    angela "Oh, [name]. Tum bhi na bade silly ho."
    show ep5 afterclass_059 with d
    angela "Hum log bahut tarah ki cheezein offer karte hain!"
    angela "Har cheez woh nahi hoti jo tumne The Test ke time dekhi thi."
    angela "Ye sach mein bas tumse ek normal chat karne wali hai."
    show ep5 afterclass_060 with d
    gabby "Hamari agali class ethics ki hai."
    gabby "Jitna maine suna hai, baat-cheet karne ke liye woh best jagah hai."
    show ep5 afterclass_061 with d
    simon "Well, isme mujhe koi problem nahi lagti."
    show ep5 afterclass_062 with d
    simon "Dylan?"
    show ep5 afterclass_063 with d
    dylan "Meri actually abhi koi doosri class hai." (what_bold=True)
    dylan "Par tumhe good luck." (what_bold=True)
    show ep5 afterclass_064 with d
    simon "Baad mein milte hain phir, Dylan."
    show ep5 afterclass_065 with d
    simon "Tumhe bhi, Angela!"
    show ep5 afterclass_066 with d
    angela "Bye-bye!"
    show ep5 afterclass_067 with d
    gabby "Toh..."
    show ep5 afterclass_068 with d
    gabby "Tum [name] ho na?"
    show ep5 afterclass_069 with d
    simon "Haan. Aur tum Gabby ho?"
    show ep5 afterclass_070 with d
    gabby "Gabriela actually. Par tum mujhe Gabby bula sakte ho."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep5 afterclass_071 with d
        simon "Mujhe yaad hai tum kal bhi wahin thi."
        show ep5 afterclass_072 with d
        gabby "Tumne ek ajeeb si cap pehni thi. Meri nazar wahi atak gayi thi."
        show ep5 afterclass_073 with d
        gabby "Mujhe laga tha thoda ajeeb hoga, par tum use bohot confidence se pehne hue the..."
        show ep5 afterclass_074 with d
        gabby "Wo thoda sexy bhi lag raha tha."
        show ep5 afterclass_075 with d
        simon "Wow..."
        show ep5 afterclass_076 with d
        simon "Thanks."
    $ debug_other_path()
    jump ep5_11_gabbyclass