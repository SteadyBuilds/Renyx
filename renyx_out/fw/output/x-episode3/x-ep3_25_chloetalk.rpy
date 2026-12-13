label ep3_25_chloetalk:
    play sound door_closet_close volume 0.5
    stop music
    show ep3 sat_chloetalk_001 with long_fade
    play music late_at_night volume 0.5
    simon "(Achha hai ki jo abhi hua, uske baare mein zyada na sochu...)"
    show ep3 sat_chloetalk_002 with d
    simon "(Mujhe dhyan dena chahiye ki kal Lily se kya bolna hai.)"
    show ep3 sat_chloetalk_003 with d
    simon "(Kamaal hai, bas 1 second ke liye akele hote hi mere dimaag mein phir se Lily ka khayal aa gaya.)"
    show ep3 sat_chloetalk_002 with d
    simon "(Mujhe pata lagana hi hoga ki kya hua tha, isse pehle ki ye sab mujhe andar se kha jaye.)"
    chloe "Main aa gayi!"
    play sound car_door_open volume 0.7
    show ep3 sat_chloetalk_004 with d
    simon "(Wow!)"
    play sound panties_off_1 volume 0.5
    show ep3 sat_chloetalk_005 with d
    chloe "Toh..."
    show ep3 sat_chloetalk_006 with d
    chloe "Tumne socha ki Lily se kya kahoge?"
    show ep3 sat_chloetalk_007 with d
    simon "(Ye aise behave kar rahi hai jaise kuch hua hi na ho!)"
    show ep3 sat_chloetalk_008 with d
    simon "Abhi nahi..."
    show ep3 sat_chloetalk_009 with d
    chloe "Hum kuch na kuch soch lenge."
    chloe "Main baat ye hai ki tumhe uska samna karna padega."
    show ep3 sat_chloetalk_010 with d
    simon "Samna... Sahi keh rahi ho."
    simon "Mujhe is baare mein usse aamne-saamne baat karni hi padegi."
    show ep3 sat_chloetalk_011 with d
    chloe "Ab mushkil part ye samjhana hai ki tumhe kaise pata chala ki uska tumhare papa ke gayab hone se koi lena-dena hai."
    show ep3 sat_chloetalk_012 with d
    simon "Main hamesha keh sakta hu ki mujhe kuch yaad aa gaya hai."
    show ep3 sat_chloetalk_013 with d
    chloe "Wo kaam kar sakta hai, par shayad wo thoda shaq bhi kare."
    show ep3 sat_chloetalk_014 with d
    simon "Is point pe, kisko farq padta hai ki wo kya sochti hai?"
    show ep3 sat_chloetalk_013 with d
    chloe "Sahi hai."
    show ep3 sat_chloetalk_015 with d
    chloe "Dekha? Tumne apna tarika dhoond hi liya!"
    show ep3 sat_chloetalk_016 with d
    simon "Haan! Thanks, Chloe."
    show ep3 sat_chloetalk_017 with d
    chloe "Ab bas apne gut feelings ko follow karo..."
    show ep3 sat_chloetalk_018 with d
    chloe "...Toh sab theek ho jayega."
    show ep3 sat_chloetalk_019 with d
    simon "(Ye kaafi thak gayi hogi... Mujhe lagta hai humein so jana chahiye.)"
    show ep3 sat_chloetalk_020 with d
    simon "Um, Chloe? Raat ho rahi hai..."
    show ep3 sat_chloetalk_021 with d
    chloe "Haan, ho toh rahi hai. Mujhe lagta hai ab hume so jana chahiye."
    if choice_made('ep3_sat_chloesex_remove_clothes'):
        play sound bed_movement_5 volume 0.3
        show ep3 sat_chloetalk_011 with d
        chloe "Par usse pehle..."
        chloe "Jo sab kuch humne abhi thodi der pehle kiya..."
        show ep3 sat_chloetalk_019 with d
        chloe "Thank you mujhe judge na karne ke liye."
        show ep3 sat_chloetalk_028 with d
        chloe "Mujhe kabhi-kabhi aisi cheezein karne par guilt feel hota hai."
        chloe "Par ye feel bahut accha laga."
        show ep3 sat_chloetalk_011 with d
        chloe "Kya mujhe iske liye bura feel karna chahiye?"
        menu:
            "I don't think so"(True):
                $ ep3_chloetalk_no = True
                $ player_choice("ep3_chloetalk_no:true")
                show ep3 sat_chloetalk_012 with d
                simon "Mujhe nahi lagta."
                simon "Agar isse tumhe accha feel hota hai aur kisi ko hurt nahi hota, toh bura feel karne ki koi zaroorat nahi hai."
                show ep3 sat_chloetalk_022 with d
                chloe "Thanks, [name]! Tum sach mein sabse best ho."
                $ points_chloe += 1
            "Thoda sa...":
                $ ep3_chloetalk_yes = True
                $ player_choice("ep3_chloetalk_yes:true")
                show ep3 sat_chloetalk_012 with d
                simon "Maine tumhare jaisi ladki pehle kabhi nahi dekhi, toh main kuch pakka nahi keh sakta."
                show ep3 sat_chloetalk_013 with d
                simon "Ye thoda... alag sa tha."
                simon "Kabhi-kabhi toh thoda darr lagne wala bhi tha."
                show ep3 sat_chloetalk_022 with d
                chloe "Well..."
                chloe "Tumhe darne ki koi zaroorat nahi hai."
            "Shayad jhooth bolne wale part ke baare mein...":
                $ ep3_chloetalk_maybe = True
                $ player_choice("ep3_chloetalk_maybe:true")
                show ep3 sat_chloetalk_006 with d
                simon "Mujhe nahi lagta, par tumne apne parents ke baare mein mujhse jhooth toh bola hi tha."
                simon "Halanki ye us poore experience ka part tha, par mujhe lagta hai tumhe thoda aur open hona chahiye tha ki kya chal raha hai."
                show ep3 sat_chloetalk_016 with d
                simon "Par koi bad feeling nahi hai. Aur koi regret bhi nahi."
                show ep3 sat_chloetalk_022 with d
                chloe "Thank you, [name]! Main us part pe work kar lungi."
        show ep3 sat_chloetalk_022 with d
        chloe "Zzzzz."
        show ep3 sat_chloetalk_023 with d
        simon "(Ye ek word bhi nahi bol payi! Lagta hai sach mein bahut thak gayi hai.)"
        show ep3 sat_chloetalk_024 with d
        simon "(Shayad mujhe abhi thodi der sone se bachna chahiye.)"
        simon "(Bas abhi is shanti mein mujhe samajh aa raha hai ki aakhir chal kya raha hai.)"
        play sound bed_movement_1 volume 0.7
        show ep3 sat_chloetalk_025 with d
        simon "(Sorry, Chloe...)"
        show ep3 sat_chloetalk_026 with d
        simon "(...Par main tumhe sote hue nahi dekhne wala.)"
        show ep3 sat_chloetalk_027 with d
        simon "(Mujhe apna plan check karna hoga.)"
        play sound door_closing2 volume 0.7
        show black
    else:
        show ep3 sat_chloetalk_028 with d
        chloe "Mera matlab hai, tum bhi thak gaye hoge, right?"
        chloe "Agar tum chaho toh mere room mein ruk sakte ho..."
        play sound bed_movement_1 volume 0.7
        show ep3 sat_chloetalk_029 with d
        simon "Uski zaroorat nahi hai. Main sofa par so jaunga."
        show ep3 sat_chloetalk_030 with d
        simon "Vaise bhi mujhe neend aane wali kahan hai."
        play sound door_closing2 volume 0.7
        show black
    jump ep3_26_decision