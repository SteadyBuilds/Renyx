label ep4_16_university:
    if choice_made('ep4_dylanphone_i_want_style'):
        play music i_feel_good fadein 4 volume 0.32
        play sound car_stop_breakes volume 0.5
        show ep4 university_001 with d
        dylan "Aur... hum pahunch gaye!"
        show ep4 university_002 with d
        simon "Dylan..."
        simon "Maine socha bhi nahi tha yahan itni bheed hogi!"
        show ep4 university_003 with d
        dylan "Pfft."
        dylan "Mujhe toh laga tha tumhe style mein sab kuch karna tha."
        show ep4 university_004 with d
        simon "Haan, par..."
        show ep4 university_005 with d
        dylan "Aur apni hat mat bhulna."
        show ep4 university_006 with d
        simon "Chal, mujhe lagta hai yehi sab karne ke liye main maana tha."
        show ep4 university_007 with d
        dylan "Chalo shuru ho jate hain."
        play sound school_crowd volume 0.2 fadein 2
        show ep4 university_008 with wipeleft
        simon "(Mujhe lagta hai ab sab mujhe koi ajeeb samajh rahe honge.)"
        show ep4 university_009 with d
        simon "(Mere liye toh achha hi hai.)"
        show ep4 university_010 with d
        simon "Kya chal raha hai?"
        show ep4 university_011 with d
        student_uni_female "Hey."
        show ep4 university_012 with d
        dylan "Bro!"
        show ep4 university_013 with d
        dylan "Sahi hai."
        show ep4 university_014 with d
        dylan "Agli baar koi alag style try karke dekhna."
        show ep4 university_015 with d
        dylan "Trust me, bro. Ye hamesha kaam karta hai."
        show ep4 university_016 with d
        simon "Oh sach mein? Shayad main try karun..."
        stop sound fadeout 3
        show ep4 university_017 with d
        librarian "Gentlemen."
        show ep4 university_018 with d
        dylan "Ma'am." (what_bold=True)
        show ep4 university_019 with d
        librarian "Andar aane se pehle apni cap utaar dijiye."
        show ep4 university_020 with d
        dylan "Oh yaar..." (what_bold=True)
        show ep4 university_021 with d
        simon "Maza aa raha tha jab tak chal raha tha."
        jump ep4_16_university_library
    else:
        play music i_feel_good fadein 2 volume 0.32
        play sound car_stop_breakes volume 0.5
        show ep4 university_022 with d
        dylan "Chalo... aa gaye hum."
        show ep4 university_023 with d
        simon "Mujhe laga tha yahan aur log honge."
        show ep4 university_024 with d
        dylan "Yeh samajh lo campus ka backdoor hai."
        show ep4 university_025 with d
        dylan "Bas waisa maza nahi milega jo backdoor ke sath usually milta hai."
        show ep4 university_026 with d
        dylan "Agar tum mera matlab samajh rahe ho toh."
        show ep4 university_027 with d
        simon "Mere paas toh bolne ke liye kuch bacha hi nahi hai."
        show ep4 university_028 with d
        dylan "Kya? Pehle kabhi kisi ladki ke sath backdoor nahi gaye kya?"
        if choice_made('ep4_emilyvisit_anal'):
            show ep4 university_029 with d
            simon "Bohot baar gaya hu."
            show ep4 university_030 with d
            simon "Sach bolu toh, main kal hi ek ladki se mila tha..."
            show ep4 university_031 with d
            dylan "Mere bhai! Tum sach mein ek damdaar player ho yaar!"
            show ep4 university_032 with d
            dylan "Tum yahan bilkul set ho jaoge."
            dylan "Mujh par bharosa rakho."
            show ep4 university_033 with d
            dylan "Tumhe bas apne is purane dost Dylan ko follow karna hai."
        else:
            show ep4 university_034 with d
            simon "Mujhe toh yaad nahi..."
            show ep4 university_035 with d
            dylan "Bhai... aisi cheezein log nahi bhulte."
            show ep4 university_036 with d
            simon "Achha sach mein?"
            simon "Aur tumhe is baare mein bada tajurba hai kya?"
            show ep4 university_037 with d
            dylan "Umm..."
            show ep4 university_038 with d
            dylan "Pssht... Matlab samjha karo yaar."
            show ep4 university_039 with d
            simon "Mujhe sach mein kuch samajh nahi aa raha."
            show ep4 university_040 with d
            dylan "Sun, udhar dekh."
            show ep4 university_041 with d
            dylan "Lagta hai hume wahi jana hai."
            show ep4 university_042 with d
            simon "Kya? Kahan?"
            show ep4 university_043 with d
            simon "Abe, tumne abhi tak mere sawal ka jawab nahi diya!"
        $ debug_other_path()
        play sound school_crowd fadein 2 volume 0.5
        show ep4 university_044 with wipeleft
        dylan "Chal na. Library is taraf hai."
        show ep4 university_019_1 with d
        librarian "Library mein aane se pehle apni cap utaar do."
        show ep4 university_020_1 with d
        dylan "Bhai..." (what_bold=True)
        show ep4 university_021_1 with d
        simon "Jab tak chali, acchhi thi."
        show ep4 university_045 with d
        dylan "Tum pehle chalo, bro."
        stop sound fadeout 2
    $ debug_other_path()
label ep4_16_university_library:
    show ep4 university_046 with wipeleft
    simon "Tumhe pakka lagta hai ki hume yahan hona chahiye?"
    show ep4 university_047 with d
    dylan "Tumhara kya matlab hai?"
    stop music
    play sound shhh volume 0.35
    show ep4 university_048 with vpunch
    librarian "Shhhh!"
    show ep4 university_049 with d
    simon "*Whispering.* Mera matlab wahi tha."
    show ep4 university_050 with d
    simon "*Whispering.* Kya koi aisi class nahi hai jismein hume baithna chahiye tha?"
    simon "*Whispering.* Class chalana mushkil hoga agar sabko chup rehna hai."
    show ep4 university_051 with d
    dylan "Woh opening class? Woh boring cheez? Nahi yaar."
    dylan "Yahan time spend karna zyada behtar hai."
    show ep4 university_052 with d
    dylan "Waise, woh bhi yahan hai."
    show ep4 university_053 with d
    simon "Kaun hai woh?"
    play music corner_head fadeout 2 fadein 2 volume 0.32
    show ep4 university_054 with d
    chloe "H-hi, [name]."
    show ep4 university_055 with d
    simon "Oh! Hey, Chloe!"
    show ep4 university_056 with d
    simon "Tum theek ho na?"
    show ep4 university_057 with d
    chloe "Haan..."
    show ep4 university_058 with d
    chloe "Par main sorry kehna chahti thi."
    show ep4 university_059 with d
    simon "Sorry? Kis liye?"
    show ep4 university_060 with d
    chloe "Umm..."
    show ep4 university_061 with d
    dylan "Pata hai kya? Mujhe yaad aaya ki mere kuch zaroori kaam hain." (what_bold=True)
    show ep4 university_062 with d
    dylan "Baad mein milte hain, dosto." (what_bold=True)
    show ep4 university_063 with d
    simon "Sahi hai..."
    show ep4 university_064 with d
    simon "Toh..."
    show ep4 university_065 with d
    chloe "Us din ke liye sorry."
    chloe "Main thodi intense ho jaati hu jab main..."
    show ep4 university_066 with d
    chloe "...excited hoti hu."
    show ep4 university_067 with d
    chloe "Shayad maine tumhe kuch zyada hi push kar diya tha."
    if choice_made('ep3_sat_chloesex_continue'):
        show ep4 university_068 with d
        chloe "Lekin main bahut khush hu ki tumne mujhe waise hi accept kiya jaisi main hu."
        show ep4 university_069 with d
        chloe "Kabhi-kabhi ek open book ki tarah rehna tough ho jaata hai."
        show ep4 university_070 with d
        chloe "Uske liye thank you."
        show ep4 university_071 with d
        simon "Tumhe thank you bolne ki koi zaroorat nahi hai."
        show ep4 university_072 with None
        julia "Heeey, Twinkle T-"
        show ep4 university_073 with d
        julia "Oh."
        show ep4 university_074 with d
        simon "Hey, Julia!"
        show ep4 university_075 with d
        julia "Disturb karne ke liye sorry."
        if choice_made('ep2_julia_kiss'):
            show ep4 university_076 with d
            simon "(Oh fuck.)"
            show ep4 university_077 with d
            simon "(Ye situation bahut easily aafat ban sakti hai.)"
            show ep4 university_078 with d
            simon "(Soch, [name]. Soch!)"
            show ep4 university_079 with d
            chloe "Hi, main Chloe hu!"
            chloe "Main yahan ke naye freshmen jaise [name] ki help kar rahi hu."
            show ep4 university_080 with d
            chloe "Hai na?"
            show ep4 university_081 with d
            simon "(Waaoh. Thanks, Chloe!)"
            show ep4 university_082 with d
            simon "Sahi hai."
            show ep4 university_083 with d
            julia "Main Julia hu."
            julia "Tum sabko gale lagate ho, ya sirf unhe jo tumhe cute lagte hain?"
            show ep4 university_084 with d
            chloe "Kya?"
            show ep4 university_085 with d
            julia "Kuch nahi."
        $ debug_other_path()
    else:
        menu:
            "Yeh kuch zyada ho raha tha.":
                $ ep4_university_it_was_too_much = True
                $ player_choice("ep4_university_it_was_too_much:true")
                show ep4 university_086 with d
                simon "Tumne sach mein mujhe pareshan kar diya tha."
                simon "Mujhe laga nahi tha ki cheezein aisi ho jayengi."
                show ep4 university_087 with d
                chloe "Sorry."
                show ep4 university_088 with d
                simon "Theek hai. Yeh mera style nahi hai bas."
                show ep4 university_089 with d
                chloe "Main samajh gayi!"
            "It's fine"(True):
                $ ep4_university_its_fine = True
                $ player_choice("ep4_university_its_fine:true")
                show ep4 university_090 with d
                $ points_chloe += 1
                simon "Sab theek hai."
                simon "Mujhe bas laga ki tumne mujhe thoda dara diya tha."
                show ep4 university_091 with d
                chloe "Main samajh sakti hu tumhe aisa kyu laga."
                show ep4 university_092 with d
                chloe "Mujhe sach mein bahut bura lag raha hai."
                show ep4 university_093 with d
                simon "Koi baat nahi. Woh sab purani baat ho gayi hai."
        show ep4 university_094 with d
        julia "Arey, Twinkle Toes!"
        show ep4 university_095 with d
        julia "Aur tumhe bhi hello."
        show ep4 university_096 with d
        chloe "Hi, main Chloe hu! Kya tum [name] ke friend ho?"
        show ep4 university_097 with d
        julia "Haan, bilkul. Main hi hu."
        julia "Main Julia hu."
    $ debug_other_path()
    show ep4 university_098 with d
    julia "Achha laga tum aakhirkaar aa gaye."
    show ep4 university_099 with d
    chloe "Kyu? Tum class nahi aane ka soch rahe the kya?"
    show ep4 university_100 with d
    simon "Well... maine tumhe bataya nahi tha, par kal Lily ke sath sab kuch theek nahi raha."
    show ep4 university_101 with d
    chloe "Oh no! Kya hua?"
    show ep4 university_102 with d
    julia "Ruko. Kya ise bhi in sab baare mein pata hai?"
    show ep4 university_103 with d
    simon "Haan. Chloe is saare chakkar ko solve karne mein meri help kar rahi hai."
    show ep4 university_104 with d
    simon "Latest news yeh hai ki hum zyada baat nahi kar paaye..."
    show ep4 university_105 with d
    simon "...Aur shayad maine kuch boundaries cross kar di thi..."
    show ep4 university_106 with d
    simon "Fir usne mujhe apne apartment se nikaal diya."
    show ep4 university_107 with d
    chloe "Oh no! Ab tum kya karoge?"
    show ep4 university_108 with d
    chloe "Tumhare paas rehne ke liye jagah hai na?"
    show ep4 university_109 with d
    simon "Main abhi wohi sab figure out kar raha hu."
    simon "Par Dylan ne mujhe apne ghar rukne ke liye bola hai."
    if choice_made('points_chloe', 8):
        $ ep4_chloe_invite = True
        $ player_choice("ep4_chloe_invite:true")
        show ep4 university_110 with d
        chloe "Well... yeh kaam kar sakta hai..."
        show ep4 university_111 with d
        chloe "Par agar baat nahi bani, toh mere ghar pe ek extra room hai."
        show ep4 university_112 with d
        julia "Aah!"
        show ep4 university_113 with d
        chloe "Dylan ek achha dost hai, par main soch bhi nahi sakti ki woh kaisa roommate hoga."
        show ep4 university_114 with d
        chloe "Tum jo bhi decide karo, bas mujhe bata dena."
    else:
        show ep4 university_115 with d
        chloe "Ah, yeh toh achha hai!"
        chloe "Khushi hui ki tumne kam se kam yeh toh figure out kar liya."
    $ debug_other_path()
    show ep4 university_116 with d
    chloe "Waise, tum rehne ki jagah ke baare mein hamesha campus management se baat kar sakte ho."
    chloe "Unhe opening session mein in sab baato par baat karni chahiye."
    show ep4 university_117 with d
    simon "Sahi hai. Tum bhi wahin ja rahi ho kya?"
    show ep4 university_118 with d
    chloe "Nahi, woh sirf freshmen ke liye hai."
    show ep4 university_119 with d
    chloe "Par tumhe jaana chahiye."
    show ep4 university_120 with d
    simon "Theek hai phir."
    simon "Chalein kya, Julia?"
    show ep4 university_121 with d
    julia "Main toh pehle hi us taraf ja rahi thi."
    show ep4 university_122 with d
    simon "Help ke liye thanks, Chloe! Baad mein milte hain."
    show ep4 university_123 with d
    chloe "Milte hain, [name]."
    show ep4 university_124 with d
    chloe "Milke achha laga, Julia!"
    play music same_kind_of_paradise fadeout 3 fadein 2 volume 0.32
    if choice_made_skip_debug("ep4_chloe_invite"):
        show ep4 university_125 with wipeleft
        julia "Toh... matlab tum Chloe ke yahan ruk rahe ho?"
        show ep4 university_126 with d
        simon "Maine abhi tak decide nahi kiya hai."
        show ep4 university_127 with d
        julia "Woh kaafi pretty hai. Shayad tumhe rukna chahiye."
    show ep4 university_128 with d
    julia "Kitni buri baat hai ki main is living situation mein kuch help nahi kar sakti."
    show ep4 university_129 with d
    simon "Koi baat nahi, Julia."
    simon "Tumne pehle hi bahut kuch kiya hai, aaj mujhe yahan aane ki himmat jo di hai."
    simon "Sirf isike liye main hamesha grateful rahunga."
    if choice_made('points_julia', 5):
        $ ep4_julia_invite = True
        $ player_choice("ep4_julia_invite:true")
        show ep4 university_130 with d
        julia "Aww..."
        show ep4 university_131 with d
        julia "Tumhe pata hai... main apne ghar kisi ko nahi bula sakti."
        julia "Aur upar se ek ladka."
        show ep4 university_132 with d
        julia "Warna..."
        show ep4 university_133 with d
        julia "Meri mom roz raat ko TV par apne talk shows dekhti hain, aur woh hamesha raat ko 12 baje shuru hote hain."
        julia "Mujhe nahi lagta unhe sunai dega agar us time koi meri bedroom window se andar aa jaye."
        show ep4 university_134 with d
        simon "Kitna achha schedule hai unka..."
        show ep4 university_135 with d
        simon "Oh! Tum mujhe keh rahi ho ki -"
        show ep4 university_136 with d
        julia "Technically, main tumhe kuch nahi keh rahi..."
        julia "Main toh bas khud se baat kar rahi hu."
        show ep4 university_137 with d
        simon "Thanks, Julia. Main soch kar batata hu kya karna hai."
    $ debug_other_path()
    show ep4 university_138 with d
    julia "Lagta hai hum aa gaye."
    show ep4 university_139 with d
    simon "Tumhe pakka pata hai na yehi jagah hai?"
    show ep4 university_140 with d
    julia "Main genius hu, bhool gaye kya?"
    show ep4 university_141 with d
    simon "Sahi hai."
    simon "Toh phir jab tum genius ho, college kyun aayi ho?"
    show ep4 university_142 with d
    julia "Logon ko kuch motivation toh chahiye hi hoti hai, obviously."
    show ep4 university_143 with d
    simon "Ah, bilkul. Ye baat toh hai."
    show ep4 university_144 with d
    simon "(Opening session poori bakwas thi ki kya nahi karna chahiye.)"
    show ep4 university_145 with d
    simon "(Par pata nahi kyun usse Julia ka mood achha ho gaya.)"
    show ep4 university_146 with d
    simon "(Yeh dekh kar lagta hi nahi ki woh yahan ki nahi hai.)"
    show ep4 university_147 with wipeleft
    simon "(Jab use thoda aur time mila, toh woh Chloe aur Dylan ke sath bhi achhi tarah ghul-mil gayi.)"
    stop music fadeout 5
    show ep4 university_148 with d
    simon "(Is sab ki wajah se main apni baaki saari problems bhul hi gaya tha.)"
    show ep4 university_149 with d
    simon "(Almost.)"
    show ep4 university_150 with d
    simon "(Mujhe abhi Alyssa se bhi milna tha aur charity ball mein jaane ka koi tarika nikalna tha.)"
    jump ep4_17_alyssadance