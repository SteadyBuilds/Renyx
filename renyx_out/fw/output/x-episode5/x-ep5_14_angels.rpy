label ep5_14_angels:
    play music why_you_do_this fadein 3 volume 0.4
    show ep5 angels_001 with wiperight
    simon "(Mere paas thoda extra time tha, toh maine socha university ke rehne ki jagah ke baare mein thoda pata kar lu.)"
    show ep5 angels_002 with d
    simon "(Lekin unke paas mere liye koi achhi news nahi thi.)"
    simon "(Main agle term se pehle hostel ke liye apply nahi kar sakta.)"
    show ep5 angels_003 with d
    simon "(Mujhe laga tha ki main uska irada badalne ke liye kuch toh kar sakta hu...)"
    show ep5 angels_004 with d
    simon "(Maine apni style dikhane ki bhi koshish ki thi...)"
    show ep5 angels_005 with d
    simon "(Lekin mujhe lagta hai ki usse cheezein aur kharab ho gayi.)"
    show ep5 angels_006 with d
    simon "(Shayad mujhe help ke liye Dylan ko sath le aana chahiye tha...)"
    show ep5 angels_007 with wipeleft
    simon "(Nahi.)"
    simon "(Wahi toh meri sabse badi problem hai.)"
    show ep5 angels_008 with d
    simon "(Main hamesha apne dosto par nirbhar nahi rehna chahta.)"
    if choice_made("ep3_04_challenge_won"):
        show ep5 angels_009 with d
        devilla "Arre champion."
    else:
        show ep5 angels_009 with d
        devilla "Hi, [name]."
    $ debug_other_paths()
    show ep5 angels_010 with d
    simon "Devilla?"
    simon "(Oh. Lagta hai ye Angela ke sath aayi hai!)"
    show ep5 angels_011 with d
    simon "Kya tum bhi yahan night club ke liye ladkiyon ko hire karne aayi ho?"
    show ep5 angels_012 with d
    devilla "Nah. Woh Angela ka kaam hai."
    show ep5 angels_013 with d
    devilla "Lekin ek tarike se, main bhi yahan help dhundne hi aayi hu."
    devilla "Maine tumhari baat sun li thi."
    show ep5 angels_014 with d
    devilla "Kya tumhe rehne ke liye koi jagah chahiye?"
    show ep5 angels_013 with d
    devilla "Mujhe laga tha ki tum kisi bade, mehngi apartment building mein rehte ho."
    show ep5 angels_015 with d
    simon "Oh, tumhe is baare mein pata tha?"
    simon "Well, main ek apartment building mein hi rehta tha, lekin... kuch aisi waisi cheezein ho gayin."
    show ep5 angels_014 with d
    devilla "Woh kya aisi waisi cheezein thi?"
    show ep5 angels_016 with d
    devilla "Kya tumne apne landlord ki biwi ke sath kuch kar diya tha, jiske baad usne tumhe laat maar ke nikal diya ya kuch aisa?"
    show ep5 angels_017 with d
    simon "Huh?!"
    show ep5 angels_018 with d
    devilla "Haha. Mazak kar rahi hu."
    devilla "Tum is sab ke liye kuch zyada hi bhole lagte ho."
    show ep5 angels_019 with d
    simon "Haha... Sahi hai..."
    show ep5 angels_020 with d
    simon "Well, main abhi apne ek friend ke ghar pe ruk raha hu, wahi important hai."
    simon "Par, well... main wahan hamesha ke liye toh nahi reh sakta."
    show ep5 angels_013 with d
    devilla "Friends kis liye hote hain phir, hai na?"
    show ep5 angels_021 with d
    simon "Guess so."
    show ep5 angels_022 with d
    simon "Par mujhe apne future ke baare mein bhi sochna hoga, samajh rahe ho?"
    simon "Mujhe apne pairon par khada hona hai."
    if choice_made("ep4_susanhome_accept_the_job"):
        show ep5 angels_023 with d
        simon "Mera ek job hai, par meri boss thodi ajeeb si hai."
    else:
        show ep5 angels_023 with d
        simon "Main pehle ek aurat ke yahan kaam karta tha, par mujhe uspe zyada bharosa nahi hai."
    $ debug_other_paths()
    show ep5 angels_024 with d
    simon "Kaash mere paas bhi rehne ke liye ek achhi jagah aur pakki income hoti."
    simon "Kuch aisa karne ko jo mujhe pasand ho."
    show ep5 angels_013 with d
    devilla "Aur tumhe kya pasand hai?"
    show ep5 angels_025 with d
    simon "Well, mujhe pasand hai..."
    show ep5 angels_026 with d
    simon "Hmmm."
    show ep5 angels_027 with d
    simon "Main..."
    show ep5 angels_028 with d
    devilla "Pfffft..."
    show ep5 angels_029 with d
    devilla "Agar tumhe wahi sab itna pasand hai, toh shayad tumhe hamare yahan kaam karne aa jana chahiye."
    show ep5 angels_030 with d
    simon "Hahaha. Soch sakte ho?"
    show ep5 angels_031 with d
    devilla "Haha..."
    show ep5 angels_032 with d
    devilla "Mera matlab hai, hum apna kaam badha rahe hain..."
    devilla "Aur shayad hume jitni help mil sake utni chahiye hogi..."
    devilla "Plus, Alfredo ke sath tumhari tuning bhi kafi achhi baithti hai."
    show ep5 angels_034 with d
    simon "(Kaun?)"
    show ep5 angels_035 with d
    simon "(Oh, unka security guy!)"
    show ep5 angels_032 with d
    devilla "Aur tum toh hamare guard se pehle se hi achhe se waaqif ho."
    show ep5 angels_036 with d
    simon "Ek guard ke saath kaam karna... ye kuch zyada hi interesting hoga."
    show ep5 angels_032 with d
    devilla "Par ise kisi dost ka ehsaan mat samajhna."
    show ep5 angels_037 with d
    devilla "Mujhe yaad hai tumne mere guard ke saath kya kiya tha."
    devilla "Angela ne shayad tumhe maaf kar diya ho, par maine nahi kiya."
    show ep5 angels_038 with d
    simon "Theek hai, theek hai... samajh gaya."
    show ep5 angels_039 with d
    devilla "Wahan hamare paas kuch khali rooms bhi hain."
    show ep5 angels_040 with d
    simon "Night club mein?"
    show ep5 angels_041 with d
    devilla "Haan, apne paas... kaafi saare rooms hain."
    show ep5 angels_042 with d
    simon "Pata nahi, Devilla..."
    show ep5 angels_013 with d
    devilla "Tumhe abhi mujhe jawab dene ki zaroorat nahi hai."
    devilla "Jab dimaag clear ho jaye, tab mujhe call kar dena."
    show ep5 angels_043 with d
    simon "Thank you, Devilla."
    simon "Bura mat manna, par mujhe tumse aisi achhayi ki ummeed nahi thi."
    show ep5 angels_044 with d
    devilla "Kindness? Hum club mein mehnat karte hain."
    devilla "Hum koi dharmshala nahi chala rahe."
    show ep5 angels_045 with d
    simon "Bilkul nahi ho tum."
    show ep5 angels_046 with d
    simon "Charity..."
    show ep5 angels_047 with d
    simon "Ruko... wo club kaafi time se chal raha hai, hai na?"
    show ep5 angels_048 with d
    devilla "Lagta toh hai. Jagah kaafi purani hai."
    show ep5 angels_047 with d
    simon "Tum log abhi is time pe apna kaam kyun badha rahi ho?"
    simon "Kya tum us aurat se sex toys kharidti ho jiska beach house hai?"
    simon "Kya jaldi hi koi event hone wala hai?"
    show ep5 angels_049 with d
    devilla "Whoa, whoa. Shant ho ja, tiger!"
    devilla "Kitne saare questions!"
    devilla "Phir bhi..."
    show ep5 angels_048 with d
    devilla "Tumhe ye sab kaise pata hai?"
    show ep5 angels_050 with d
    devilla "Hamari ek charity event ke liye escorts bhejne ki deal hoti hai."
    devilla "Woh log hamesha hamari girls ko hi maangte hain."
    show ep5 angels_047 with d
    simon "Toh matlab Hell Angels bhi wahan hone wale hain?"
    show ep5 angels_048 with d
    devilla "Shayad..."
    devilla "Tum is sab se kya chahte ho?"
    menu:
        "Ask Devilla for help"(True):
            $ ep5_angels_ask_devilla_for_help = True
            $ player_choice("ep5_angels_ask_devilla_for_help:true")
            if choice_made("ep3_07_cafe2_agree_to_help") or choice_made("ep4_susanhome_accept_the_job"):
                show ep5 angels_051 with d
                simon "(Mera event ka pass toh pehle se hi hai.)"
                simon "(Par andar thodi help mil jaye toh badhiya rahega.)"
            else:
                show ep5 angels_052 with d
                simon "Kya tum event ke andar jaane mein meri help kar sakti ho?"
                show ep5 angels_053 with d
                devilla "Andar jaane mein?"
                devilla "Tumhe charity event mein kya kaam hai?"
            $ debug_other_paths()
            show ep5 angels_054 with d
            simon "Main kisi ko dhoondh raha hu... Shayad tum help kar sako."
            show ep5 angels_055 with wiperight
            devilla "Kise dhoondh rahe ho? Main jaanti hu kya use?"
            show ep5 angels_056 with d
            simon "Mere dad hain."
            simon "Woh kuch saal pehle gayab ho gaye the, aur ye event unhi ke honour mein ho raha hai."
            show ep5 angels_057 with d
            devilla "Acha..."
            if choice_made("ep3_04_challenge_won"):
                show ep5 angels_058 with d
                devilla "Waise toh... main aisi madad nahi karti."
                devilla "Par tumne hamara test pass kiya tha, isliye tum ek reward ke haqdaar ho."
                show ep5 angels_059 with d
                devilla "Jo ki tumne apne friend ko chhudane ke liye use kar liya..."
                show ep5 angels_060 with d
                devilla "Par Angela yehi keh rahi thi ki yeh ek achhi request hai aur tum isse behtar ke haqdaar ho."
                devilla "Sach kahoon toh, mujhe samajh nahi aata ki use tum mein kya dikhta hai..."
                devilla "Par uske liye, main tumhari help kar doongi."
                show ep5 angels_061 with d
                simon "Maan na padega ki mujhe thoda bura laga, par main help accept karta hu."
                show ep5 angels_062 with d
                devilla "Lagta hai tum itne bhi bure nahi ho."
                if choice_made("ep3_07_cafe2_agree_to_help") or choice_made("ep4_susanhome_accept_the_job"):
                    show ep5 angels_063 with d
                    simon "Main party mein rahunga, toh chalo tumhe apne father ke baare mein kuch details de deta hu."
                    simon "Tumhe jitni bhi information milegi, meri help ho jayegi."
                    show ep5 angels_064 with d
                    devilla "Hamari deal pakki."
                    show ep5 angels_086 with d
                    devilla "Waise..."
                else:
                    show ep5 angels_065 with d
                    devilla "Waise, kal raat ko 8 baje club ke samne milte hain."
                    devilla "Wahan se hum seedha party ke liye chalenge."
                    show ep5 angels_066 with d
                    simon "Thank you, Devilla."
                    show ep5 angels_086 with d
                    devilla "Waise..."
                $ debug_other_paths()
            else:
                show ep5 angels_067 with d
                devilla "Par main aisa nahi kar sakti."
                devilla "Agar kisi ko pata chal gaya ki hum party mein kisi ko chupke se andar la rahe hain, toh hamari reputation kharab ho jayegi."
                show ep5 angels_068 with d
                devilla "Jab tak ki..."
                show ep5 angels_069 with d
                simon "Jab tak ki...?"
                show ep5 angels_070 with d
                devilla "Jab tak tum hamare yahan employee nahi ban jaate."
                show ep5 angels_071 with d
                simon "Mujhe lag raha hai tum mujhe apne yahan kaam karne ke liye fasa rahi ho."
                show ep5 angels_070 with d
                devilla "Oh, nahi. Koi chaal nahi."
                devilla "Ye seedhe-seedhe blackmail hai."
                devilla "Toh, tum kya kehte ho?"
                menu:
                    "Accept Devilla's job"(True):
                        $ ep5_angels_accept_devillas_job = True
                        $ player_choice("ep5_angels_accept_devillas_job:true")
                        show ep5 angels_063 with d
                        simon "Theek hai."
                        simon "Mujhe nahi lagta is waqt mere paas koi aur option bacha hai."
                        show ep5 angels_064 with d
                        devilla "Bahut badiya!"
                        show ep5 angels_072 with d
                        devilla "Tumne Devilla ke sath deal kar li hai!"
                        show ep5 angels_073 with d
                        simon "Huh...?"
                        show ep5 angels_086 with d
                        devilla "Waise..."
                    "Job accept mat karo":
                        $ ep5_angels_not_accept_the_job = True
                        $ player_choice("ep5_angels_not_accept_the_job:true")
                        simon "Mujhe pata nahi..."
                        simon "Mujhe lagta hai mujhe koi aur tarika try karna chahiye."
                        devilla "Tumhara nuksaan."
                        show ep5 angels_086 with d
                        devilla "Khair..."
                $ debug_other_path()
            $ debug_other_paths()
            show ep5 angels_087 with d
            devilla "Abhi bhi bohot saara kaam baaki hai."
            show ep5 angels_088 with d
            devilla "Waise, maine suna tum hamari nayi ladki se mile."
            show ep5 angels_089 with d
            simon "Gabby ki baat kar rahi ho kya?"
            show ep5 angels_090 with d
            devilla "Sahi kaha."
            devilla "Tumhe woh kaisi lagi?"
            show ep5 angels_091 with d
            simon "Theek hi hai."
            simon "Ummeed hai woh team ke liye ek acchi member banegi."
            show ep5 angels_090 with d
            devilla "Sun ke accha laga."
            devilla "Agar koi aur ladki mile jisme potential ho, toh mujhe batana."
            show ep5 angels_092 with d
            devilla "Mujhe lagta hai tumhare paas bhi kuch achhi friends hongi."
            show ep5 angels_093 with d
            simon "Haan, hain toh, par..."
            show ep5 angels_094 with d
            simon "Ruko, kis cheez ke potential ki baat kar rahi ho?"
            show ep5 angels_095 with d
            devilla "Hmm..."
            show ep5 angels_096 with d
            devilla "Woh kisi aur din baat karenge."
            devilla "Bye, [name]..."
            show ep5 angels_097 with d
            simon "(Mera bhi yahan se nikalna hi behtar hoga.)"
        "Devilla se madad mat maango":
            $ ep5_angels_dont_ask_devilla_for_help = True
            $ player_choice("ep5_angels_dont_ask_devilla_for_help:true")
            show ep5 angels_074 with d
            simon "Rehne do."
            simon "Mere dimaag mein ek ajeeb sa idea aaya tha, par kuch khaas nahi hai."
            show ep5 angels_075 with d
            devilla "Khair, abhi bhi bohot saara kaam baaki hai."
            show ep5 angels_076 with d
            devilla "Waise, maine suna tum hamari nayi ladki se mile."
            show ep5 angels_077 with d
            simon "Gabby ki baat kar rahi ho kya?"
            show ep5 angels_078 with d
            devilla "Sahi kaha."
            devilla "Tumhe uske baare mein kya lagta hai?"
            show ep5 angels_079 with d
            simon "Woh kaafi cool hai."
            simon "Main umeed karta hu ki woh team ke liye ek acchi member hogi."
            show ep5 angels_078 with d
            devilla "Sun kar accha laga."
            devilla "Agar tumhe koi aur girls milein jisme potential ho, toh mujhe batana."
            show ep5 angels_080 with d
            devilla "Mujhe lagta hai tumhare paas kaafi hot friends hongi."
            show ep5 angels_081 with d
            simon "Well, hain toh, par..."
            show ep5 angels_082 with d
            simon "Ruko, kis cheez ke potential ki baat kar rahi ho tum?"
            show ep5 angels_083 with d
            devilla "Hmm..."
            show ep5 angels_084 with d
            devilla "Woh kisi aur din baat karenge."
            devilla "Bye, [name]..."
            show ep5 angels_085 with d
            simon "(Mere liye bhi yahan se nikalna hi behtar hoga.)"
    $ debug_other_path()
    stop music fadeout 5
    jump ep5_15_lilycall