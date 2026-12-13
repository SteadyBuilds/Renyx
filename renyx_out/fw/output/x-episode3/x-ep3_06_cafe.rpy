label ep3_06_cafe:
    show ep3 sat_cafe_001 with long_fade
    simon "(Woh keh rahi thi ki woh kisi coffee shop mein hai... Kya ye wahi coffee shop hai...?)"
    show ep3 sat_cafe_002 with d
    simon "(Chalo, mere sawaal ka jawaab toh mil gaya.)"
    simon "(Whoa. Ye coffee shop ab kitna alag lag raha hai!)"
    simon "(Achha hua inhone change kar diya. Shayad ab aur zyada log yahan aane lagenge.)"
    simon "(Kya inhone staff mein bhi changes kiye hain...?)"
    show ep3 sat_cafe_003 with d
    play music hot_piece_for_sale volume 0.2
    simon "(Nahi. Woh bhi yahin hai...)"
    show ep3 sat_cafe_004 with d
    simon "Hello..."
    show ep3 sat_cafe_005 with d
    chloe "Hey, [name]!"
    alyssa "Hi!"
    show ep3 sat_cafe_006 with d
    simon "(Uh-oh.)"
    show ep3 sat_cafe_007 with d
    alyssa "Kya tum dono ek-dusre ko jaante ho?"
    show ep3 sat_cafe_008 with d
    chloe "Yep! Yeh wahi friend hai jiske baare mein main baat kar rahi thi!"
    chloe "Mujhe pata hi nahi tha ki tum dono ek-dusre ko jaante ho."
    show ep3 sat_cafe_009 with d
    chloe "Waise baat toh theek hai."
    chloe "Naye logon se milne ke liye coffee shop ek shaandar jagah hai."
    chloe "Naye aane wale ke liye acchi choice hai."
    show ep3 sat_cafe_010 with d
    chloe "Par waise ise kisi aur coffee shop se shuru karna chahiye tha. Ye wala toh aamtaur par khali hi rehta hai."
    show ep3 sat_cafe_011 with d
    simon "Hamesha itni samajhdaari wali baatein karti ho, Chloe!"
    show ep3 sat_cafe_012 with d
    alyssa "Haan! Ye bahut tez hai!"
    alyssa "Chloe jab bhi yahan aati hai, mujhe kitni interesting facts batati hai."
    show ep3 sat_cafe_013 with d
    simon "Mujhe pata nahi tha ki tum dono friends ho."
    show ep3 sat_cafe_014 with d
    alyssa "Oh, Chloe toh yahan ki panni customer hai."
    show ep3 sat_cafe_015 with d
    chloe "Books aur coffee ka combo hi alag hai!"
    chloe "Main bookstore jaane ke baad hamesha yahin aati hu."
    show ep3 sat_cafe_016 with d
    chloe "Socha jaye toh, humne is jagah ke alawa kabhi kahin aur baat hi nahi ki, hai na?"
    show ep3 sat_cafe_017 with d
    alyssa "Nahi, par mujhe lagta hai ki humein ye change karna chahiye!"
    show ep3 sat_cafe_018 with d
    alyssa "Aur jab tum dono pehle se friends ho, toh ye aur bhi easy ho gaya! Tum kya kehte ho, [name]?"
    menu:
        "Accept"(True):
            $ ep3_06_cafe_accept = True
            $ player_choice("ep3_06_cafe_accept:true")
            $ points_chloe += 1
            $ points_alyssa += 1
            show ep3 sat_cafe_019 with d
            simon "Oh... Yeh sunne mein kaafi achha lag raha hai."
            show ep3 sat_cafe_020 with d
            simon "Hum teeno saath mein hang out karein? Main kyon mana karunga."
            if choice_made('ep2_alyssa_kiss'):
                show ep3 sat_cafe_021 with d
                simon "(Par kya isse Alyssa ke saath cheezein awkward nahi ho jayengi?)"
                simon "(Use toh ye idea bura nahi lag raha.)"
                show ep3 sat_cafe_022 with d
                simon "(... Ya phir ye koi test hai? Mujhe mana kar dena chahiye tha kya?)"
                simon "(Ya inke dimag mein kuch aur chal raha hai?)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
            else:
                show ep3 sat_cafe_021 with d
                simon "(Ya inke dimag mein kuch aur chal raha hai?)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
                show ep3 sat_cafe_024 with d
                simon "(Khud ko sambhalo, [name]. Bas abhi par dhyan do.)"
                simon "(Baad ki baatein baad mein dekhi jayengi...)"
        "Mana kar do":
            $ ep3_06_cafe_refuse = True
            $ player_choice("ep3_06_cafe_refuse:true")
            show ep3 sat_cafe_025 with d
            simon "Uh... Woh toh abhi dekhna padega..."
            if choice_made('ep2_alyssa_kiss'):
                show ep3 sat_cafe_021 with d
                simon "(Mujhe lagta hai mana karna hi theek rahega. Aakhir kar, mere aur Alyssa ke beech kuch ho sakta hai.)"
                simon "(Jab tak main dono ko handle na kar sakun...)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
                show ep3 sat_cafe_024 with d
                simon "(Mujhe abhi aisi baatein nahi sochani chahiye. Mere paas focus karne ke liye aur bhi important cheezein hain.)"
            else:
                show ep3 sat_cafe_026 with d
                alyssa "Oh, koi baat nahi! Jaldi hi classes shuru hone wali hain toh tum waise bhi busy ho jaoge."
    show ep3 sat_cafe_027 with d
    stop music fadeout 3
    alyssa "Well, main tumhe chhod deti hoon taaki tum dono baith kar aaram se baat kar sako."
    alyssa "Agar kuch order karna ho, [name], toh mujhe bas bata dena!"
    show ep3 sat_cafe_028 with d
    simon "Thanks!"
    show ep3 sat_cafe_029 with d
    play music not_afraid_to_stay volume 0.15
    chloe "Umm... Main toh thoda fikr karne lagi thi."
    show ep3 sat_cafe_030 with d
    chloe "Tumhe ek ghante pehle yahan hona chahiye tha."
    chloe "Kuch ho gaya tha kya?"
    if choice_made('let_dylan_help'):
        show ep3 sat_cafe_031 with d
        simon "(Hmm... Dylan ne kaha tha ki mujhe uske saath honest rehna chahiye. Dekhte hain...)"
    menu:
        "Tell the truth"(True):
            $ ep3_06_cafe_tell_the_truth = True
            $ player_choice("ep3_06_cafe_tell_the_truth:true")
            $ points_chloe += 1
            show ep3 sat_cafe_032 with d
            simon "Errr... Voh... Dylan thoda problem mein fas gaya tha, toh mujhe uski help karni padi."
            show ep3 sat_cafe_033 with d
            simon "Waise thoda bahut mera bhi fault tha."
            simon "Anyway, late hone ke liye sorry."
            show ep3 sat_cafe_034 with d
            chloe "Ah, toh isliye tumhe der ho gayi!"
            chloe "Usne kuch aisa kaha tha ki voh kisi chakkar mein fasa hai, par usne kaha ki tum is baar uski help kar doge."
            show ep3 sat_cafe_035 with d
            chloe "Voh waise kuch na kuch kehta hi rehta hai, isliye main uske baare mein zyada tension nahi leti."
            chloe "Waise bhi, mujhe pata tha ki agar tum uske saath ho toh voh theek hoga."
            chloe "Late hone ki fikar mat karo!"
        "Ek story banate hain":
            $ ep3_06_cafe_make_up_a_story = True
            $ player_choice("ep3_06_cafe_make_up_a_story:true")
            show ep3 sat_cafe_036 with d
            simon "Ah, baat yeh thi ki main..."
            show ep3 sat_cafe_037 with d
            simon "Main..."
            show ep3 sat_cafe_038 with d
            simon "... Raste mein traffic mein fas gaya tha?"
            show ep3 sat_cafe_039 with d
            chloe "Oh... Matlab tum Dylan ke saath nahi the?"
            show ep3 sat_cafe_040 with d
            simon "Tumhe kaise pata chala yeh sab?!"
            show ep3 sat_cafe_041 with d
            chloe "Main ek acchi investigator hu. Yaad hai na?"
            show ep3 sat_cafe_042 with d
            chloe "Tum aur Dylan kya karte ho, usse mera koi matlab nahi."
            chloe "Par main nahi chahti ki tumhe aisa lage ki tum mujhse jhoot bol sakte ho."
            show ep3 sat_cafe_043 with d
            simon "(Oh... Shayad mujhe uske saath thoda aur honest hona chahiye tha.)"
    show ep3 sat_cafe_044 with d
    chloe "Anyway! Batao, kuch naya pata chala tumhe?"
    show ep3 sat_cafe_045 with d
    simon "Oh, right. Hum yahi sab discuss karne aaye hain."
    show ep3 sat_cafe_046 with d
    simon "Mujhe kuch yaad aaya hai jiske baare mein mujhe samajh nahi aa raha ki kya sochu."
    show ep3 sat_cafe_047 with d
    chloe "Tum theek ho na, [name]?"
    show ep3 sat_cafe_046 with d
    simon "Haan."
    simon "Bas, lagta hai ho jaunga."
    show ep3 sat_cafe_042 with d
    chloe "Jo bhi baat hai, tum mujhse share kar sakte ho."
    show ep3 sat_cafe_048 with d
    simon "Well... mujhe yaad aaya ki accident wali raat main Charlie se phone pe baat kar raha tha..."
    show ep3 sat_cafe_044 with d
    chloe "Charlie Susan ka husband tha, right?"
    simon "Wahi aadmi."
    show ep3 sat_cafe_049 with d
    chloe "Yeh toh natural hai ki tumhe accident wali raat yaad aaye."
    chloe "Toh kya tum Charlie ko acche se jaante the?"
    show ep3 sat_cafe_048 with d
    simon "Lagta toh hai ki jaanta tha."
    show ep3 sat_cafe_042 with d
    chloe "Toh tum dono kis baare mein baat kar rahe the?"
    show ep3 sat_cafe_050 with d
    simon "Mujhe pakka nahi pata."
    simon "Par main usse bahut rude tarike se baat kar raha tha."
    simon "Aur us baat ne mujhe sochne par majboor kar diya."
    show ep3 sat_cafe_051 with d
    simon "Kya woh main hi tha? Kya main ek bura insaan tha?"
    simon "Akhirkaar mujhe apne baare mein zyada pata hi kahan hai."
    if chose('points_chloe', 7):
        show ep3 sat_cafe_052 with d
        chloe "Maine tumhe zyada lambe time se nahi jaana hai..."
        chloe "Par main jaanti hu ki tum ek acche insaan ho."
        show ep3 sat_cafe_053 with d
        chloe "Main ek pal ke liye apna logical side bhool kar apne dil se bol rahi hu."
        chloe "Main feel kar sakti hu ki tum ek acche insaan ho."
        show ep3 sat_cafe_054 with d
        chloe "Isse ek detective ka andaza samajh lo!"
        show ep3 sat_cafe_055 with d
        simon "Thanks, Chloe. Isse mujhe thoda sukoon mila."
        show ep3 sat_cafe_053 with d
        chloe "Agar aisa tha bhi, toh tum pehle kya the, usse koi fark nahi padta!"
        chloe "Tum apna rasta khud bana sakte ho!"
    else:
        show ep3 sat_cafe_053 with d
        chloe "Mujhe samajh nahi aa raha ki main kya kahun..."
        chloe "Par isse koi fark nahi padta ki tum pehle kaun the, aaj tum kaun ho woh important hai."
    show ep3 sat_cafe_056 with d
    chloe "Aur waise bhi, ho sakta hai tumhein hi kuch galat yaad ho?"
    chloe "Yaadein waise bhi itni pakki nahi hotiin."
    show ep3 sat_cafe_057 with d
    chloe "Tumne pata kiya ki Susan ka us accident se koi lena-dena tha ya nahi?"
    show ep3 sat_cafe_058 with d
    simon "Sach kahun toh mujhe abhi tak kuch idea nahi hai."
    simon "Jab maine usse is baare mein pucha, toh boli ki yeh possible hi nahi hai ki main uske husband se mila hu."
    show ep3 sat_cafe_059 with d
    alyssa "(Inki baatein kaafi serious lag rahi hain.)"
    show ep3 sat_cafe_060 with d
    alyssa "(Yeh log kis baare mein baat kar rahe hain?)"
    show ep3 sat_cafe_061 with d
    simon "Khair, meri taraf se toh yahi sab updates hain."
    show ep3 sat_cafe_062 with d
    chloe "Lagta hai itna kaafi hoga."
    chloe "Main is baare mein thoda aur pata karti hu."
    show ep3 sat_cafe_063 with d
    simon "Oh, tum abhi ja rahi ho kya?"
    show ep3 sat_cafe_064 with d
    chloe "Agar koi time pe aata nahi..."
    show ep3 sat_cafe_065 with d
    chloe "Mazak kar rahi hu. Tension mat lo."
    show ep3 sat_cafe_066 with d
    chloe "Mujhe bas bookstore jaana hai."
    chloe "Wahan thodi der mein ek reading session shuru hone wala hai."
    chloe "Aur book signing ke liye pehle se hi line lagi hogi."
    show ep3 sat_cafe_067 with d
    simon "Sorry, main late ho gaya tha."
    simon "Agar aesa na hota toh hume baat karne ke liye aur time mil jata."
    show ep3 sat_cafe_068 with d
    chloe "Maine kaha na, is baare mein mat socho."
    show ep3 sat_cafe_069 with d
    chloe "Waise bhi, lagta hai koi hai jise tumse mujhse zyada baat karni hai."
    jump ep3_07_cafe2