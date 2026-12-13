label ep4_13_hometoschool:
    play music train_ride fadein 2 volume 0.32
    if choice_made('ep4_suetalk_so_lets_go') or choice_made_skip_debug('ep4_suetalk_you_better_drive'):
        show ep4 hometoschool_001 with long_fade
        sue "Aa gaye hum. Home sweet home."
        if choice_made('ep4_sue_invite'):
            show ep4 hometoschool_002 with d
            sue "Well, abhi ke liye toh wahi hai."
            show ep4 hometoschool_003 with d
            sue "Main raat ko tumhe pick karne aungi."
            show ep4 hometoschool_004 with d
            simon "Thanks, Sue."
            show ep4 hometoschool_005 with d
            sue "Ummeed hai tumhe khana banana aur safai karna pasand aayega."
            show ep4 hometoschool_006 with d
            simon "Ruko. Hamari yeh baat nahi hui thi."
            show ep4 hometoschool_007 with d
            sue "Mera ghar, mere rules."
            play sound engine
            show ep4 hometoschool_008 with d
            simon "Ye kya..."
            show ep4 hometoschool_009 with d
            sue "Milte hain baad mein!"
        else:
            show ep4 hometoschool_010 with d
            simon "(Sahi mein. Home...)"
            show ep4 hometoschool_011 with d
            sue "Toh phir, kiska wait kar rahe ho?"
            show ep4 hometoschool_012 with d
            simon "Oh, right."
            show ep4 hometoschool_013 with d
            simon "Main bas kapde change karke yahin se bus pakadta hu."
            show ep4 hometoschool_014 with d
            sue "Phirse milte hain, [name]."
            play sound engine
            show ep4 hometoschool_015 with d
            simon "Milte hain..."
        $ debug_other_path()
    show ep4 hometoschool_016 with wipeleft
    simon "(Aaj ka din bahut important hai.)"
    show ep4 hometoschool_017 with d
    simon "(Phir bhi, in char deewariyon ke andar aate hi mujhe ajeeb sa feel hone lagta hai.)"
    show ep4 hometoschool_018 with d
    simon "(Hmm...)"
    show ep4 hometoschool_019 with d
    simon "(Yeh Emily ka apartment hai.)"
    show ep4 hometoschool_020 with d
    simon "(Aur yeh rahi meri key.)"
    show ep4 hometoschool_021 with d
    simon "(Pata nahi agar...?)"
    menu:
        "Try the key"(True):
            $ ep4_hometoschool_test_the_key = True
            $ player_choice("ep4_hometoschool_test_the_key:true")
            show ep4 hometoschool_022 with d
            simon "(Dekhte hain...)"
            show ep4 hometoschool_023 with d
            simon "(Lag gayi!)"
            play sound door_locking 
            show ep4 hometoschool_024 with d
            simon "(Par ghum nahi rahi.)"
            show ep4 hometoschool_025 with d
            simon "(Wahi scene hai jo doosri key ke sath tha jo maine apne door pe try ki thi.)"
            show ep4 hometoschool_026 with d
            simon "(Toh kya woh doosri key jo usne mujhe di thi, uske room ka door kholti hai?)"
            show ep4 hometoschool_027 with d
            simon "(Yeh sunke lagta toh hai ki Emily hi aisa kuch karegi.)"
        "Try mat karo.":
            $ ep4_hometoschool_do_not_test = True
            $ player_choice("ep4_hometoschool_do_not_test:true")
            simon "(Rehne do, better hai.)"
            show ep4 hometoschool_027 with d
            simon "(Emily se jitna door rahoon, utna achha hai.)"
    show ep4 hometoschool_029 with d
    simon "(Chalo, kam se kam meri key toh kaam kar rahi hai.)"
    show ep4 hometoschool_030 with d
    simon "(Ab bas ye dekhna hai ki is baar koi andar hai ya nahi.)"
    play sound car_door_open
    show ep4 hometoschool_031 with d
    show ep4 hometoschool_031_1 with d
    show ep4 hometoschool_031 with d
    simon "Hmm..."
    show ep4 hometoschool_032 with d
    simon "(Sahi hai.)"
    simon "(Koi nahi hai yahan.)"
    show ep4 hometoschool_033 with d
    simon "(Aise hi hona chahiye.)"
    play sound bed_movement_1
    show ep4 hometoschool_034 with d
    simon "(Finally thoda time mila hai dimaag clear karne ke liye.)"
    play sound phone_vibrate2 volume 0.6
    show ep4 hometoschool_035 with d
    simon "(Maine jaldi bol diya.)"
    stop sound
    show ep4 hometoschool_036 with d
    simon "Hello?"
    show ep4 hometoschool_037 with d
    simon "Oh! Hey, Alyssa!"
    show ep4 hometoschool_038 with d
    alyssa "Hi, [name]!"
    alyssa "Mujhe yaad tha tumne kaha tha ki aaj tumhari class ka pehla din hai, toh main tumhe badhai dena chahti thi!"
    show ep4 hometoschool_039 with d
    alyssa "Excited ho na?"
    show ep4 hometoschool_040 with d
    simon "Excited shayad sahi word nahi hoga..."
    show ep4 hometoschool_041 with d
    alyssa "Oh haan? Kuch hua kya?"
    show ep4 hometoschool_042 with d
    simon "Haan... mere rehne ki jagah ko lekar thodi problem ho gayi hai." (what_italic=True)
    show ep4 hometoschool_043 with d
    alyssa "Oh. Ye toh serious lag raha hai."
    alyssa "Kya hua?"
    show ep4 hometoschool_044 with d
    simon "Mujhe bas rehne ke liye koi doosri jagah dhoondhni padegi..."
    show ep4 hometoschool_045 with d
    simon "...aur woh bhi kaafi jaldi."
    show ep4 hometoschool_043 with d
    alyssa "Oh no!"
    alyssa "Par kyun?"
    show ep4 hometoschool_046 with d
    alyssa "Tumne toh mujhe pareshan hi kar diya!"
    show ep4 hometoschool_047 with d
    simon "Nahi, nahi. Pareshan hone ki koi zaroorat nahi hai." (what_italic=True)
    simon "Main sambhal lunga." (what_italic=True)
    show ep4 hometoschool_048 with d
    alyssa "Tumne college ke hostel rooms check kiye kya?"
    show ep4 hometoschool_049 with d
    simon "Yahan aane se pehle maine socha tha is baare mein."
    simon "Mujhe bataya gaya tha ki college ko ye sab check karne mein 1 hafta lagta hai."
    show ep4 hometoschool_050 with d
    simon "Mera mamla thoda zyada zaroori hai."
    show ep4 hometoschool_051 with d
    alyssa "Oh yaar..."
    alyssa "Matlab mamla kaafi serious hai."
    show ep4 hometoschool_052 with d
    alyssa "Par please, is wajah se apna bada din kharab mat hone dena!"
    if choice_made('points_alyssa', 5):
        $ ep4_alyssa_invite = True
        $ player_choice("ep4_alyssa_invite:true")
        show ep4 hometoschool_053 with d
        alyssa "Maine actually ek madad maangne ke liye call kiya tha, par ab lagta hai ye kisi aur cheez ke liye achha mauka hai."
        show ep4 hometoschool_054 with d
        simon "Achha sach mein? Kaisi madad?" (what_italic=True)
        show ep4 hometoschool_055 with d
        alyssa "Well, usse pehle, shayad mere paas tumhari problem ka hal ho."
        show ep4 hometoschool_056 with d
        alyssa "Agar kuch din ki baat hai, toh tum dance studio mein ruk sakte ho."
        alyssa "Zyada bada nahi hai, par wahan bathroom aur sone ke liye jagah mil jayegi."
        show ep4 hometoschool_058 with d
        simon "Wow!"
        simon "Seriously? Main sach mein wahan ruk sakta hu?"
        show ep4 hometoschool_059 with d
        alyssa "Bilkul! Par abhi turant decide karne ki zaroorat nahi hai."
        show ep4 hometoschool_060 with d
        alyssa "Actually, mujhe lagta hai pehle woh favour maangna chahiye jo mujhe chahiye."
    else:
        show ep4 hometoschool_055 with d
        alyssa "Mujhe pata hai tum ye sab sambhal loge."
        show ep4 hometoschool_056 with d
        alyssa "Tumne kitna kuch achieve kiya hai aur yahan tak aaye ho!"
        show ep4 hometoschool_061 with d
        simon "Haan. Shayad kiya hai maine."
        show ep4 hometoschool_062 with d
        simon "Waise, tumhari life mein kaisa chal raha hai?"
        show ep4 hometoschool_060 with d
        alyssa "Acha, theek hai!"
        alyssa "Mujhe tumse ek favour maangna tha."
    $ debug_other_path()
    show ep4 hometoschool_063 with d
    alyssa "Toh, is hafte woh event hai jiska maine zikr kiya tha."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep4 hometoschool_064 with d
        alyssa "Toh hume practice shuru karni padegi."
    else:
        show ep4 hometoschool_065 with d
        alyssa "Aur mujhe pata hai tumne kaha tha tumhe hissa nahi lena, toh main zor nahi daalungi."
        show ep4 hometoschool_066 with d
        alyssa "Par jabki tumhe steps pehle se aate hain, toh maine socha..."
    $ debug_other_path()
    show ep4 hometoschool_067 with d
    alyssa "Kya tum practice mein help karna chahoge?"
    show ep4 hometoschool_068 with d
    simon "Uh, main kaise help kar sakta hu?"
    simon "Tumhe mujhse zyada pata hai."
    show ep4 hometoschool_069 with d
    alyssa "Um, waise... tumne woh step zyada achha kiya tha."
    show ep4 hometoschool_070 with d
    alyssa "Tumhari body language ekdum sahi thi."
    alyssa "Bilkul real wale ke jaisi."
    show ep4 hometoschool_071 with d
    simon "Sach mein? Par tumne toh kaha tha ki mujhe abhi aur kaam karne ki zaroorat hai." (what_italic=True)
    show ep4 hometoschool_072 with d
    alyssa "Main tumhare natural talent se thodi jealous ho gayi thi... Shayad isliye maine woh sab kaha."
    show ep4 hometoschool_073 with d
    alyssa "Par sach yeh hai ki woh lagbhag badhiya tha."
    show ep4 hometoschool_074 with d
    simon "Yeh event... kya woh charity party hai?"
    show ep4 hometoschool_075 with d
    alyssa "Haan! Tumhe kaise pata chala?" (what_italic=True)
    show ep4 hometoschool_076_1 with d
    pause
    show ep4 hometoschool_076 with d
    simon "Susan, jo is event ko organize kar rahi hain, woh meri boss hain."
    show ep4 hometoschool_077 with d
    alyssa "Oh, ab samajh aaya." (what_italic=True)
    show ep4 hometoschool_078 with d
    simon "(Hmm... Matlab yeh sach mein wahi event hai.)"
    show ep4 hometoschool_079 with d
    simon "(Shayad agar main Alyssa ki help karu toh mujhe thodi aur info mil jaye.)"
    show ep4 hometoschool_080 with d
    simon "Theek hai. Main apni taraf se puri koshish karunga."
    show ep4 hometoschool_081 with d
    alyssa "Sach mein? Yeh toh bohot zabardast hai!"
    show ep4 hometoschool_082 with d
    alyssa "Bas ek choti si problem hai..."
    show ep4 hometoschool_083 with d
    simon "Woh kya hai...?"
    show ep4 hometoschool_084 with d
    alyssa "Yeh aaj hi karna padega."
    alyssa "Sab theek hai na?"
    show ep4 hometoschool_085 with d
    simon "Bas, mujhe jaldi class ke liye nikalna hoga..."
    show ep4 hometoschool_086 with d
    simon "Lekin aaj raat ka kya plan hai?"
    simon "Tumhe theek lagega na?"
    show ep4 hometoschool_087 with d
    alyssa "Ekdum perfect! Main wait karungi."
    show ep4 hometoschool_088 with d
    simon "Theek hai." (what_italic=True)
    show ep4 hometoschool_089 with d
    alyssa "Hmm."
    simon "Alyssa? Tumne kuch kaha kya?" (what_italic=True)
    show ep4 hometoschool_090 with d
    alyssa "Umm... Nahi."
    show ep4 hometoschool_091 with d
    alyssa "Main bas..."
    show ep4 hometoschool_092 with d
    alyssa "Mujhe sach mein ummeed hai ki hum is event mein accha perform karenge."
    show ep4 hometoschool_093 with d
    alyssa "Isse studio ko kaafi acchi publicity mil jayegi."
    show ep4 hometoschool_094 with d
    alyssa "Aur pata hi nahi hume iski kitni zaroorat hai."
    show ep4 hometoschool_095 with d
    simon "Main apni poori koshish karunga." (what_italic=True)
    show ep4 hometoschool_094 with d
    alyssa "Thank you, [name]."
    show ep4 hometoschool_096 with d
    alyssa "Baad mein milte hain."
    show ep4 hometoschool_097 with d
    alyssa "Mujhe sach mein hope hai ki ye sab theek ho jaye."
    show ep4 hometoschool_098 with d
    alyssa "Mujhe iski zaroorat hai."
    show ep4 hometoschool_099 with d
    if not_english():
        "Naye Management Ke Antargat" (what_italic=True)
    else:
        pause
    jump ep4_14_dylanphone