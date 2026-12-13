label ep5_11_gabbyclass:
    play music passionate_choices fadein 5 volume 0.4
    play sound door volume 0.7
    show ep5 gabbyclass_001 with wipeleft
    simon "Yeh lo."
    simon "Main la deta hu."
    show ep5 gabbyclass_002 with d
    gabby "Thanks."
    show ep5 gabbyclass_003 with d
    simon "Koi baat nahi."
    show ep5 gabbyclass_004 with d
    simon "Toh..."
    show ep5 gabbyclass_005 with d
    simon "Yeh Angela ke sath jo job hai, wo sach mein kya hai?"
    play sound office_chair volume 0.7
    show ep5 gabbyclass_006 with d
    gabby "Waisa hi hai jaisa usne bataya..."
    show ep5 gabbyclass_007 with d
    gabby "Hum baat karte hain."
    gabby "Tum mujhse apne dil ki baat keh sakte ho."
    gabby "Jo cheez tumhe pareshan kar rahi hai, uske baare mein batao."
    gabby "Ya fir jo bhi tum baat karna chahte ho."
    show ep5 gabbyclass_008 with d
    gabby "Aur jab tumhari baat khatam ho jaye, toh main dekhungi ki tumhara stress kam karne ke liye kya kar sakti hu."
    show ep5 gabbyclass_009 with d
    simon "Jo cheez mujhe pareshan kar rahi hai..."
    show ep5 gabbyclass_010 with d
    simon "(Sam... woh photo... woh charity gala... mere dad...)"
    show ep5 gabbyclass_011 with d
    simon "Main..."
    show ep5 gabbyclass_012 with d
    male_professor "Ethics."
    show ep5 gabbyclass_013 with d
    simon "Hmm?"
    show ep5 gabbyclass_014 with d
    male_professor "Ya phir ye sochna ki jo action hum karne ja rahe hain, wo sahi hai ya galat."
    show ep5 gabbyclass_015 with d
    male_professor "Sabhi log apni books ka page 34 kholiye."
    show ep5 gabbyclass_016 with d
    simon "Hum baad mein baat karenge."
    show ep5 gabbyclass_017 with d
    gabby "Uh, zara ye dekho."
    show ep5 gabbyclass_018 with d
    simon "Kya? Ye aise hi baitha rahega kya?"
    show ep5 gabbyclass_019 with d
    gabby "Jitna maine suna hai, haan."
    show ep5 gabbyclass_020 with d
    gabby "Isiliye ye class aaram se baat karne ke liye best hai."
    show ep5 gabbyclass_021 with d
    gabby "Aas-paas dekho..."
    show ep5 gabbyclass_022 with d
    simon "Yahan toh lagbhag koi hai hi nahi."
    gabby "Aur jo yahan hain bhi, woh so rahe hain."
    show ep5 gabbyclass_023 with d
    gabby "Toh batao, tumhari life mein kya chal raha hai?"
    menu:
        "Talk to Gabby"(True):
            $ ep5_gabbyclass_talk_to_gabby = True
            $ player_choice("ep5_gabbyclass_talk_to_gabby:true")
            show ep5 gabbyclass_024 with d
            simon "Well, main khush hu ki hum baithe hain kyunki mere paas batane ke liye bahut kuch hai."
            show ep5 gabbyclass_025 with d
            gabby "Main poori tarah sun rahi hu, batao."
            show ep5 gabbyclass_026 with d
            simon "Chalo shuruat se baat karte hain..."
            show ep5 gabbyclass_027 with long_fade
            gabby "Wow... Tumhare paas sach mein kaafi kuch chal raha hai."
            show ep5 gabbyclass_028 with d
            gabby "Toh matlab tumhe us party mein jaakar apne dad ko dhoondna hai."
            show ep5 gabbyclass_029 with d
            simon "Haan."
            show ep5 gabbyclass_030 with d
            gabby "Tumne apne upar bohot pressure le rakha hai."
            show ep5 gabbyclass_031 with d
            gabby "Toh ab jab maine tumhara thoda mental stress kam kar diya hai, toh kya tum thoda aur relax hona chahoge..."
            show ep5 gabbyclass_032 with d
            gabby "...physically?"
            show ep5 gabbyclass_033 with d
            gabby "Kya tum hamari baat-cheet ke part two ke liye ready ho?"
            show ep5 gabbyclass_034 with d
            simon "Tumhara kya plan hai?"
            show ep5 gabbyclass_035 with d
            gabby "Aas-paas dekho."
            gabby "Sab ja rahe hain."
            show ep5 gabbyclass_036 with d
            gabby "Jald hi professor bhi yahan se chale jayenge."
            show ep5 gabbyclass_037 with d
            gabby "Phir ye room sirf hamara hoga."
            gabby "Tum ready ho?"
            menu:
                "I'm ready"(True):
                    $ ep5_gabbyclass_ready = True
                    $ player_choice("ep5_gabbyclass_ready:true")
                    show ep5 gabbyclass_038 with d
                    simon "Ready hu."
                    stop music fadeout 3
                    show ep5 gabbyclass_039 with d
                    gabby "Sahi jawab."
                    jump ep5_12_gabbysex
                "Abhi nahi":
                    $ ep5_gabbyclass_not_now = True
                    $ player_choice("ep5_gabbyclass_not_now:true")
                    show ep5 gabbyclass_040 with d
                    simon "Hum aisa na karein toh hi behtar hai."
                    simon "Mujhe ye thoda zyada risky lag raha hai."
                    show ep5 gabbyclass_041 with d
                    gabby "Main samajh gayi."
                    play sound office_chair_1 volume 0.7
                    show ep5 gabbyclass_042 with d
                    gabby "Main Angela ko bata dungi ki main kam se kam baatein sunne mein toh achhi hi hu."
                    show ep5 gabbyclass_043 with d
                    gabby "Ye sunkar use bahut khushi hogi."
                    show ep5 gabbyclass_044 with d
                    gabby "Baad mein milte hain, [name]."
                    jump ep5_13_universityend
        "Usse baat mat karo":
            $ ep5_gabbyclass_dont_vent = True
            $ player_choice("ep5_gabbyclass_dont_vent:true")
            show ep5 gabbyclass_045 with d
            simon "Mera abhi kisi se baat karne ka mood nahi hai."
            show ep5 gabbyclass_046 with d
            gabby "Well..."
            gabby "Aisa kehna bhi apni bhadaas nikalne ka ek tarika hai."
            show ep5 gabbyclass_047 with d
            gabby "Par main tumhari choice ki respect karti hu."
            play sound office_chair_1 volume 0.7
            show ep5 gabbyclass_042 with d
            gabby "Hum kisi aur din baat karenge."
            show ep5 gabbyclass_048 with d
            simon "Tum bas aise hi ja rahi ho kya?"
            show ep5 gabbyclass_049 with d
            gabby "Class khatam ho gayi hai."
            show ep5 gabbyclass_050 with d
            simon "Oh..."
            jump ep5_13_universityend