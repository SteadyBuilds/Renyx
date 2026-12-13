label ep5_16_lilyhome:
show ep5 lilyhome_001 with long_fade
simon "(Hmm...)"
show ep5 lilyhome_002 with d
play sound intercom_ring volume 0.3
simon "(Is baar iska doorbell bajata hu, bas confirm karne ke liye.)"
show ep5 lilyhome_003 with d
lily "Aao andar." (what_italic=True)
show ep5 lilyhome_004 with d
simon "(Kitna ajeob feel ho raha hai, yahan wapas aana.)"
play sound door volume 0.6
play music winter_rain fadein 8 volume 0.35
show ep5 lilyhome_005 with d
lily "Hi, [name]."
simon "Hi, Lily."
show ep5 lilyhome_006 with d
lily "Aao andar aa jao."
play sound door_closing2 volume 0.6
show ep5 lilyhome_007 with d
simon "Jaise ki maine kaha tha..."
simon "Maine apna saaman pack karke apartment khali kar diya hai."
show ep5 lilyhome_008 with d
simon "Waise bhi mere paas zyada cheezein nahi thin."
show ep5 lilyhome_009 with d
simon "Yeh lo chabi."
show ep5 lilyhome_010 with d
lily "Thanks..."
lily "Aur uske liye sorry."
if choice_made("ep4_lunch2_i_fucked_your_wife"):
    show ep5 lilyhome_011 with d
    simon "Tumhe sorry bolna pad raha hai?"
    simon "Tumne hi toh mujhe apartment se bahar nikala tha."
    show ep5 lilyhome_012 with d
    lily "Aur tumne hi wahi sab kehna chuna tha jo tumne kaha."
    show ep5 lilyhome_013 with d
    lily "Tumne Sam ko sach kyun bataya?"
    lily "Kya sirf khud ko behtar feel karane ke liye?"
    show ep5 lilyhome_014 with d
    simon "Main... main bas use hurt karna chahta tha."
    show ep5 lilyhome_015 with d
    simon "Usne jo baatein kahin thin..."
    show ep5 lilyhome_016 with d
    lily "Mujhe pata hai."
    show ep5 lilyhome_017 with d
    lily "Isiliye main sorry keh rahi hu."
    lily "Lekin..."
    show ep5 lilyhome_018 with d
    lily "Hume is baare mein baat karni chahiye."
    simon "(Chloe ki USB drive!)"
    simon "(Isne zaroor woh videos dekh liye honge jo maine aur Susan ne banaye the.)"
    show ep5 lilyhome_019 with d
    lily "Yeh... matlab, mere paas shabd hi nahi hain yeh batane ke liye ki main kaisa feel kar rahi hu."
    show ep5 lilyhome_020 with d
    lily "Lekin chahe yeh kitna bhi creepy ho, main samajh sakti hu ki aisi harkat ke peeche kya reason hoga."
    show ep5 lilyhome_021 with d
    simon "Mujhe aur details chahiye thi."
    show ep5 lilyhome_022 with d
    lily "Jo kuch main jaanti hu, tumhe bata deti hu."
    show ep5 lilyhome_023 with d
    simon "Nahi chahiye thanks."
    show ep5 lilyhome_024 with d
    lily "Kya? Tumhara kya matlab hai?"
    show ep5 lilyhome_025 with d
    simon "Susan ne mujhe pehle hi bata diya hai ki Sam ke mere dad ke sath kya links the."
    simon "Aur usne mujhe kal ke party ke baare mein bhi bata diya."
    show ep5 lilyhome_026 with d
    lily "Achha."
    lily "Toh matlab tum bhi us party mein ja rahe ho?"
    show ep5 lilyhome_025 with d
    simon "Haan, main ja raha hu."
    show ep5 lilyhome_027 with d
    lily "Sam ko yeh bilkul pasand nahi aayega."
    lily "Woh wahan hoga. Tumhe thoda bach ke rehna chahiye."
    show ep5 lilyhome_028 with d
    simon "Main koi plan bana lunga."
    show ep5 lilyhome_027 with d
    lily "Bas..."
    lily "apne liye aur problems mat khadi karna, theek hai?"
    show ep5 lilyhome_029 with d
    simon "Jo bhi karna pade, main karunga."
    simon "Kya tum bhi wahan aa rahi ho?"
    show ep5 lilyhome_030 with d
    lily "Nahi."
else:
    show ep5 lilyhome_031 with d
    simon "Tumne apni taraf se poori koshish ki."
    simon "Tumhe mere liye pareshan hone ki zaroorat nahi hai."
    show ep5 lilyhome_032 with d
    lily "Mujhe lagta hai ki thoda toh pareshan hona hi chahiye."
    show ep5 lilyhome_018 with d
    lily "Humne abhi tak is baare mein baat nahi ki hai."
    simon "(Chloe ki USB drive!)"
    simon "(Usne zaroor woh videos dekhe honge jo humne Susan aur uske banaye the.)"
    show ep5 lilyhome_033 with d
    lily "Chahe mujhe ye pasand na ho..."
    lily "Main samajh sakti hu ki tumne ye sab kyun kiya."
    show ep5 lilyhome_034 with d
    lily "Agar tum chaho, toh main tumhe tumhare dad ke baare mein bata sakti hu jo mujhe pata hai."
    show ep5 lilyhome_035 with d
    simon "Susan ne mujhe Sam ke saath unke kaam-dhaandh aur charity ball ke baare mein bataya tha."
    show ep5 lilyhome_036 with d
    lily "Oh..."
    lily "Toh phir jo mujhe pata hai, woh tumhe pehle se hi pata hai."
    show ep5 lilyhome_035 with d
    simon "Lagta toh yahi hai."
    show ep5 lilyhome_037 with d
    lily "Kya tum us party mein jaane ki koshish karoge?"
    show ep5 lilyhome_038 with d
    simon "Haan."
    simon "Kya tum bhi wahan rahogi?"
    show ep5 lilyhome_039 with d
    lily "Oh, nahi. Koi chance hi nahi hai."
    simon "Kyun nahi?"
$ debug_other_paths()
show ep5 lilyhome_040 with d
simon "Tumhari tabiyat theek nahi lag rahi."
show ep5 lilyhome_041 with d
lily "Main aisi kisi bhi jagah ke aas-paas bhi nahi rehna chahti jahan alcohol serve hoti ho."
show ep5 lilyhome_042 with d
simon "(Sahi hai... Jis raat humne sex kiya tha, usne pehle hi thodi drink ki hui thi.)"
simon "(Aur us din jab usne mujhe chai offer ki thi, toh mujhe uske cup se alcohol ki smell aayi thi.)"
simon "(Yeh sab kuch clear ho gaya.)"
show ep5 lilyhome_043 with d
simon "Mujhe lagta hai ab mujhe chalna chahiye."
show ep5 lilyhome_044 with d
lily "Bilkul."
lily "Main tumhe rokungi nahi."
show ep5 lilyhome_045 with d
lily "Tumhe ye apne paas rakhna chahiye."
show ep5 lilyhome_046 with d
simon "Thanks."
show ep5 lilyhome_047 with d
lily "Maine Susan ke videos toh delete kar diye, par tumhari girlfriend ke videos rehne diye."
lily "Waise, woh kaafi pretty hai."
show ep5 lilyhome_048 with d
simon "Meri girlfriend?"
simon "Tum Chloe ki baat kar rahi ho kya?"
show ep5 lilyhome_049 with d
lily "Haan, wahi chashme wali ladki."
show ep5 lilyhome_050 with d
simon "Woh meri girlfriend nahi hai."
show ep5 lilyhome_051 with d
lily "Achha. Phir koi aur dost hogi."
lily "Waise hai toh kaafi pretty."
lily "Sach kahun toh, mujhe hairaani nahi hogi agar tumhari pehle se hi koi girlfriend ho."
show ep5 lilyhome_052 with d
lily "Khair, maine waise bhi tumhara kaafi time le liya."
show ep5 lilyhome_053 with d
simon "Theek hai, phir main nikalta hu..."
simon "Ya phir..."
show ep5 lilyhome_054 with d
simon "Kya tum chahti ho ki main yahin rukun?"
show ep5 lilyhome_055 with d
lily "Nahi, tumhe aisa karne ki koi zaroorat nahi hai..."
lily "Jab tak ki tum khud na chaho..."
menu:
    "Stay"(True):
        $ ep5_lilyhome_to_stay = True
        $ player_choice("ep5_lilyhome_to_stay:true")
        $ points_lily += 1
        show ep5 lilyhome_056 with d
        simon "Main thodi der aur ruk sakta hu."
        show ep5 lilyhome_057 with d
        lily "Thank you."
        show ep5 lilyhome_058 with d
        simon "(Waise, ye thoda awkward ho gaya hai.)"
        simon "(Sochne ki baat hai... jab se humne sex kiya hai, tab se humne aapas mein aisi koi baat nahi ki.)"
        show ep5 lilyhome_059 with d
        lily "Toh phir..."
        simon "(Great! Wahi shanti todne wali hai!)"
        show ep5 lilyhome_060 with d
        lily "... Woh tumhari girlfriend nahi hai?"
        lily "Kya tumhari life mein koi aur ladkiyan bhi hain?"
        show ep5 lilyhome_061 with d
        simon "Umm..."
        show ep5 lilyhome_062 with d
        lily "Sorry. Ye aisi koi topic nahi hai jo aisi aasani se chhedi jaye."
        show ep5 lilyhome_063 with d
        lily "Par tumhe pata hai..."
        lily "Main kaafi der se tumhare aur tumhari college life ke baare mein soch rahi thi."
        show ep5 lilyhome_064 with d
        lily "Purane din yaad aa gaye..."
        show ep5 lilyhome_065 with d
        simon "Shart laga lo, jab tum college mein thi toh bohot saare ladke tumhare peeche bhagte honge."
        show ep5 lilyhome_066 with d
        lily "Utne bhi nahi jitna tum soch rahe ho."
        lily "Aisa keh sakte ho ki mujhe khilne mein thoda time laga."
        show ep5 lilyhome_067 with d
        lily "Ladko ne mujh par zyada dhyan hi nahi diya."
        lily "Sam ke alawa."
        show ep5 lilyhome_068 with d
        lily "Usne mera bohot dhyan rakha aur meri taarif karta rehta tha."
        lily "Humne date karna shuru kiya, aur mujhe uska sath achha lagne laga."
        lily "Maine apna dhyan rakhna bhi shuru kar diya tha."
        show ep5 lilyhome_069 with d
        lily "Toh aakhirkar humne bohot choti umar mein shaadi kar li..."
        lily "...Aur aaj kal mujhe lagta hai ki maine zindagi ko kabhi utna enjoy kiya hi nahi."
        show ep5 lilyhome_070 with d
        simon "Toh tumhe lagta hai ki tumhe single life aur enjoy karni chahiye thi?"
        show ep5 lilyhome_069 with d
        lily "Bilkul."
        lily "Khas kar apne college ke dino mein."
        show ep5 lilyhome_071 with d
        lily "Ab toh main bas college ke bachon ke aas-paas reh kar hi khush ho jati hu."
        show ep5 lilyhome_072 with d
        simon "Arey chhoro na. Tum jab chaho wapas college ja sakti ho."
        show ep5 lilyhome_073 with d
        lily "Main pehle hi graduate ho chuki hu, [name]."
        lily "Main bas ye chahti hu ki kaash main wo saal wapas jee sakti."
        show ep5 lilyhome_074 with d
        lily "Kaash maine thodi kam padhai ki hoti."
        lily "Zyada parties mein gayi hoti."
        stop music fadeout 8
        show ep5 lilyhome_075 with d
        simon "Tumne kuch khas miss nahi kiya."
        show ep5 lilyhome_076 with d
        lily "Phir bhi, mujhe lagta hai ki mujhe bohot pasand aata."
        show ep5 lilyhome_077 with d
        simon "Hmm..."
        show ep5 lilyhome_078 with d
        simon "Main tumhare liye ek college party rakh sakta hu."
        simon "Hamein bas dher saari sasti beer aur bekaar music chahiye hoga."
        show ep5 lilyhome_079 with d
        lily "Main haan bol deti, par mujhe beer pasand nahi hai."
        show ep5 lilyhome_077 with d
        simon "Sahi hai..."
        show ep5 lilyhome_080 with d
        lily "Par thodi music ho jaye toh mujhe koi problem nahi hai."
        show ep5 lilyhome_081_1 with d
        pause 1
        show ep5 lilyhome_081 with d
        simon "Toh phir party shuru karte hain."
        menu:
            "Put on some upbeat music"(True):
                $ ep5_lilyhome_put_on_some_upbeat_music = True
                $ player_choice("ep5_lilyhome_put_on_some_upbeat_music:true")
                play music love_will_save_the_day volume 0.3
                show ep5 lilyhome_082 with d
                lily "Oh..."
                show ep5 lilyhome_083 with d
                lily "Mujhe ye gaana achha lag raha hai!"
                show ep5 lilyhome_084 with d
                simon "Tumhe ye pasand nahi aana chahiye tha."
                simon "Ye toh bas loud music hai jise ignore karke shor machana padta hai."
                show ep5 lilyhome_085 with d
                lily "Toh phir parties mein tumhare skills bekaar hain kyunki mujhe toh maza aa raha hai!"
                show ep5 lilyhome_086 with d
                simon "Maine kab kaha tha ki main party host karne mein expert hu!"
            "Put on some calm music"(True):
                $ ep5_lilyhome_put_on_some_calm_music = True
                $ player_choice("ep5_lilyhome_put_on_some_calm_music:true")
                play music celestial_walkers volume 0.3
                show ep5 lilyhome_087 with d
                lily "Toh aajkal ke young log ye sab sunte hain?"
                show ep5 lilyhome_088 with d
                simon "Maine pehle hi warn kiya tha ki music kharab hoga."
                show ep5 lilyhome_089 with d
                lily "Woh toh kiya hi tha."
                lily "Sasti beer ke sath poori match ho rahi hai."
                show ep5 lilyhome_090 with d
                simon "Kisi bhi college party ka asli vibe toh yahi hai."
        $ debug_other_path()
        stop music fadeout 3
        show ep5 lilyhome_091 with d
        lily "Toh ab hum kya karein?"
        show ep5 lilyhome_092 with d
        simon "Pata nahi."
        simon "Main abhi wahan tak nahi pahuncha."
        play music what_about_trust fadein 3 volume 0.2
        show ep5 lilyhome_093 with d
        lily "Mujhe lagta hai humein naachna chahiye."
        show ep5 lilyhome_094 with d
        simon "Kya tum sure ho? Parties mein log pehle peete hain phir naachte hain."
        show ep5 lilyhome_095 with d
        lily "Mujhe loose hone ke liye drinks ki zarurat nahi hai!"
        show ep5 lilyhome_094 with d
        simon "Loose hona? Agle step ke liye ye tumhara plan hai?"
        show ep5 lilyhome_095 with d
        lily "Kya tumhe dance karna pasand nahi hai, [name]?"
        show ep5 lilyhome_096 with d
        simon "Umm..."
        simon "Well, sach kahoon toh..."
        show ep5 lilyhome_097 with d
        simon "...mujhe dance karna bahut pasand hai."
        lily "Wow..."
        simon "Main utna hi karta hu jitna ho sakta hai."
        show ep5 lilyhome_098 with d
        lily "Hmm..."
        show ep5 lilyhome_099 with d
        lily "(Yeh moves...)"
        show ep5 lilyhome_100 with d
        lily "(Yeh kitna soft hai...)"
        show ep5 lilyhome_101 with d
        lily "(... Phir bhi janta hai ki control kaise karna hai.)"
        show ep5 lilyhome_102 with hpunch
        lily "(Aur aise pakde jaane par...)"
        show ep5 lilyhome_103 with d
        lily "(Mujhe khud ko young feel hone lagta hai.)"
        show ep5 lilyhome_104 with d
        pause
        show ep5 lilyhome_105 with d
        simon "Umm..."
        show ep5 lilyhome_106 with d
        lily "Tension mat lo. Main is baar nashe mein nahi hu."
        lily "Aur maine Sam ko divorce ke papers bhi bhej diye hain."
        lily "Hum kuch galat nahi kar rahe."
        show ep5 lilyhome_107 with d
        simon "Kya tumhein sure ho?"
        show ep5 lilyhome_108 with d
        lily "Haan."
        lily "Main nahi chahti ki tum mere college wale boy toy bano ya aisa kuch."
        lily "Main bas tumhe phir se feel karna chahti hu."
        lily "Bina kisi guilt ke."
        show ep5 lilyhome_109 with d
        lily "Aur mujhe lagta hai..."
        show ep5 lilyhome_106 with d
        lily "... Nahi, main ummeed karti hu ki tum bhi mujhe chahte ho."
        menu:
            "I want you"(True):
                $ ep5_lilyhome_i_want_to = True
                $ player_choice("ep5_lilyhome_i_want_to:true")
                jump ep5_17_lilysex
            "Abhi nahi":
                $ ep5_lilyhome_not_now = True
                $ player_choice("ep5_lilyhome_not_now:true")
                stop music
                show ep5 lilyhome_110 with d
                simon "Sorry, Lily. Lagta hai mujhe jana chahiye."
                show ep5 lilyhome_111 with d
                lily "Main samajh gayi."
                show ep5 lilyhome_112 with d
                lily "Apna dhyan rakhna, [name]."
                show ep5 lilyhome_113 with d
                simon "Tum bhi, Lily."
                jump ep5_18_afterlily
        $ debug_other_path()
    "Yahan se nikal":
        $ ep5_lilyhome_go_away = True
        $ player_choice("ep5_lilyhome_go_away:true")
        stop music
        show ep5 lilyhome_111 with d
        simon "Mujhe lagta hai... mujhe jana chahiye."
        lily "Main samajh gayi."
        show ep5 lilyhome_112 with d
        lily "Apna dhyan rakhna, [name]."
        show ep5 lilyhome_113 with d
        simon "Tum bhi, Lily."
        jump ep5_18_afterlily
$ debug_other_path()