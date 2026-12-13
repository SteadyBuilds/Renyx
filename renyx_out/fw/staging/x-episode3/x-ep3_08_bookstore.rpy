label ep3_08_bookstore:
    play music new_again fadein 2 volume 0.3
    show ep3 sat_bookstore_001 with fade
    simon "Tum aisi baatein sabko thodi bol sakte ho ki koi bhalu azaad ghum raha hai!"
    show ep3 sat_bookstore_002 with d
    simon "Par, uh, tumne sach mein bhalu dekha bhi tha kya?"
    show ep3 sat_bookstore_003 with d
    dylan "Nahi yaar, uska koi naam-o-nishaan nahi tha."
    dylan "Mujhe abhi yaad aaya ki aaj bookstore mein koi event hai."
    dylan "Achha hua wahan se nikalne se pehle mujhe yaad aa gaya."
    show ep3 sat_bookstore_004 with d
    dylan "Chloe bhi wahin hogi, agar tumne abhi tak usse baat nahi ki hai toh."
    show ep3 sat_bookstore_005 with d
    dylan "Oh, dekho shaitaan ka naam liya aur shaitaan hazir."
    show ep3 sat_bookstore_005_1 with d
    pause
    show ep3 sat_bookstore_006 with d
    simon "Ye yahan akele akele kya kar rahi hai?"
    show ep3 sat_bookstore_006_1 with d
    dylan "Kuch bura ho gaya kya?"
    show ep3 sat_bookstore_007 with d
    simon "Chalo uske paas chalte hain."
    show ep3 sat_bookstore_008 with wipeleft
    dylan "Hello, Chloe!" (what_bold=True)
    show ep3 sat_bookstore_009 with d
    chloe "Oh. Hi, guys."
    show ep3 sat_bookstore_010 with d
    simon "Sab theek hai na, Chloe?"
    show ep3 sat_bookstore_011 with d
    chloe "Haan, haan. Sab theek hai."
    show ep3 sat_bookstore_012 with d
    simon "Kya hua? Wo signed copy nahi mili jo tumhe chahiye thi?"
    show ep3 sat_bookstore_013 with d
    chloe "Mil gaya tha. Problem ye hai ki ye mera last autograph hone wala hai."
    show ep3 sat_bookstore_010 with d
    simon "Wo kaise?"
    show ep3 sat_bookstore_013 with d
    chloe "Author ne is event ko use karke announce kiya ki wo retire ho rahe hain."
    chloe "Mujhe uski detective series sach mein bahut pasand thi. Aur ab wo khatam ho gayi."
    show ep3 sat_bookstore_014 with d
    dylan "Toh tumhari favorite detective series khatam ho gayi? Tum apni khud ki detective story kyun nahi likh leti?" (what_bold=True)
    show ep3 sat_bookstore_015 with d
    chloe "Main? Ek lekhika? Hmm..."
    chloe "Main ye toh nahi kahungi ki ye khayal mere dimag mein kabhi nahi aaya, par..."
    show ep3 sat_bookstore_016 with d
    chloe "Tumhe kya lagta hai, [name]?"
    menu:
        "Sounds good to me"(True):
            $ ep3_08_bookstore_good_idea = True
            $ points_chloe += 1
            $ player_choice("ep3_08_bookstore_good_idea:true")
            show ep3 sat_bookstore_017 with d
            simon "Mujhe lagta hai ye ek mast idea hai!"
            simon "Books ke liye tumhara shauk pehle se hi itna tagda hai, toh mujhe lagta hai tum ek shandar writer ban sakte ho!"
            show ep3 sat_bookstore_018 with d
            dylan "Main agree karta hu! Tumhe ek Russian spy pe suspense novel likhna chahiye!" (what_bold=True)
            show ep3 sat_bookstore_019 with d
            simon "Haan... Ya fir, matlab, kuch bhi aur..."
            show ep3 sat_bookstore_020 with d
            chloe "Definitely kuch aur!"
            chloe "Par main tumhara idea dhyan mein rakhungi, Dylan."
        "Bakwas idea.":
            $ ep3_08_bookstore_bad_ideia = True
            $ player_choice("ep3_08_bookstore_bad_ideia:true")
            show ep3 sat_bookstore_021 with d
            simon "Shayad ye sabse best idea nahi hai."
            simon "Writer banna sach mein bahut mushkil hai, aur jab tak tum famous na ho jao, isme paise nahi milte."
            show ep3 sat_bookstore_022 with d
            chloe "Tum theek keh rahe ho. Mujhe nahi lagta main ek acchi writer ban paungi."
            show ep3 sat_bookstore_023 with d
            dylan "(Bro...)"
    show ep3 sat_bookstore_024 with d
    dylan "Waise, tum writer bano ya na bano, apne adventures khud jee sakte ho." (what_bold=True)
    show ep3 sat_bookstore_025 with d
    simon "Mysteries toh har jagah hoti hain."
    show ep3 sat_bookstore_026 with d
    chloe "Mujhe pehle se ek raaz pata hai jis par hum kaam kar sakte hain."
    show ep3 sat_bookstore_027 with d
    dylan "Sahi hai! Tum pichle din apni boss ke ghar gaye the na?" (what_bold=True)
    show ep3 sat_bookstore_028 with d
    simon "Main wahan dobara bilkul nahi jaane wala!"
    show ep3 sat_bookstore_029 with d
    dylan "Toh fir door se us jagah par nazar rakhne ka kya scene hai?" (what_bold=True)
    dylan "Tumhe isse koi problem nahi hogi na?" (what_bold=True)
    show ep3 sat_bookstore_030 with d
    simon "Main, uh... Kya?"
    show ep3 sat_bookstore_031 with d
    chloe "Tum kisi police ki chup kar nazar rakhne jaisa kuch karne ki baat kar rahe ho?"
    chloe "Main apne doorbeen aur notebook saath la sakti hu!"
    show ep3 sat_bookstore_032 with d
    chloe "Agar hum raat ke andhere mein ye karein, toh andhere ka fayda utha kar hum chup chup kar reh sakte hain."
    chloe "Obviously, us case mein ek black car perfect hoti."
    show ep3 sat_bookstore_033 with d
    pause
    show ep3 sat_bookstore_034 with d
    simon "Tumhe ye sab kaise pata hai?"
    show ep3 sat_bookstore_035 with d
    chloe "Hum us par door se nazar rakh sakte hain, uske har move ko dekh sakte hain."
    chloe "Shayad choron ki tarah black kapde pehn kar..."
    show ep3 sat_bookstore_036 with d
    dylan "Um... Chloe?" (what_bold=True)
    show ep3 sat_bookstore_037 with d
    chloe "Oh! Lagta hai main kuch zyaada hi beh gyi!"
    show ep3 sat_bookstore_038 with d
    simon "(Aisa lag raha tha jaise bas behne se kuch zyaada ho raha ho...)"
    show ep3 sat_bookstore_039 with d
    simon "(... Yeh normal excitement se kaafi aage ki cheez thi.)"
    simon "(Mujhe laga tha Chloe, baaki sabse alag, is idea ke against hogi.)"
    show ep3 sat_bookstore_040 with d
    simon "Kya yeh thoda... illegal nahi hai?"
    show ep3 sat_bookstore_041 with d
    chloe "Zaroori nahi hai. Theory mein dekha jaye toh hum bas unke ghar ke paas ghum rahe honge."
    show ep3 sat_bookstore_040 with d
    simon "Waise bhi wahan kya dhoondne ki soch rahi ho?"
    show ep3 sat_bookstore_041 with d
    chloe "Pata nahi..."
    show ep3 sat_bookstore_042 with d
    chloe "Par mujhe lagta hai ki mujhe sach mein iski zaroorat hai."
    show ep3 sat_bookstore_043 with d
    simon "(Mujhe lag raha hai iske itna excited hone ke peeche koi wajah hai.)"
    simon "(Lagta hai ise in raazon mein sach mein bahut interest hai.)"
    show ep3 sat_bookstore_044 with d
    simon "Theek hai. Main bhi saath hu. Par wahan bas ek quick chakkar lagakar jaldi se nikal lenge."
    show ep3 sat_bookstore_045 with d
    chloe "Done!"
    show ep3 sat_bookstore_046 with d
    dylan "Maine tumhe pehle hi bola tha, mere saath ghumna ek alag hi mazaa hoga." (what_bold=True)
    jump ep3_09_simonroom