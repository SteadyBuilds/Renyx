label ep4_09_susanhome:
    play music blood_in_the_bayou fadeout 3 fadein 3 volume 0.45
    show ep4 susanhome_001 with long_fade
    simon "(Yeh sab dekh ke mujhe Sue ke sath woh din yaad aa gaya.)"
    simon "(Sue ko lagta tha ki Susan ke ghar ke aas-paas koi bada raaz chhipa hai.)"
    show ep4 susanhome_001_1 with d
    pause
    play sound bus_brakes
    show ep4 susanhome_002 with d
    simon "(Par abhi tak toh mujhe yahan kuch bhi ajeeb nahi dikha.)"
    stop sound
    show ep4 susanhome_003 with d
    simon "(Bina is view ke, shayad.)"
    show ep4 susanhome_004 with fade
    simon "(Oh, woh rahi woh.)"
    show ep4 susanhome_005 with d
    susan "Hi, [name]."
    susan "Yahan aane ke liye thank you."
    show ep4 susanhome_006 with d
    susan "Andar aa jao."
    show ep4 susanhome_007 with d
    simon "(Pata nahi isne kal Lily se dobara baat ki ya nahi.)"
    simon "(Kya Susan ko pata hai ki main do baar iske ghar ke aas-paas taak-jhaank kar chuka hu?)"
    show ep4 susanhome_008 with d
    simon "(Pehli baar jab main Sue ke sath yahan aaya tha.)"
    simon "(Doosri baar Chloe ke flying camera ke sath.)"
    show ep4 susanhome_009 with d
    susan "Baith jao, please."
    show ep4 susanhome_010 with d
    susan "Jaise maine phone pe kaha tha, zyada time nahi lagega."
    show ep4 susanhome_011 with d
    susan "Par pehle kuch zaroori baatein..."
    susan "Tum theek ho na? Jab se aaye ho ek shabd bhi nahi bola."
    show ep4 susanhome_012 with d
    susan "Oh, mujhe pata hai iski kya wajah hai!"
    susan "Tum nervous ho kyunki aaj college ka pehla din hai."
    susan "Yahi baat hai na?"
    menu:
        "Uski baat se agree karo":
            $ ep4_susanhome_to_agree = True
            $ player_choice("ep4_susanhome_to_agree:true")
            show ep4 susanhome_013 with d
            simon "Haan."
            simon "Bilkul wahi baat hai."
            if not choice_made('ep3_the_ride_tell_her_the_truth'):
                show ep4 susanhome_014 with d
                susan "Ya phir asli wajah ye hai ki tum Charlie ke baare mein mujhse jhoot bolne ki wajah se nervous ho?"
                show ep4 susanhome_015 with d
                simon "Tum kis baare mein baat kar rahi ho?"
                show ep4 susanhome_014 with d
                susan "Tumne kaha tha tumhe yaad hai, par tum poora sach nahi bol rahe the."
                show ep4 susanhome_016 with d
                susan "Ye ajeeb hai kyunki mujhe usually pata chal jata hai jab koi jhoot bolta hai."
                susan "Mujhe lagta hai main bas tumhari baat par yakeen karna chahti thi."
                show ep4 susanhome_017 with d
                susan "Par Lily se baat karne ke baad, maine in sab cheezon ki aur gehraayi se padtal karne ka socha."
                susan "Jis waqt accident hua, Charlie phone par tha."
                show ep4 susanhome_018 with d
                susan "Woh tumse hi baat kar raha tha, hai na?"
                susan "Tumne uske phone par kaafi baar call kiya tha."
                show ep4 susanhome_019 with d
                susan "Woh aisa insaan nahi tha jo drive karte waqt phone par baat kare."
                susan "Woh hamesha kehta tha ki ye dangerous hota hai."
                show ep4 susanhome_020 with d
                susan "Par tumne haar nahi maani, hai na, [name]?"
                show ep4 susanhome_021 with d
                simon "Main..."
                simon "Mujhe usse baat karni hi thi."
            else:
                show ep4 susanhome_022 with d
                susan "Par baat sirf itni nahi hai, hai na?"
                show ep4 susanhome_014 with d
                susan "Pichli baar jab hamari baat hui thi, tumne mujhe batane ki koshish ki thi ki tumhe Charlie yaad hai."
                susan "Par maine suni nahi. Aur ab shayad tum mujhe trust nahi karte."
                show ep4 susanhome_023 with d
                simon "Toh, ab kya tumhe mujh par yakeen hai?"
                show ep4 susanhome_024 with d
                susan "Haan, mujhe hai."
                show ep4 susanhome_025 with d
                susan "Mujhe pata chala ki accident ke time woh phone par baat kar raha tha."
                susan "Kya woh tumse baat kar raha tha?"
                menu:
                    "Haan, wahi tha":
                        $ ep4_susanhome_yea = True
                        $ player_choice("ep4_susanhome_yea:true")
                        show ep4 susanhome_026 with d
                        simon "Wahi tha. Pata nahi kyun, par main uss par bohot gussa tha."
                        show ep4 susanhome_027 with d
                        simon "Mujhe lagta hai shayad mere hi distraction ki wajah se uska dhyan bhatka ho."
                    "Jhoot bolo aur kaho ki nahi":
                        $ ep4_susanhome_no = True
                        $ player_choice("ep4_susanhome_no:true")
                        $ points_susan -= 1
                        show ep4 susanhome_028 with d
                        simon "Nahi. Woh koi aur hoga."
                        show ep4 susanhome_029 with d
                        susan "Jhoothi."
                        susan "Ye toh saaf-saaf tumhare chehre pe dikh raha hai."
            play music big_man fadein 2 volume 0.45
            show ep4 susanhome_030 with vpunch
            sue "WHAT?!"
            show ep4 susanhome_031 with d
            sue "Toh kya ye tumhari hi galti thi ki mere uncle..."
            show ep4 susanhome_032 with d
            sue "Ye sab sirf tumhari wajah se hua hai!"
            show ep4 susanhome_033 with d
            simon "Sue!"
            simon "Nahi, main-"
            show ep4 susanhome_034 with d
            sue "Jab ki aunty ne tumhare father ke liye kya kuch nahi kiya!"
            show ep4 susanhome_035 with d
            simon "Tum kis baare mein baat kar rahi ho?!"
            show ep4 susanhome_036 with d
            susan "Haah... Sue, please..."
            susan "Apne room mein jao."
            show ep4 susanhome_037 with d
            sue "Kya?! Kyun?"
            show ep4 susanhome_038 with d
            sue "Agar kisi ko kahin jana chahiye, toh woh yeh hai!"
            sue "Isko toh jail jana chahiye!"
            show ep4 susanhome_039 with d
            susan "Sue, please."
            show ep4 susanhome_040 with d
            sue "Bhaad mein jaaye sab!"
            stop music fadeout 5 
            show ep4 susanhome_041 with d
            simon "Ye theek ho jayegi na?"
            show ep4 susanhome_042 with d
            susan "Ho jayegi."
            show ep4 susanhome_043 with d
            simon "Aur aap? Aap mujh par gussa nahi karogi?"
            show ep4 susanhome_044 with d
            susan "Main... main abhi samajh nahi paa rahi hu ki yahan kya chal raha hai, [name]."
            show ep4 susanhome_045 with d
            simon "Maine aapko wo sab bata diya jo mujhe pata tha."
            simon "Mujhe lagta hai aapko is baare mein baad mein sochna padega."
            simon "Par abhi, main ye jaanana chahta hu ki Sue ke kehne ka kya matlab tha ki aapne mere father ke liye \"sab kuch\" kiya."
            show ep4 susanhome_046 with d
            susan "Well..."
            show ep4 susanhome_047 with d
            susan "Agar hum is baare mein baat karne wale hain, toh humein bahar baat karni chahiye."
            susan "Yehi sahi time hai ki tumhe pata chale ki tumhare father ke sath actually kya hua tha."
            jump ep4_09_susanhome_badending
        "Tell the truth"(True):
            $ ep4_susanhome_tell_the_truth = True
            $ player_choice("ep4_susanhome_tell_the_truth:true")
            show ep4 susanhome_059 with d
            simon "(Mera khone ko hi kya hai?)"
            show ep4 susanhome_060 with d
            simon "Kya aapne pichle kuch dino mein Lily se baat ki hai?"
            show ep4 susanhome_061 with d
            susan "Huh?"
            susan "Matalab, aaj ya kal toh nahi, par usne usse ek din pehle chakkar lagaya tha."
            show ep4 susanhome_062 with d
            simon "Achha. Matlab tumhe abhi bhi kuch nahi pata."
            show ep4 susanhome_063 with d
            susan "Abhi tak nahi pata kya?"
            show ep4 susanhome_064 with d
            simon "Main apne father ke baare mein aur jaanna chahta tha, par kisi ne mujhe koi seedha jawab nahi diya."
            show ep4 susanhome_065 with d
            simon "Na aapne, na Lily ne, aur na hi meri mom ne..."
            simon "Toh maine khud hi iski sachai pata karne ka socha."
            show ep4 susanhome_066 with d
            simon "Yuh samajh lo, mujhe pata hai ki tumhe jitna pata hai, tum usse zyada chupaa rahi ho."
            show ep4 susanhome_067 with d
            susan "[name], hum is baare mein pehle bhi baat kar chuke hain."
            show ep4 susanhome_068 with d
            simon "Nahi. Humne aisi koi baat nahi ki."
            simon "Warna tum mujhe un \"buraaiyon\" ke baare mein zaroor batati jo tum sabne mere father ke saath ki thi."
            show ep4 susanhome_069 with d
            susan "Kya? Tumhe is baare mein kaise pata chala?"
            susan "Kya tum meri jaanch kar rahe ho, [name]?"
            show ep4 susanhome_070 with d
            simon "Maine pa-"
            stop music fadeout 3
            show ep4 susanhome_071 with d
            sue "Shit."
            show ep4 susanhome_072 with d
            susan "Sue? Tum uth gayi aur chal-fir rahi ho?"
            show ep4 susanhome_073 with d
            sue "Haan. Main abhi uthi hu."
            show ep4 susanhome_074 with d
            susan "Ek second do, [name]."
            show ep4 susanhome_075 with d
            susan "Sab theek toh hai na?"
            show ep4 susanhome_076 with d
            sue "Mujhe bas thoda sa chakkar aa raha hai, aur kuch nahi."
            sue "Kya tum mere liye thoda paani la sakte ho?"
            show ep4 susanhome_077 with d
            susan "Haan bilkul!"
            show ep4 susanhome_078 with d
            susan "Main abhi aayi."
            play music big_man fadein 3 volume 0.45
            show ep4 susanhome_079 with d
            sue "*Whispers.* Oye, gadhe!"
            show ep4 susanhome_080 with d
            sue "Tumhri ye kya bakwas chal rahi hai?!"
            show ep4 susanhome_081 with d
            simon "Sue? Tum yahan kya kar rahi ho?"
            show ep4 susanhome_082 with d
            sue "Bas yahan waise hi ghum rahi hu, koi bewakoofi nahi kar rahi."
            sue "Tumhari tarah bilkul nahi."
            show ep4 susanhome_083 with d
            simon "Kya?"
            show ep4 susanhome_084 with d
            sue "Tum use kya bata rahe ho?"
            show ep4 susanhome_085 with d
            simon "Sach bata raha hu. Batana padega."
            show ep4 susanhome_086 with d
            susan "Kaunsa sach, [name]?"
            menu:
                "I have been spying on you"(True):
                    $ ep4_susanhome_i_was_spying_on_you = True
                    $ player_choice("ep4_susanhome_i_was_spying_on_you:true")
                    show ep4 susanhome_087 with d
                    simon "Main aapke peeche laga hua tha, Susan."
                    play sound glass_break 
                    show ep4 susanhome_089_1 with vpunch
                    pause 0.5
                    show ep4 susanhome_088 with d
                    susan "Kya?"
                    show ep4 susanhome_090 with d
                    simon "Aapko toh pata hi hai main is town mein apne dad ke baare mein pata lagane aaya tha."
                    show ep4 susanhome_091 with d
                    simon "Kisi ne bhi, aapne bhi mujhe kuch nahi bataya, toh maine khud ek tarika nikal liya."
                    show ep4 susanhome_092 with d
                    susan "Tumne tarika nikal liya? Aur isme mere peeche jaanch-padtal karna bhi shamil tha?"
                    show ep4 susanhome_093 with d
                    susan "Kya? Tumne mere poore ghar ke aas-paas cameras laga diye the kya?"
                    show ep4 susanhome_094 with d
                    simon "Asal mein, humne ek drone use kiya tha."
                    show ep4 susanhome_095 with d
                    susan "Sach mein?"
                    show ep4 susanhome_094 with d
                    simon "Mera ek dost ne isme help kiya tha."
                    simon "College ka hi koi tha."
                    show ep4 susanhome_096 with d
                    susan "Wow... mujhe socha nahi tha ki tum itna gir jaoge."
                    show ep4 susanhome_097 with d
                    susan "Par is sab ki teh tak jana tumhare liye sach mein bahut important hai."
                    susan "Ye aisi cheez nahi hai jise tum chhorne wale ho."
                    show ep4 susanhome_098 with d
                    sue "Toh fir, tumhe kya pata chala?"
                    show ep4 susanhome_099 with d
                    susan "Sue?"
                    susan "Kya tum bhi is sab mein shamil ho?"
                    show ep4 susanhome_100 with d
                    sue "Main... main, umm..."
                    menu:
                        "No, I acted alone"(True):
                            $ ep4_susanhome_no = True
                            $ player_choice("ep4_susanhome_no:true")
                            $ points_sue += 1
                            show ep4 susanhome_101 with d
                            simon "Nahi, use koi idea nahi tha ki main kya kar raha tha."
                            show ep4 susanhome_102 with d
                            susan "Achha."
                            show ep4 susanhome_103 with d
                            susan "Toh phir... tumne exactly kya pata lagaya?"
                            show ep4 susanhome_104 with d
                            simon "Mujhe pata chala ki aapne, Lily aur Sam ne mere father ke sath kuch kiya tha."
                            show ep4 susanhome_105 with d
                            simon "Shaayad Charlie bhi, jahan tak mujhe lagta hai."
                            show ep4 susanhome_106 with d
                            sue "Kya?!"
                            show ep4 susanhome_107 with d
                            simon "Mere father kahan hain?!"
                            show ep4 susanhome_108 with d
                            susan "Oh, [name]..."
                            show ep4 susanhome_109 with d
                            susan "Mujhe sach mein nahi pata."
                            show ep4 susanhome_110 with d
                            simon "Ab jhoot bolna band karo."
                            simon "Maine aapse jhoot nahi bola. Aap itna toh kar hi sakti hain ki mujh par thoda yakeen karein."
                            show ep4 susanhome_111 with d
                            susan "Woh..."
                            show ep4 susanhome_112 with d
                            susan "Sach yeh hai ki mujhe sach mein nahi pata ki tumhare father kahan ho sakte hain, [name]."
                            show ep4 susanhome_113 with d
                            simon "Iska kya matlab hai?"
                            show ep4 susanhome_114 with d
                            simon "Toh phir unke sath jo bhi bura hua, uske baare mein kya kahogi?"
                            show ep4 susanhome_115 with d
                            sue "Charlie uncle ka isse koi lena-dena nahi tha. Itna toh main keh sakti hu!"
                            show ep4 susanhome_116 with d
                            simon "Toh phir main us raat unse itna gussa kyun tha?"
                            show ep4 susanhome_117 with d
                            sue "Kaunsi raat?"
                            show ep4 susanhome_118 with vpunch
                            simon "WOH ACCIDENT WALI RAAT."
                            simon "Main phone par unse baat kar raha tha."
                            show ep4 susanhome_119 with d
                            simon "Hamari behas hui thi, aur uske theek baad unka accident ho gaya tha."
                            show ep4 susanhome_120 with d
                            sue "Kya...?"
                            sue "Toh kya tumne...?"
                            sue "Kya ye tumhari galti thi ki woh...?"
                            show ep4 susanhome_121 with d
                            simon "Mujhe nahi pata. Mujhe abhi bhi sab kuch theek se yaad nahi aa raha."
                            simon "Par shayad aisa hi ho."
                            show ep4 susanhome_122 with d
                            simon "Sach kahun toh, mujhe khud nahi pata ki main pehle kaisa tha ya maine Charlie ke sath itna bura kyu kiya."
                            simon "Par mera yeh naya roop tumse bilkul sach bol raha hai, aur mujhe jo bhi pata tha, maine sab bata diya."
                            show ep4 susanhome_123 with d
                            simon "Toh ab tumhari baari hai, Susan."
                            show ep4 susanhome_124 with d
                            susan "Main... mujhe yeh sab samajhne ke liye thoda time chahiye."
                            show ep4 susanhome_125 with d
                            simon "Nahi. Ab mere paas waste karne ke liye aur time nahi hai."
                            show ep4 susanhome_126 with d
                            susan "Achha theek hai."
                            susan "Chalo baat karte hain."
                            show ep4 susanhome_127 with d
                            sue "Kya?! Tumne suna nahi isne abhi kya confess kiya?"
                            show ep4 susanhome_128 with d
                            susan "Haan, Sue. Isne humein sab kuch bata diya."
                            susan "Par isne chahe kuch bhi kiya ho, ise sach jaanane ka pura adhikar hai."
                            show ep4 susanhome_129 with d
                            simon "(Finally!)"
                            show ep4 susanhome_130 with d
                            sue "Par, Susan -!"
                            show ep4 susanhome_131 with d
                            susan "Sue. Tumhe yahan se jana chahiye."
                            show ep4 susanhome_132 with d
                            stop music fadeout 3
                            sue "Par, main..."
                            show ep4 susanhome_133 with d
                            sue "Theek hai."
                            sue "Par yeh mat socho ki baat yahan khatam ho gayi hai!"
                            show ep4 susanhome_134 with d
                            susan "Chalo [name], ab time aa gaya hai ki main tumhe sach batau."
                            jump ep4_09_susanhome_goodending
                        "Ise yeh sab pehle se pata tha!":
                            $ ep4_susanhome_suespy1 = True
                            $ player_choice("ep4_susanhome_suespy1:true")
                            jump ep4_09_susanhome_suespy
                "Sue ne hi mujhe tumhare peeche spy karne bheja tha.":
                    $ ep4_susanhome_suespy2 = True
                    $ player_choice("ep4_susanhome_suespy2:true")
                    jump ep4_09_susanhome_suespy
label ep4_09_susanhome_suespy:
    $ points_sue -= 1
    show ep4 susanhome_155 with d
    simon "Sue ne mujhe tumhare ghar ke aas-paas jaanch-padtal karne ko kaha tha."
    simon "Use lagta hai ki tumhare sath kuch gadbad chal rahi hai."
    show ep4 susanhome_156 with d
    simon "Aur yeh ki Charlie ke accident mein tumhara koi haath tha."
    show ep4 susanhome_157 with d
    sue "Tum yeh kya kar rahe ho?"
    show ep4 susanhome_158 with d
    susan "Yeh kya...? Yeh sach hai kya, Sue?"
    show ep4 susanhome_159 with d
    sue "N-nahi..."
    show ep4 susanhome_160 with d
    susan "Tumhe sach mein lagta hai ki main Charlie ko hurt karne ke liye kuch karungi?"
    show ep4 susanhome_161 with d
    sue "Mujhe nahi pata!"
    show ep4 susanhome_162 with d
    sue "Tum har waqt itna ajeeb behave karte ho!"
    sue "Mujhe kabhi samajh hi nahi aata ki tum andar se kya feel kar rahe ho."
    show ep4 susanhome_163 with d
    susan "Tum kya chahte ho ki main kya karu?"
    susan "Poora din ghar mein baith kar mope karti rahu?"
    show ep4 susanhome_164 with d
    susan "Tum is baat ko ek obsession bana rahi ho, Sue!"
    susan "Grief se deal karne ka sabka apna tarika hota hai!"
    show ep4 susanhome_165 with d
    sue "Main bas yeh jaanna chahti hu ki mere uncle ke sath kya hua tha!"
    menu:
        "Tell her what happened"(True):
            $ ep4_susanhome_tell_what_happened = True
            $ player_choice("ep4_susanhome_tell_what_happened:true")
            show ep4 susanhome_166 with d
            simon "Mere... paas shayad iska koi jawab ho."
            show ep4 susanhome_167 with d
            sue "Tumhara kya matlab hai?"
            show ep4 susanhome_168 with d
            susan "Haan. Tumhara kya matlab hai, [name]?"
            show ep4 susanhome_169 with d
            simon "Maine bataya tha na ki mujhe Charlie yaad aa gaye the."
            simon "Hum phone par baat kar rahe the..."
            show ep4 susanhome_170 with d
            simon "...accident wali raat."
            show ep4 susanhome_171 with d
            susan "Charlie ka toh strict rule tha ki drive karte waqt phone par baat nahi karni..."
            show ep4 susanhome_172 with d
            simon "Woh ek important call thi."
            simon "Mujhe yaad nahi ki kis baare mein thi, par mujhe yaad hai ki main unse bahut gussa tha."
            show ep4 susanhome_173 with d
            simon "Shayad isiliye unka control chhoot gaya ho."
            show ep4 susanhome_174 with d
            sue "Tum Uncle Charlie par gussa kyu the?!"
            show ep4 susanhome_175 with d
            simon "Mujhe nahi pata."
            simon "Par main yeh zaroor pata lagana chahta hu."
            show ep4 susanhome_176 with d
            simon "Yeh bohot... ajeeb tha."
            simon "Mujhe aisa laga hi nahi ki us yaad mein asli mein main tha."
            show ep4 susanhome_177 with d
            sue "Kya?! Bakwas mat karo."
            sue "Tum yeh kehna chahte ho ki tum koi naye insaan ban gaye ho ya kya?"
            show ep4 susanhome_178 with d
            sue "Oh please!"
            show ep4 susanhome_179 with d
            susan "Sue."
            show ep4 susanhome_180 with d
            sue "Kya?"
            show ep4 susanhome_181 with d
            susan "Lagta hai tumhe kuch der apne room mein rehna chahiye."
            show ep4 susanhome_182 with d
            sue "Kya? Kyun?"
            show ep4 susanhome_183 with d
            susan "Yeh maamla jitna lag raha hai, usse zyada sensitive hai."
            show ep4 susanhome_184 with d
            sue "Main is baar peeche nahi rehne wali!"
            show ep4 susanhome_185 with d
            susan "Sue."
            susan "Main promise karti hu ki tumhe woh sab bataungi jo tum jaan na chahti ho."
            stop music fadeout 5
            susan "Par please abhi ke liye apne room mein chale jao."
            show ep4 susanhome_186 with d
            sue "Theek hai. Jo bhi ho."
            show ep4 susanhome_187 with d
            sue "Aur tum... hum baad mein aaram se baat karte hain."
            show ep4 susanhome_188 with d
            sue "Kamina kahin ka."
            show ep4 susanhome_135_1 with d
            susan "Chalo, [name]. Ab waqt aa gaya hai ki main tumhe sach bata du."
            jump ep4_09_susanhome_goodending
        "Kuch mat kaho":
            $ ep4_susanhome_not_say_anything = True
            $ player_choice("ep4_susanhome_not_say_anything:true")
            show ep4 susanhome_189 with d
            simon "Mujhe lagta hai kuch baatein aisi hoti hain jo hum kabhi pata nahi laga paayenge."
            show ep4 susanhome_190 with d
            susan "Aisa hai kya?"
            susan "Kyunki mujhe acche se yaad hai tumne hi kaha tha ki tumhe Charlie yaad hai."
            show ep4 susanhome_191 with d
            simon "Shit..."
            show ep4 susanhome_135_1 with d
            susan "Khair, humein is baare mein baahar baat karni chahiye."
            susan "Ab waqt aa gaya hai ki tumhe pata chale ki tumhare dad ke sath asli mein kya hua tha."
            jump ep4_09_susanhome_badending
label ep4_09_susanhome_badending:
    show ep4 susanhome_048 with fade
    simon "Kya aap sach mein mujhe sab bataogi?"
    show ep4 susanhome_049 with d
    susan "Jis tarah se yeh sab hua, main usse khush nahi hu, [name]."
    susan "Par tum sach janane ke layak ho."
    show ep4 susanhome_050 with d
    susan "Baitho."
    call ep4_10_susanflashback from _call_ep4_10_susanflashback
    show ep4 susanhome_051 with d
    susan "Asal mein, tabhi maine tumhare message ka reply kiya tha."
    susan "Main event ke liye tumse kisi cheez mein help mangna chahti thi."
    show ep4 susanhome_052 with d
    susan "Par aaj jo kuch bhi maine suna, uske baad..."
    susan "Mujhe nahi pata ki main ab tumpe bharosa kar sakti hu ya nahi."
    show ep4 susanhome_053 with d
    susan "Mujhe aur Sue ko is baare mein sochna padega."
    show ep4 susanhome_055 with d
    simon "Main samajh gaya."
    simon "Mujhe lagta hai ab mujhe nikalna chahiye."
    show ep4 susanhome_056 with d
    susan "Wahi sabse behtar rahega."
    show ep4 susanhome_057 with d
    susan "Main tumhe darwaze tak chhod deti hu."
    stop music fadeout 5
    show ep4 susanhome_058 with d
    simon "Uski koi zaroorat nahi hai."
    simon "Main khud chala jaunga."
    jump ep4_11_suetalk
label ep4_09_susanhome_goodending:
    if choice_made('ep4_susanhome_i_was_spying_on_you'):
        show ep4 susanhome_135 with d
        simon "Hum exactly kahan ja rahe hain?"
        show ep4 susanhome_136 with fade
        susan "Main bas yeh sure karna chahti thi ki mere sar ke upar koi drones toh nahi udd rahe."
        show ep4 susanhome_137 with d
        simon "Theek hai. Main iske layak tha."
    else:
        show ep4 susanhome_048 with fade
        simon "Kya tum sach mein mujhe sab bataogi?"
    $ debug_other_path()
    show ep4 susanhome_049 with d
    susan "Tum sach janane ke layak ho."
    show ep4 susanhome_050 with d
    susan "Baith jao."
    call ep4_10_susanflashback from _call_ep4_10_susanflashback_1
    play music stay_lost_with_me fadeout 2 fadein 5 volume 0.45
    show ep4 susanhome_050 with d
    susan "Please, wapas baithte hain. Meri baat abhi khatam nahi hui hai."
    show ep4 susanhome_138 with d
    susan "Agar ye sab settle ho gaya hai, toh event ko lekar mujhe tumhari help chahiye thi."
    show ep4 susanhome_139 with d
    susan "Main extra paise dungi, of course."
    show ep4 susanhome_140 with d
    simon "(Pata nahi kyun, par mujhe kuch extra cash ki zaroorat toh hai hi.)"
    show ep4 susanhome_141 with d
    simon "Sahi hai. Main taiyar hu."
    show ep4 susanhome_142 with d
    susan "Bahut badhiya."
    susan "Mujhe tumse ek out-of-town delivery karwani hai."
    show ep4 susanhome_143 with d
    simon "Ummm... Bike pe...?"
    show ep4 susanhome_144 with d
    susan "Bilkul nahi."
    susan "Tum mere driver ke saath jaoge."
    susan "Aur party ke ek din baad tum wapas aa jaoge."
    show ep4 susanhome_140 with d
    simon "(Sahi nahi hai.)"
    if choice_made('ep3_07_cafe2_agree_to_help'):
        simon "(Maine Alyssa ko bola tha ki main uske group ke saath dance karunga.)"
        simon "(Par main Susan ko ye sab thodi bata sakta hu.)"
        show ep4 susanhome_148 with d
        simon "Actually, main nahi ja sakta."
        simon "Uss raat ke liye mere pehle se kuch important plans hain."
        show ep4 susanhome_150 with d
        susan "Achha, toh lagta hai mujhe time pe koi aur dhoondhna padega."
        susan "Plus, hum dono ko hi thoda space chahiye hoga taaki hum aaj ki baat pe dhyan de sakein."
        susan "Sayad yehi theek rahega."
        show ep4 susanhome_151 with d
        simon "Thank you, Susan."
    else:
        simon "(Mujhe us party mein jaana padega.)"
        simon "(Par paise bhi kaafi kaam aate.)"
        simon "(Ab main kya karu?)"
        menu:
            "Take the job"(True):
                $ ep4_susanhome_accept_the_job = True
                $ player_choice("ep4_susanhome_accept_the_job:true")
                show ep4 susanhome_145 with d
                simon "Theek hai. Main kar dunga."
                show ep4 susanhome_146 with d
                susan "Bahut badhiya."
                susan "Party wale din, main dopahar ke baad store pe tumhara wait karungi."
                show ep4 susanhome_147 with d
                simon "Samajh gaya."
            "Job mat lo":
                $ ep4_susanhome_refuse_work = True
                $ player_choice("ep4_susanhome_refuse_work:true")
                show ep4 susanhome_148 with d
                simon "Um... agar main na karu toh chalega kya?"
                show ep4 susanhome_149 with d
                susan "Oh... Achha, tumne kaam ke baare mein message kiya tha, toh mujhe laga tum job kar loge."
                show ep4 susanhome_150 with d
                susan "Khair, waqt aane par main kisi aur ko bhi dhoond lungi."
                susan "Aur waise bhi, hum dono ko thoda waqt chahiye hoga yeh sochne ke liye ki aaj humne kya baat ki."
                susan "Shayad yehhi behtar hai."
                show ep4 susanhome_151 with d
                simon "Thank you, Susan."
    show ep4 susanhome_152 with d
    simon "Theek hai, mujhe chalna chahiye."
    show ep4 susanhome_153 with d
    susan "Haan, bilkul."
    stop music fadeout 5
    show ep4 susanhome_154 with d
    susan "Apna din achha beitao, [name]."
    jump ep4_11_suetalk