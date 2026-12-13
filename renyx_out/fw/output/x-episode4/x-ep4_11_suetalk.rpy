label ep4_11_suetalk:
    if not choice_made('ep2_sue_stop') and not choice_made_skip_debug('ep4_susanhome_suespy1') and not choice_made_skip_debug('ep4_susanhome_suespy2'):
        show ep4 suetalk_001 with long_fade
        sue "Sun, chutiye." (what_italic=True)
        play music tell_me_lies fadein 2 volume 0.37
        show ep4 suetalk_002 with d
        simon "Kya...?"
        show ep4 suetalk_003 with d
        sue "Haan, tumse hi baat kar rahi hu."
        show ep4 suetalk_004 with d
        sue "Kya ye sach hai?"
        show ep4 suetalk_005 with d
        simon "Kya sach hai?"
        show ep4 suetalk_006 with d
        sue "Kya tumhe sach mein yaaddasht chali gayi hai?"
        show ep4 suetalk_007 with d
        simon "(Sahi hai! Isne lagta hai suna nahi tha!)"
        show ep4 suetalk_008 with d
        simon "tumhe ye kahan se mila?"
        show ep4 suetalk_009 with d
        sue "Jab tum dono baat kar rahe the, tab main auntie ka samaan check kar rahi thi."
        show ep4 suetalk_010 with d
        sue "Tumne mujhe bataya kyu nahi?"
        show ep4 suetalk_011 with d
        simon "Aisi cheez thodi hai jo kisi se milte hi bata doon."
        simon "Par haan, sach hai."
        show ep4 suetalk_012 with d
        sue "Toh matlab tumhe apna past bilkul yaad nahi hai."
        show ep4 suetalk_013 with d
        simon "Wahi toh..."
        show ep4 suetalk_014 with d
        sue "Toh phir toh aisa lagta hai jaise tumhara janm kal hi hua ho."
        show ep4 suetalk_015 with d
        simon "Matlab, agar is tarah se dekho toh..."
        show ep4 suetalk_016_1 with d
        pause 0.5
        show ep4 suetalk_016 with d
        sue "Tumne kabhi gaadi chalana seekhi hai ya nahi?"
        play sound door_car
        show ep4 suetalk_017 with d
        simon "Pata nahi, yaad nahi."
        play sound door_car2
        show ep4 suetalk_018 with d
        sue "Achha."
        sue "Baitho andar."
        show ep4 suetalk_019 with d
        simon "Tum kya kar rahi ho?"
        show ep4 suetalk_020 with d
        sue "Thoda achha ban rahi hu."
        sue "Main tumhe campus tak lift de deti hu."
        show ep4 suetalk_021 with d
        sue "Par usse pehle, main tumhe driving ki kuch baatein sikhaungi."
        show ep4 suetalk_022 with d
        simon "Kya?! Par mujhe toh is baare mein kuch bhi nahi pata -"
        show ep4 suetalk_023 with d
        sue "Tumhe actually nahi pata ki tumhe pata hai ya nahi. Hai na?"
        show ep4 suetalk_024 with d
        simon "Kya kaha?"
        show ep4 suetalk_025 with d
        sue "Wahi toh main keh rahi hu."
        sue "Chalo."
        show ep4 suetalk_026 with d
        sue "Is time pe sadkein kaafi khali hoti hain."
        show ep4 suetalk_027 with fade
        sue "Aur tension mat lo. Main tumhe road pe drive nahi karne dungi."
        sue "Main toh bas chahti hu ki tum kuch figure out karo."
        show ep4 suetalk_028 with d
        sue "Tum kya kehte ho?"
        menu:
            "Drive"(True):
                $ ep4_suetalk_so_lets_go = True
                $ player_choice("ep4_suetalk_so_lets_go:true")
                $ points_sue += 1
                show ep4 suetalk_029 with d
                simon "Main yeh kar sakta hu!"
                show ep4 suetalk_030 with d
                sue "Toh pehle, tumhe -"
                play sound car_accelerating volume 0.8 
                show ep4 suetalk_031 with d
                simon "Relax."
                simon "Main sambhal lunga."
                show ep4 suetalk_032 with d
                pause 0.7
                show ep4 suetalk_033 with d
                pause 0.7
                stop sound fadeout 1
                show ep4 suetalk_034 with d
                simon "Toh?"
                show ep4 suetalk_035 with d
                sue "Wow."
                sue "Tumne literally sab kuch galat kiya."
                show ep4 suetalk_036 with d
                sue "Par try karna cute tha tumhara."
            "Mat chalao":
                $ ep4_suetalk_you_better_drive = True
                $ player_choice("ep4_suetalk_you_better_drive:true")
                show ep4 suetalk_037 with d
                simon "Pata nahi, Sue."
                simon "Mujhe yeh koi accha idea nahi lag raha."
                show ep4 suetalk_038 with d
                sue "Darpok."
                show ep4 suetalk_039 with d
                sue "Thik hai, waise bhi main iske sath kahan ja rahi thi."
        show ep4 suetalk_040 with d
        sue "Mujhe karne do."
        show ep4 suetalk_041 with d
        simon "Oh..."
        show ep4 suetalk_042 with d
        simon "(Sahi hai.)"
        show ep4 suetalk_043 with d
        sue "Dumbass."
        play sound engine_start volume 0.8 
        show ep4 suetalk_044 with d
        simon "Hehe."
        stop sound fadeout 3
        show ep4 suetalk_045 with long_fade
        simon "Toh..."
        show ep4 suetalk_046 with d
        simon "Ye achanak se itna pyaar aur care kahan se aa gayi?"
        show ep4 suetalk_047 with d
        simon "Wahan piche tum thodi upset lag rahi thi."
        show ep4 suetalk_048 with d
        sue "Haan. Par jab mujhe pata chala ki tumhe yaaddasht ki problem hai, toh maine socha."
        show ep4 suetalk_049 with d
        sue "Jo baatein tumhe yaad hi nahi, unke liye main tumhe blame nahi kar sakti."
        show ep4 suetalk_050 with d
        sue "Mera koi right nahi banta."
        show ep4 suetalk_051 with d
        sue "Toh maine socha ki kuch acha kar liya jaye."
        show ep4 suetalk_052 with d
        simon "Mujhe college drop karke?"
        play sound car_engine_off volume 0.4
        show ep4 suetalk_053 with d
        sue "Haan..."
        sue "Par main pehle tumhe kahin aur le jana chahti thi."
        show ep4 suetalk_054 with d
        stop music fadeout 3
        sue "Auntie ko lagta hai ki unke ghar ke paas best view hai."
        sue "Par main ek aur jagah janti hu."
        play sound door_car
        show ep4 suetalk_055 with d
        sue "Hum aa gaye."
        play sound beach fadein 2 volume 0.16 loop
        show ep4 suetalk_056 with fade
        simon "Wow. Bura nahi hai."
        show ep4 suetalk_057 with d
        sue "Zra paas se dekho."
        show ep4 suetalk_058 with d
        simon "Hum yahan kya kar rahe hain?"
        stop sound fadeout 5
        show ep4 suetalk_059 with d
        queue music [is_it_alright, could_i_believe] volume 0.4
        sue "Main aksar yahan sochne aati hu."
        sue "Aur main yeh soch rahi thi ki..."
        show ep4 suetalk_060 with d
        sue "Accidents waise ache nahi hote, par tumhe apne accident ke baad ek fresh start ka chance mila."
        sue "Aur mujhe pata hai ki yeh tumhari choice nahi thi."
        show ep4 suetalk_061 with d
        sue "Par abhi mere paas ek choice hai."
        show ep4 suetalk_062 with d
        sue "Mere parents ko kabhi meri parwaah nahi thi."
        sue "Main zyadaatar time ghar par akeli hi rehti thi."
        sue "Mere family mein sirf Uncle Charlie hi ek aise insaan the jo mujhe hasaate the."
        show ep4 suetalk_063 with d
        sue "Toh jab woh nahi rahe, mere parents ke saath cheezein aur bhi kharaab ho gayin."
        show ep4 suetalk_064 with d
        sue "Par shayad main bhi unke liye cheezein mushkil bana rahi thi."
        sue "Isliye main Aunt Susan ke baare mein yeh sab bhoolna chahti hu."
        sue "Main nahi chahti ki tum ab uske baare mein aur pata lagao."
        show ep4 suetalk_065 with d
        simon "Samjho ho gaya."
        simon "Waise bhi woh jo kuch kehna chahti thi, main sab sun chuka hu."
        show ep4 suetalk_066 with d
        simon "Par tumhare baare mein aur jaan kar achha laga."
        simon "Jo burayee ya kharaab experiences hote hain, woh bhi humara hissa ban jaate hain."
        show ep4 suetalk_067 with d
        simon "Aur mujhe tumhare parents ke liye bura laga."
        simon "Mujhe idea hi nahi tha ki woh aise hain."
        show ep4 suetalk_068 with d
        sue "Aisa lagta hai jaise main wahan hoti hi nahi hu."
        show ep4 suetalk_069 with d
        sue "Main chahe - pata nahi - ghar mein koi haathi bhi le aaun, toh bhi unhe koi fark nahi padega."
        sue "Unhe pata bhi nahi chalega."
        show ep4 suetalk_070 with d
        simon "(Oh...)"
        show ep4 suetalk_071 with d
        simon "Agar haathi ki jagah koi insaan ho toh?"
        show ep4 suetalk_072 with d
        sue "Aisa lagega jaise woh exist hi nahi karte."
        show ep4 suetalk_073 with d
        sue "Kyun? Tumhe rukne ke liye koi jagah chahiye ya kuch aur?"
        menu:
            "Ask to stay at her place"(True) if points_sue >= 7 or config.developer:
                $ ep4_sue_invite = True
                $ player_choice("ep4_sue_invite:true")
                show ep4 suetalk_074 with d
                simon "Haan, thoda theek hi samajh lo."
                show ep4 suetalk_075 with d
                sue "Oh sachhi?"
                show ep4 suetalk_076 with d
                simon "Please?"
                simon "Bas tab tak jab tak main koi doosri jagah na dhoond lu."
                show ep4 suetalk_077 with d
                sue "Kyun? Tumhare purane room ko kya hua?"
                show ep4 suetalk_078 with d
                simon "Well..."
                show ep4 suetalk_079 with d
                sue "Pata hai kya? Mujhe jaanna hi nahi hai."
                show ep4 suetalk_080 with d
                sue "Theek hai. Tum kuch dinon ke liye mere yahan ruk sakte ho."
                show ep4 suetalk_081 with d
                simon "Sach mein?"
                show ep4 suetalk_082 with d
                sue "Haan, par koi ulte-seedhe khayaal mat laana."
                sue "Apna khana khud banaoge aur apna saara saaman khud sametoge."
                show ep4 suetalk_083 with d
                sue "Main kisi ki maid nahi hu."
                show ep4 suetalk_084 with d
                simon "Thank you, Sue."
                simon "Main apna khud dhyan rakh lunga."
                show ep4 suetalk_085 with d
                simon "Tumhe pakka lagta hai na ki tumhare parents ko koi problem nahi hogi?"
                show ep4 suetalk_086 with d
                sue "Agar unhe pata chal bhi gaya... toh aur bhi accha hai."
                sue "Woh gussa toh honge, par tumse is baare mein kuch kahenge nahi."
                show ep4 suetalk_087 with d
                simon "Samajh gaya."
                show ep4 suetalk_088 with d
                simon "Aur ek baat, tum sach mein bohot kharab maid banti."
                show ep4 suetalk_089 with d
                sue "Kya? Main toh ekdum zabardast maid ban sakti hu agar dhyan dun toh."
                show ep4 suetalk_090 with d
                simon "Hmmm..."
                show ep4 suetalk_091 with d
                sue "Tumhare is gande dimaag mein kya chal raha hai?"
                show ep4 suetalk_092 with white_fade
                simon "Kuch nahi..."
                show ep4 suetalk_093 with d
                sue "Haan haan. Pata hai mujhe, kuch gandi baat hi soch rahe hoge."
                show ep4 suetalk_094 with white_fade
                simon "Bilkul nahi."
                show ep4 suetalk_095 with d
                sue "Achha?"
                show ep4 suetalk_096 with d
                sue "Toh fir ye kya tha?"
                show ep4 suetalk_097 with d
                sue "Maine abhi 1 minute pehle tumhe apna roommate banaya hai, aur tum abhi se mere sath soney ke baare mein sochne lage?"
                menu:
                    "Yeah"(True):
                        $ ep4_suetalk_yea = True
                        $ player_choice("ep4_suetalk_yea:true")
                        jump ep4_12_suesex
                    "Nahi, sorry":
                        $ ep4_suetalk_no = True
                        $ player_choice("ep4_suetalk_no:true")
                        pass
            "Mat poocho":
                $ ep4_suetalk_do_not_ask = True
                $ player_choice("ep4_suetalk_do_not_ask:true")
                show ep4 suetalk_098 with d
                simon "Nahi. Bhool jao ki maine kuch kaha bhi tha."
                show ep4 suetalk_099 with d
                sue "Tum theek ho na?"
                show ep4 suetalk_100 with d
                simon "Haan bhi aur na bhi."
                simon "Par main theek ho jaunga."
                show ep4 suetalk_101 with d
                simon "Abhi ke liye, main kisi aur topic pe baat karna chahta hu."
                show ep4 suetalk_102 with d
                sue "Jaisi tumhari marzi."
                show ep4 suetalk_103 with d
                sue "Tum kaafi tense aur pareshan lag rahe ho."
                sue "Kya sach mein tumhare dimaag mein itna kuch chal raha hai?"
                show ep4 suetalk_104 with d
                simon "Haan, mere dimaag mein kaafi kuch chal raha hai - mere dad, Susan, aur kuch baaki logon ke baare mein."
                show ep4 suetalk_105 with d
                sue "Hmm. Dekho zara, khud pe hi gaur kar rahe ho."
                sue "Mujhe laga tha ladke sirf apni horniness se hi sochte hain."
                show ep4 suetalk_106 with d
                simon "Hum sirf 90 percent time sex ke baare mein sochte hain."
                simon "Baaki ka 10 percent baaki cheezon ke liye hota hai."
                show ep4 suetalk_107 with d
                sue "Aisa hai kya?"
                show ep4 suetalk_097 with d
                sue "Aur agar main ye karu toh?"
                sue "Ab tumhara dimaag kahan ja raha hai?"
                menu:
                    "The ninety percent (Sex)"(True):
                        $ ep4_suetalk_90 = True
                        $ player_choice("ep4_suetalk_90:true")
                        jump ep4_12_suesex
                    "Woh 10 percent (Baaki cheezein)":
                        $ ep4_suetalk_10 = True
                        $ player_choice("ep4_suetalk_10:true")
                        pass
        show ep4 suetalk_108 with d
        simon "Sorry, Sue."
        simon "Mera dimaag ek pal ke liye kahin aur chala gaya tha."
        show ep4 suetalk_109 with d
        sue "Oh? Kuch serious?"
        show ep4 suetalk_110 with d
        simon "Haan. Family problems sirf tumhari nahi hain."
        show ep4 suetalk_111 with d
        sue "Waise tumhare father ko hua kya tha?"
        show ep4 suetalk_112 with d
        simon "Yehi woh question hai jo main in pichle kuch saalon se khud se puch raha hu."
        show ep4 suetalk_113 with d
        sue "Sahi hai..."
        show ep4 suetalk_114 with d
        sue "Mujhe lagta hai hum dono hi apne fathers ke peeche pagal hain."
        stop sound fadeout 5
        show ep4 suetalk_115 with d
        simon "Tum shayad akeli aisi insaan ho jo mujhe sach mein samajhti ho."
        show ep4 suetalk_116 with d
        sue "Shayad."
        show ep4 suetalk_117 with d
        simon "Pata hai... jab tum chaho na, toh kaafi sweet ho sakti ho."
        stop music
        play sound hitting_leather
        show ep4 suetalk_118 with hpunch
        simon "Ouch!"
        show ep4 suetalk_119 with d
        simon "Tumhe ye sab karne ki kya zaroorat thi?!"
        show ep4 suetalk_120 with d
        sue "Dumbass."
        play sound door_car
        show ep4 suetalk_121 with d
        simon "Ouch..."
        play sound door_car2
        show ep4 suetalk_122 with d
        sue "Chalo. Main tumhe wapas chod deti hu."
        show ep4 suetalk_123 with d
        simon "Ah, sahi hai!"
        show ep4 suetalk_124 with wipedown
        simon "Waise, uske liye thanks."
    else:
        show ep4 suetalk_125 with long_fade
        simon "(Sab kuch kitna achhe se khatam hua.)"
        play music game_changer_2 volume 0.45
        play sound engine volume 0.5 
        show ep4 suetalk_126 with None
        simon "Yeh kya -?"
        play sound car_fast volume 0.5
        show ep4 suetalk_127 with None
        pause 1.5
        show ep4 suetalk_128 with vpunch
        stop sound fadeout 3
        sue "Asshole!"
        show ep4 suetalk_129 with d
        simon "Kya the fuck...?"
        show ep4 suetalk_130 with d
        simon "(Pagal ho gayi hai ye!)"
        stop music fadeout 3
        show ep4 suetalk_131 with d
        simon "(Damn. Pura time waste ho gaya.)"
        simon "(Kam se kam abhi subah hi hai.)"
        show ep4 suetalk_132 with long_fade
        simon "(Hope karta hu ki abhi ka din thoda behtar ho.)"
        show ep4 suetalk_133 with fade
        simon "(Kam se kam campus jaldi pahonch jaunga.)"
    jump ep4_13_hometoschool