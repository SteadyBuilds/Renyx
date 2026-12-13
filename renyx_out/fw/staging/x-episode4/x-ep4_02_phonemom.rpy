label ep4_02_phonemom:
    play music making_sense fadeout 5 fadein 5.0 volume 0.3
    show ep4 phonemom_001 with long_fade
    simon "(Waise, woh bilkul bekaar tha.)"
    simon "(Mujhe jaldi hi yahan se nikalna padega.)"
    show ep4 phonemom_002 with d
    simon "(Mere saare plans ki watt lag gayi hai.)"
    simon "(Shayad mujhe mom ki baat sun leni chahiye thi.)"
    show ep4 phonemom_003 with d
    simon "(Mom!)"
    show ep4 phonemom_004 with d
    simon "(Thoda desperation wala move hai, par shayad wohi mera aakhri sahara ho.)"
    play sound cell_phone_ring volume 0.5
    show ep4 phonemom_005 with d
    simon "(Par jab bhi main dad ke baare mein baat karta hu, woh hamesha topic change kar deti hain.)"
    stop sound fadeout 0.5
    show ep4 phonemom_006 with d
    mother "[name]? Tum hi ho kya?" (what_italic=True)
    simon "Hi, mom."
    mother "[name]!" (what_italic=True)
    mother "Arre wah, aaj mere bete ko kaise meri yaad aa gayi?" (what_italic=True)
    mother "Sab theek toh hai na?" (what_italic=True)
    show ep4 phonemom_007 with d
    mother "Toh tabiyat theek nahi hai kya?" (what_italic=True)
    mother "Tum theek se khana kha rahe ho na?" (what_italic=True)
    show ep4 phonemom_008 with d
    simon "Main bilkul theek hu, mom. Aap batao, aap kaisi ho?"
    show ep4 phonemom_009 with d
    mother "Main ekdum mast hu!" (what_italic=True)
    mother "Tumhari aunty bachon ko vacation pe le gayi hain, toh mujhe finally thodi shanti mili hai." (what_italic=True)
    show ep4 phonemom_010 with d
    simon "Mom, woh lagbhag meri hi age ke hain."
    simon "Ab aap unhe bachhe nahi bol sakti."
    show ep4 phonemom_011 with d
    mother "Bilkul, woh abhi bhi bachhe hi hain!" (what_italic=True)
    mother "Aur tum bhi." (what_italic=True)
    mother "Yeh mat sochna ki college jaane ke baad tum mere bachhe nahi rahe." (what_italic=True)
    show ep4 phonemom_012 with d
    mother "Wese yaad aaya, kal bada din hai, right?" (what_italic=True)
    mother "Excited ho na tum?" (what_italic=True)
    menu:
        "Yes, but..."(True):
            $ ep4_phonemom_yes_but = True
            $ player_choice("ep4_phonemom_yes_but:true")
            show ep4 phonemom_013 with d
            simon "Haan, excited hu, par..."
            show ep4 phonemom_014 with d
            mother "...Lekin tumhara phone karne ka koi aur hi reason hai, hai na?" (what_italic=True)
            mother "Mothers ko sab pata hota hai." (what_italic=True)
            show ep4 phonemom_015 with d
            mother "Pata hai, main bahut darr gayi thi jab tumne Minerva Bay shift hone ka bola tha."
            mother "Lekin tumne itni mehnat karke college mein admission le liya."
            show ep4 phonemom_016 with d
            mother "Aur us accident ke baad... main mana hi nahi kar payi."
            show ep4 phonemom_017 with d
            simon "(Yeh inke liye bhi aasaan nahi raha hoga...)" (what_italic=True)
            simon "Mom... hamein dad ke baare mein baat karni chahiye." (what_italic=True)
            show ep4 phonemom_018 with d
            mother "Oh, toh is baare mein baat karni hai?"
            mother "Mujhe laga koi girlfriend ki problem hogi!"
            mother "Ya phir boyfriend ki. Mujhe koi problem nahi hai."
            show ep4 phonemom_019 with d
            mother "Pata hai, Susan ka phone aaya tha. Usne bola ki Susan ki bhatiji single hai..."
            mother "Mujhe lagta hai wo tumhari age ki hi hogi."
            show ep4 phonemom_020 with d
            simon "Mom." (what_italic=True)
            show ep4 phonemom_021 with d
            simon "Yeh serious matter hai." (what_italic=True)
        "Sach mein, nahi":
            $ ep4_phonemom_no = True
            $ player_choice("ep4_phonemom_no:true")
            show ep4 phonemom_022 with d
            simon "Sach mein, nahi. Mujhe lagta hai mujhe is city aur yahan ke logon se chidh hone lagi hai."
            show ep4 phonemom_023 with d
            mother "Arey, [name]? Tumhe aisa nahi hona chahiye."
            mother "Tumhe wahan gaye hue abhi kuch hi din hue hain."
            show ep4 phonemom_024 with d
            simon "Aapko pata hai main yahan kyun aaya hu." (what_italic=True)
    show ep4 phonemom_025 with d
    mother "Mujhe laga tha tum ye sab chhod doge." (what_italic=True)
    mother "Mujhe laga tha tumhara ye obsession ab khatam ho gaya hoga." (what_italic=True)
    show ep4 phonemom_026 with d
    mother "Lekin andar se mujhe pata tha tum nahi manoge."
    mother "Maine dekh liya tha ki tumne wo documents dhoond liye jo maine chupaye the."
    show ep4 phonemom_027 with d
    mother "Toh main us pal ka wait kar rahi thi jab tum bhi unhi sachaiyon ke saamne aaoge jiske saamne main aayi thi."
    mother "Lekin main tumhe dard se bachana chahti thi!"
    show ep4 phonemom_028 with d
    mother "Woh chale gaye hain, beta!"
    show ep4 phonemom_029 with d
    mother "Maine tumhe kabhi kuch isliye nahi bataya kyunki wahan pata lagane ke liye kuch hai hi nahi!" (what_italic=True)
    mother "Tumhare papa ko dhundhte dhundhte maine apna sab kuch kho diya." (what_italic=True)
    show ep4 phonemom_027 with d
    mother "Maine apna ghar tak kho diya aur saari jama-punji private detectives aur lawyers pe uda di."
    mother "Jab ki main tum par dhyan nahi de pa rahi thi, tab bhi main tumhe lagbhag government ko khone hi wali thi."
    show ep4 phonemom_030 with d
    mother "Tumhe bhi wahi raste par chalte dekh... mera dil toot jata hai."
    simon "Mom." (what_italic=True)
    show ep4 phonemom_031 with d
    mother "Kya baat hai, [name]?"
    show ep4 phonemom_032 with d
    simon "Mujhe lagta hai ab mere ghar wapas jaane ka time aa gaya hai."
    show ep4 phonemom_033 with d
    mother "Chalo achha hua, beta." (what_italic=True)
    simon "Milte hain jaldi, mom."
    show ep4 phonemom_034 with d
    simon "(3 din. Mere paas tayyar hone ke liye sirf 3 din hain.)"
    show ep4 phonemom_035 with d
    simon "(Jaldi hi kuch karna padega jab tak mere sir par chat hai.)"
    jump ep4_03_juliaphone