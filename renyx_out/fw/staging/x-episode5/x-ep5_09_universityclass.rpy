label ep5_09_universityclass:
    play sound highschool_crowd1 volume 0.2
    stop music fadeout 10 
    play music radio_graffiti volume 0.4 fadein 5
    show ep5 universityclass_001 with wipeleft
    dylan "Well, pehle toh ye ki..."
    show ep5 universityclass_002 with d
    dylan "...yeh subject bohot hi zyada tough hai."
    stop sound fadeout 5
    play sound door_open_hard
    show ep5 universityclass_003 with d
    dylan "Aur doosra..."
    show ep5 universityclass_004 with d
    dylan "...professor kitni hot hai."
    show ep5 universityclass_005 with d
    simon "Kya ye sach mein kaam pe aise kapde pehen sakti hai?"
    show ep5 universityclass_006 with d
    dylan "Dude... Woh ek adult aur samajhdaar aurat hai."
    dylan "Woh jo chahe pehen sakti hai."
    show ep5 universityclass_007 with d
    dylan "Aur mujhe khushi hai ki use aise kapde pehenna pasand hai."
    show ep5 universityclass_008 with d
    professor "Namaste vidhiarthiyon!"
    professor "Sabka swagat hai."
    show ep5 universityclass_009 with d
    professor "Chahe woh naye chehre hon..."
    show ep5 universityclass_010 with d
    professor "...ya purane."
    show ep5 universityclass_011 with d
    dylan "Hello, professor." (what_bold=True)
    show ep5 universityclass_012 with d
    simon "(Inka andaz ekdum se fir se kaise badal gaya!)"
    show ep5 universityclass_013 with d
    professor "Please, sab log apni seat lo."
    show ep5 universityclass_014 with wipeleft
    professor "Apni pehli class mein, hum world economics ka overview dene wale hain..."
    show ep5 universityclass_015 with d
    dylan "*Whispers.* Dude..."
    show ep5 universityclass_016 with d
    dylan "*Whispers.* Sun. Dude..."
    show ep5 universityclass_017 with d
    simon "Kya hai?"
    show ep5 universityclass_018 with d
    dylan "Zara us ladki ko dekh."
    show ep5 universityclass_019 with d
    simon "Mujhe lagta hai maine ise kal dekha tha."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep5 universityclass_020 with d
        simon "Haan, mujhe pakka yaad hai!"
        show ep5 universityclass_021 with d
        simon "Ye wahi ladki hai jisne mujhe hi kaha tha!"
        show ep5 universityclass_022 with d
        dylan "Tum theek keh rahe ho!"
    show ep5 universityclass_023 with d
    dylan "Bro... idhar mat dekh... mujhe lag raha hai woh hume hi check out kar rahi hai."
    show ep5 universityclass_024 with d
    simon "Sach mein kar rahi hai kya?"
    show ep5 universityclass_025 with d
    dylan "Bro!"
    dylan "Maine tumhe mana kiya tha na dekhne se!"
    show ep5 universityclass_026 with d
    simon "Zara woh dekh!"
    simon "Uske paas ek friend bhi hai!"
    show ep5 universityclass_027 with d
    dylan "Shart laga le, uski friend bhi hot hogi."
    stop music fadeout 5
    show ep5 universityclass_028 with d
    simon "Lagta hai abhi pata chal hi jayega."
    simon "Mujhe lag raha hai woh idhar dekhne wali hai."
    show ep5 universityclass_029 with d
    dylan "Oh, main bas yeh chahta tha ki -"
    play music easy volume 0.4
    show ep5 universityclass_030 with d
    professor "Ki tum yeh class pass kar lo, umeed hai."
    show ep5 universityclass_031 with d
    dylan "Oh. Hello, ma'am." (what_bold=True)
    show ep5 universityclass_032 with d
    professor "Dylan, hai na?"
    show ep5 universityclass_033 with d
    professor "Dekhti hu tumne naya dost bana liya hai."
    show ep5 universityclass_034 with d
    professor "Aur tumhara naam kya hai?"
    show ep5 universityclass_035 with d
    simon "Mera naam [name] hai."
    show ep5 universityclass_036 with d
    professor "[name], kya tum mera lecture dhyan se sun rahe the..."
    show ep5 universityclass_037 with d
    professor "...ya kisi aur cheez mein busy the?"
    show ep5 universityclass_038 with d
    simon "Class pe hi sir, bilkul!"
    show ep5 universityclass_039 with d
    professor "Oh sach mein?"
    professor "Toh phir aaj ki class ka topic kya hai?"
    menu:
        "Stock market":
            $ ep5_universityclass_stock_market = True
            $ player_choice("ep5_universityclass_stock_market:true")
            show ep5 universityclass_040 with d
            simon "Yeh... stock market ke baare mein hai...?"
            show ep5 universityclass_041 with d
            professor "Stock market?"
            professor "ECON 101 ke pehle din hi?"
            show ep5 universityclass_042 with d
            professor "Tumhe kaafi smart hona chahiye jo itne advanced topics pe baat karna chahte ho."
            show ep5 universityclass_043 with d
            professor "Lagta hai tumhe hi class leni chahiye."
            show ep5 universityclass_044 with d
            simon "Maaf kijiye, professor."
            simon "Main ab se dhyan dunga."
            show ep5 universityclass_045 with d
            professor "Achha laga yeh sunkar."
        "International politics":
            $ ep5_universityclass_international_politics = True
            $ player_choice("ep5_universityclass_international_politics:true")
            show ep5 universityclass_046 with d
            simon "Hmm..."
            show ep5 universityclass_047 with d
            simon "International politics, zaroor."
            show ep5 universityclass_048 with d
            professor "International... politics?"
            show ep5 universityclass_049 with d
            professor "Tumhe sure hai na ki tum sahi class mein ho?"
            show ep5 universityclass_050 with d
            professor "Political science ki class theek bagal wale room mein hai."
            show ep5 universityclass_045 with d
            professor "Tumhe thoda aur dhyan dena chahiye."
        "World economics"(True):
            $ ep5_universityclass_world_economy = True
            $ player_choice("ep5_universityclass_world_economy:true")
            show ep5 universityclass_051 with d
            simon "Yeh world economics ke baare mein kuch tha."
            show ep5 universityclass_052 with d
            professor "World economics, hein...?"
            show ep5 universityclass_053 with d
            professor "Hmm..."
            show ep5 universityclass_054 with d
            professor "Toh fir tum sach mein dhyan de rahe the!"
            show ep5 universityclass_055 with d
            simon "(Holy shit. Mujhe yaad aa gaya!)"
            show ep5 universityclass_045 with d
            professor "Yeh jaan kar achha laga ki tum ek sath kai cheezein kar sakte ho."
        "Dylan se pucho":
            $ ep5_universityclass_ask_dylan = True
            $ player_choice("ep5_universityclass_ask_dylan:true")
            show ep5 universityclass_046 with d
            simon "Umm..."
            show ep5 universityclass_056 with d
            simon "Dylan?"
            show ep5 universityclass_057 with d
            dylan "World economics." (what_bold=True)
            show ep5 universityclass_058 with d
            dylan "Tum samjha rahe the ki kaise duniya ke doosre kone mein hone wali cheezein yahan hum par asar daalti hain." (what_bold=True)
            show ep5 universityclass_059 with d
            simon "(Wow...)"
            show ep5 universityclass_060 with d
            professor "Bahut b -"
            show ep5 universityclass_061 with d
            dylan "Jaise apne desh mein, jab kuch hota h -" (what_bold=True)
            show ep5 universityclass_062 with d
            professor "Yeh toh..."
            professor "Bohot ho gaya, Dylan. Thank you."
    $ debug_other_path()
    show ep5 universityclass_063 with d
    professor "Aage badhte hain..."
    play sound school_bell volume 0.7 
    show ep5 universityclass_064 with long_fade
    stop sound
    professor "Well, aaj ke liye bas itna hi, doston."
    play sound highschool_crowd1 volume 0.2 
    show ep5 universityclass_065 with d
    dylan "*Whispers.* Bro, yahan se nikalte hain aur un ladkiyon ko dhundhte hain."
    stop sound fadeout 5
    show ep5 universityclass_066 with d
    simon "Sahi idea hai."
    show ep5 universityclass_067 with d
    professor "Itni jaldi nahi, mister."
    show ep5 universityclass_068 with d
    simon "Huh?"
    show ep5 universityclass_069 with d
    professor "Tum jao, Dylan."
    professor "Tumhara dost abhi bas 1 minute mein join karega tumhe."
    show ep5 universityclass_070 with d
    dylan "Sorry, bro..." (what_bold=True)
    play sound door_open_hard
    show ep5 universityclass_071 with d
    professor "Kya main tumse ek baat kar sakti hu, [name]?"
    show ep5 universityclass_072 with d
    simon "(Aisa lag raha hai jaise ye mujhe koi option hi nahi de rahi.)"
    show ep5 universityclass_073 with d
    simon "Um... Zaroor."
    play sound dress_shirt_fold volume 0.5
    show ep5 universityclass_074 with d
    professor "Main seedhe point pe aati hu."
    show ep5 universityclass_075 with d
    professor "Uske jaisa mat banna."
    show ep5 universityclass_076 with d
    simon "Him?"
    show ep5 universityclass_077 with d
    professor "Dylan."
    show ep5 universityclass_078 with d
    professor "Hum uski harkatein isliye bardasht karte hain kyunki woh ek alag hi mahol se hai."
    professor "Lekin tumhare paas ye azaadi nahi hai."
    show ep5 universityclass_079 with d
    simon "(Ek alag mahol?)"
    simon "(Iska matlab yahan ke professors ko bhi lagta hai ki woh Russian hai?)"
    show ep5 universityclass_080 with d
    simon "(Mujhe lagne laga hai ki yahan kisi ke paas dimaag nahi hai.)"
    show ep5 universityclass_081 with d
    professor "Tum jaante ho... main samajhti hu kya chal raha hai."
    professor "Tum young ho, aur aas-paas kitni saari sundar ladkiyan ghoomti rehti hain."
    show ep5 universityclass_082 with d
    professor "Tumhara mood hai aur thoda maza karne ka mann hai."
    show ep5 universityclass_083 with d
    professor "Aur isme kuch galat bhi nahi hai."
    show ep5 universityclass_084 with d
    simon "(Kitni seedhi-saadi hai ye!)"
    show ep5 universityclass_085 with d
    professor "Tum mujhe bhi ghur rahe the."
    professor "Aur yeh theek bhi hai."
    show ep5 universityclass_086 with d
    professor "Lekin tum class ke beech mein bolte aur beech mein tok nahi sakte."
    professor "Aaj ke liye main tumhe chhod rahi hu, par ek baat yaad rakhna."
    show ep5 universityclass_087 with d
    professor "Main is subject mein tumhari lagwa sakti hu - aur woh bhi alag-alag tariko se."
    show ep5 universityclass_088 with d
    professor "Aur agar aisa hua, toh tumhara koi dost nahi bachega."
    professor "Bilkul Dylan ki tarah."
    show ep5 universityclass_089 with d
    simon "Wow..."
    show ep5 universityclass_090 with d
    professor "Hmm... Tumhare chehre se lag raha hai ki baat samajh aa gayi hai."
    professor "Lagta hai tumhare dost ki tarah tumhara dimaag khaali nahi hai."
    if choice_made('ep5_universityclass_world_economy'):
        show ep5 universityclass_091 with d
        professor "Tum class mein dhyan de rahe the aur tumne sahi jawab bhi de diya."
        professor "Ho sakta hai tum life mein kuch ban jao."
    $ debug_other_path()
    show ep5 universityclass_092 with d
    professor "Toh ab agla step yeh hona chahiye ki tum sorry bolo."
    show ep5 universityclass_091 with d
    professor "Warna tumhare liye problem ho sakti hai."
    professor "Toh tum kya kehte ho?"
    menu:
        "Defend Dylan"(True):
            $ ep5_universityclass_defend_dylan = True
            $ player_choice("ep5_universityclass_defend_dylan:true")
            show ep5 universityclass_093 with d
            simon "Usne mujhe bataya tha ki woh pehle bhi aapki class mein fail ho chuka hai. Kya yeh sach hai?"
            show ep5 universityclass_094 with d
            professor "Haan. Woh bilkul kisi kaam ka nahi hai."
            show ep5 universityclass_095 with d
            simon "Kya aapne use bhi waise hi dhamkaya tha jaise ab mujhe dhamka rahi hain?"
            show ep5 universityclass_096 with d
            professor "Kya?"
            show ep5 universityclass_097 with d
            simon "Suna aapne. Kya aapne usse bhi aise hi baat ki thi?"
            simon "Kya aapne use bhi bola tha ki agar usne aapke aage ghutne nahi tike toh aap uski life hell bana dengi?"
            show ep5 universityclass_098 with d
            professor "Tum kahan se kahan pahunch gaye."
            professor "Main toh bas tumhe thodi advice de rahi thi."
            professor "Par usne sunne se mana kar diya tha."
            show ep5 universityclass_099 with d
            simon "Aapko pata hi nahi hai ki woh kaun hai."
            simon "Ya woh kaise sochta hai."
            show ep5 universityclass_100 with d
            professor "Sochta hai? Woh insaan ek simple math problem tak solve nahi kar sakta tha."
            show ep5 universityclass_099 with d
            simon "Chahe woh aapka sabse intelligent student na ho, par woh ekdam solid dost hai."
            show ep5 universityclass_101 with d
            professor "Pata hai, maine tumhare andar potential dekha tha."
            show ep5 universityclass_102 with d
            professor "Par ab, mujhe sure nahi hai..."
            play sound dress_shirt_fold volume 0.4 
            show ep5 universityclass_103 with d
            professor "Dekho, pehle hi bol rahi hu, baad mein mat kehna."
            show ep5 universityclass_104 with d
            simon "Yeh sab abhi khatam nahi hua hai, hai na?"
            show ep5 universityclass_105 with d
            professor "Woh toh waqt batayega."
        "Sorry bolo":
            $ ep5_universityclass_apologize = True
            $ player_choice("ep5_universityclass_apologize:true")
            show ep5 universityclass_106 with d
            simon "Aap theek keh rahi hain."
            simon "Mujhe maaf kijiye, maine aapki class disturb ki."
            show ep5 universityclass_107 with d
            professor "Wah, yeh sunkar kitna achha laga!"
            professor "Kitni shandar shuruwat hai."
            show ep5 universityclass_108 with d
            professor "Mujhe pata hi tha ki tumhare andar kuch potential hai."
            show ep5 universityclass_109 with d
            professor "Ab yeh batao, kya tumhe kisi aur cheez ke liye bhi sorry bolna hai?"
            show ep5 universityclass_110 with d
            simon "Main... mujhe nahi lagta?"
            show ep5 universityclass_111 with d
            simon "(Yeh kis baare mein baat kar rahi hain?)"
            show ep5 universityclass_112 with d
            simon "(Maine aur kya galat kar diya?)"
            show ep5 universityclass_113 with d
            simon "(Oh...)"
            show ep5 universityclass_114 with d
            simon "Main wahi wali harkat abhi phir se kar raha hu, hai na?"
            show ep5 universityclass_115 with d
            professor "Haan, bilkul kar rahe ho."
            show ep5 universityclass_116 with d
            simon "Sorry."
            show ep5 universityclass_117 with d
            professor "Kis baat ke liye?"
            show ep5 universityclass_118 with d
            simon "Ghoorne ke liye."
            show ep5 universityclass_119 with d
            professor "Kisko ghoor rahe the?"
            show ep5 universityclass_120 with d
            simon "Aapke..."
            show ep5 universityclass_121 with d
            professor "Mere...?"
            show ep5 universityclass_122 with d
            simon "Aapko sach mein sunna hai kya?"
            show ep5 universityclass_123 with d
            professor "Obviously."
            professor "Warna ye sirf ek dikhave ki maafi bankar reh jati."
            show ep5 universityclass_124 with d
            simon "Theek hai."
            simon "Sorry ghoorne ke liye..."
            show ep5 universityclass_125 with d
            simon "...woh bhi aapke bade bade boobs ko!"
            show ep5 universityclass_126 with d
            professor "Ugh... Bilkul tameez nahi hai tummein."
            show ep5 universityclass_127 with d
            simon "Kya? Aap hi ne toh bola tha sach bolne ko!"
            show ep5 universityclass_128 with d
            professor "Haan, par isse better tarike se bhi toh bol sakte the."
            play sound dress_shirt_fold volume 0.4 
            show ep5 universityclass_129 with d
            professor "Khair, tummein abhi bhi potential hai."
            show ep5 universityclass_130 with d
            professor "Main aapse baad mein milti hu."
            show ep5 universityclass_131 with d
            simon "Potential?"
    $ debug_other_path()
    show ep5 universityclass_132 with d
    simon "Ye kis tarah ki baatein ho rahi hain?"
    jump ep5_10_afterclass