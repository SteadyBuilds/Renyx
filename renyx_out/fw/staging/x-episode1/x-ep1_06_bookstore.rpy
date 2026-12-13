label ep1_06_bookstore:
    stop music fadeout 4
    hide screen cellphone
    play sound door_shop_bell
    show ep1 mon_bookstore_entrance_surprise with fade
    simon "Wow, ye jagah andar se aur bhi zyada achhi lag rahi hai."
    unknown_chloe "Tumhe yeh nahi kehna chahiye tha ki andar se aur \"badi\" lag rahi hai?"
    play music horizon volume 0.25
    simon "Huh?"
    show ep1 anim_chloe_pan with d
    $ pause(13)
    unknown_chloe "Dialog toh aise hi hota hai na."
    scene ep1 mon_bookstore_ent_chloe_reg with d
    unknown_chloe "Log usually yehi kehte hain ki andar se bada hai."
    unknown_chloe "Tumhe pata hi hoga... Doctor Who wala..."
    simon "..."
    show ep1 mon_bookstore_ent_chloesad with d
    unknown_chloe "Sorry..."
    show ep1 mon_bookstore_ent_simon_work with d
    simon "Umm, tum yahan kaam karti ho kya?"
    unknown_chloe "Nahi, par kya main tumhari kisi cheez mein help kar sakti hu?"
    show ep1 mon_bookstore_ent_simon_speaks with d
    simon "Well, classes agle hafte se shuru ho rahi hain, aur mujhe kuch books leni thin."
    show ep1 mon_bookstore_ent_chloe_reg_fresh with d
    unknown_chloe "Tum freshman ho kya?"
    show ep1 mon_bookstore_ent_simon_freshman with d
    simon "Tumhe kaise pata chala?"
    show ep1 mon_bookstore_ent_chloe_smiles with d
    unknown_chloe "Bas ek andaaza. Hum sab ke chehre pe kabhi na kabhi woh thakan si dikh hi jaati hai."
    unknown_chloe "Ruko. Yeh mat kehna ki tum bhi Minerva Bay College mein hi padhte ho?"
    show ep1 mon_bookstore_ent_chloe_intrigued with d
    simon "Kya tum bhi wahan student ho?"
    show ep1 mon_bookstore_ent_chloe_too with d
    unknown_chloe "Maine pichle semester se start kiya tha, toh matlab tum mujhe freshwoman keh sakte ho."
    show ep1 mon_bookstore_ent_simon_reg with d
    simon "Samjh gaya. Waise, maine abhi tak campus visit nahi kiya hai. Kal jaane ka plan hai mera."
    show ep1 mon_bookstore_ent_chloe_chloe with d
    unknown_chloe "Ohh, accha! Waise mera naam Chloe hai."
    show ep1 mon_bookstore_ent_simon_reg with d
    simon "[name]."
    show ep1 mon_bookstore_chloe_help with d
    chloe "Toh bolo, main tumhari kya help karu?"
    show ep1 mon_bookstore_chloe_help_s with d
    simon "Maine toh suna tha ki tum yahan kaam nahi karti."
    show ep1 mon_bookstore_chloe_help_smile with d
    chloe "Nahi karti. Par mujhe yeh jagah baakiyo se behtar pata hai."
    show ep1 mon_bookstore_chloe_followme with d
    chloe "Mere saath aao. Main tumhe batati hu kahan se start karna hai."
    show ep1 mon_bookstore_chloe_back_letssee with d
    chloe "Dekhte hain..."
    chloe "Ah! Yeh mil gayi!"
    show ep1 mon_bookstore_chloe_back_down with d
    chloe "Tumhe yeh wali chahiye hogi."
    show ep1 mon_bookstore_chloe_back_up1 with d
    chloe "Aur wo waali."
    menu:
        "Grab the book"(True):
            play sound pulling_book_from_bookshelf
            show ep1 mon_bookstore_simon_back_book with d
            simon "Main le leta hu."
            $ ep1_bookshelf_you = True
            $ points_chloe += 1
        "Use lene do.":
            show ep1 mon_bookstore_chloe_back_book with d
            chloe "Main la deti hu tumhare liye."
            show ep1 mon_bookstore_chloe_back_service with d
            chloe "Yeh shelves kitni lambi hain yaar!"
            play sound pulling_book_from_bookshelf
            show ep1 mon_bookstore_chloe_back_book_you with d
            $ ep1_bookshelf_you = False
            chloe "Yeh lo."
    show ep1 mon_bookstore_simon_ent_all with d
    simon "Bas itni hi books chahiye mujhe?"
    show ep1 mon_bookstore_chloe_ent_light with d
    chloe "Kaam chal jayega, par agar tum kaho toh kuch halki-fulki reading suggest kar sakti hu."
    show ep1 mon_bookstore_chloe_simon_ent_books with d
    simon "Tumhe books kaafi pasand hain lagta hai."
    show ep1 mon_bookstore_ent_chloe_bookclub with d
    chloe "College library mein mera ek book club hai."
    show ep1 mon_bookstore_ent_chloe_reg_asks with d
    chloe "Tumhe books pasand hain kya?"
    show ep1 mon_bookstore_ent_chloe_reg_silent with d
    menu:
        "Of course"(True):
            $ ep1_you_like_books = True
            simon "Bilkul! Mujhe books bohot pasand hain."
            show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
            chloe "Sach mein?!"
            chloe "Yeh toh bohot achhi baat hai!"
            show ep1 mon_bookstore_ent_chloe_reg_silent with d
            $ points_chloe += 1
            chloe "Tumhe kis tarah ki books padhna pasand hai?"
            menu:
                "Fiction"(True):
                    $ you_like_fiction = True
                    $ player_choice("you_like_fiction:true")
                    simon "Mujhe fiction zyada pasand hai."
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_veryhappy with d
                    chloe "Sach mein? Science fiction? Fantasy? Ya epics?"
                    simon "Well, main..."
                    chloe "Pata hai? Tumhe hamara book club join karna chahiye!"
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
                    $ points_chloe += 1
                    simon "(Yeh toh khushi se paagal ho rahi hai!)"
                "Non-fiction":
                    simon "Main zyadatar non-fiction padhta hu."
                    $ player_choice("you_like_fiction:false")
                    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
                    chloe "Self-help books aur waaisi sab?"
                    chloe "Haan, unka bhi apna alag maza hai..."
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
                    chloe "Phir bhi, mujhe lagta hai tumhe hamare book club mein aana chahiye."
        "Nahi.":
            $ ep1_you_like_books = False
            simon "Mujhe movies aur TV shows zyada pasand hain."
            show ep1 mon_bookstore_ent_chloe_reg_speaks with d
            chloe "Doctor Who toh bilkul nahi..."
            show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
            chloe "Mujhe bhi movies aur shows acche lagte hain, par zyadatar acche wale books par hi based hote hain."
            chloe "Yehi toh sabse bada reason hai ki tumhe hamare book club mein aana chahiye."
    show ep1 mon_bookstore_ent_chloe_reg_speaks_veryhappy with d
    chloe "Main tumhe iske baare mein aur batati hu."
    chloe "Campus ka sabse popular club toh nahi hai, par hum maze karte hain."
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "Sach kahun toh, kabhi-kabhi lagta hai life bhi books jaisi honi chahiye."
    show ep1 mon_bookstore_ent_chloe_reg_silent with d
    simon "Wo kaise?"
    show ep1 mon_bookstore_ent_chloe_deepthought1 with d
    chloe "Pata hai, kuch books mein tum duniya ko har character ki nazar se dekh sakte ho."
    chloe "Is tarah, tumhe poori sachchai pata chal jaati hai."
    show ep1 mon_bookstore_ent_chloe_deepthought2 with d
    chloe "Asli zindagi mein, tum kabhi bharosa nahi kar sakte ki kis par trust karein."
    chloe "Isiliye mujhe hamara book club pasand hai. Main wahan poori kahani samajh sakti hu."
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "Hum ek book select karte hain, aur phir decide karte hain ki ek hafte mein kitne chapters padhne hain."
    show ep1 mon_bookstore_chloe_points with d
    chloe "Is mahine hum yeh wali padh rahe hain."
    show ep1 mon_bookstore_chloe_excitement with d
    chloe "Kahani sach mein kaafi acchi hai!"
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "Yeh wala Dylan ka idea tha."
    chloe "Usne mujhe iska Russian edition bhi diya tha."
    chloe "Dylan bhi hamare club ka hissa hai."
    chloe "Abhi ke liye, hamare paas bas teen members hain."
    stop music fadeout 2
    chloe "Main, meri class ki ek aur ladki, aur Dylan. Wo ek dusre desh se aaya hua student hai."
    show ep1 mon_bookstore_simon_fromrussia with d
    simon "Russia se, right?"
    show ep1 mon_bookstore_enters_dylan with d
    play music one_last_breath volume 0.2
    dy "Bilkul theek." (what_bold=True)
    simon "(Ye achanak peeche se aa gaya. Iska bolne ka andaaz kaafi alag hai.)"
    show ep1 mon_bookstore_chloe_dylan with d
    chloe "Dylan! Jiska naam lo, wahi hazir!"
    show ep1 mon_bookstore_dylan_book with d
    dylan "Hello, Chloe. Main dekh raha hu, tumne wahi book utha rakhi hai jo maine boli thi." (what_bold=True)
    chloe "Haan. Tumne choice hi itni acchi select ki hai!"
    show ep1 mon_bookstore_theyseat with d
    chloe "Chalo sab baithte hain!"
    show ep1 mon_bookstore_sit_chloe_introduces_you with d
    chloe "Waise, ye [name] hai. Main isko apne club mein join karne ke liye mana rahi thi!"
    show ep1 mon_bookstore_sit_chloe_introduces_dylan with d
    chloe "[name], ye Dylan hai, wahi dusre desh se aaya student jiske baare mein main baat kar rahi thi."
    show ep1 mon_bookstore_sit_simonthink with d
    simon "(Arre wah! Ye handsome bhi hai aur dusre desh se aaya student bhi. Ladkiyan ispe pakka marti hongi!)"
    simon "(Shayad hum dost ban sakte hain. Phir shayad iski popularity ka thoda fayda mujhe bhi mil jaye!)"
    show ep1 mon_bookstore_sit_simon_talks_dylan with d
    simon "Hello! Tumse milkar achha laga!"
    show ep1 mon_bookstore_chloe_goeat with d
    chloe "Kyunki Dylan aa gaya hai, toh main hum sab ke liye coffee le aati hu?"
    chloe "Main abhi aayi."
    show ep1 mon_bookstore_chloe_dylan_book with d
    chloe "Jab tak main nahi hoon, Dylan tumhe hamare college aur book club ke baare mein bata dega!"
    show ep1 mon_bookstore_dylan_talks with d
    dylan "Toh..." (what_bold=True)
    play sound door_shop_bell volume 0.5
    dylan "Tum book club join kar rahe ho na?" (what_bold=True)
    show ep1 mon_bookstore_dylan with d
    menu:
        "Sure"(True):
            simon "Haan. Matlab, kyun nahi?"
            $ points_dylan += 1
            $ join_bookclub = True
            $ player_choice("join_bookclub:true")
        "Shayad":
            simon "Main shayad aa jaun... dekhte hain."
            $ player_choice("join_bookclub:false")
    show ep1 mon_bookstore_dylan_looksaround1 with d
    pause
    show ep1 mon_bookstore_dylan_looksaround2 with d
    pause
    stop music
    show ep1 mon_bookstore_realdylan_talks with None
    if chose('join_bookclub'):
        dylan "Bro! Tumhe apne sath dekhna mast hone wala hai!"
    else:
        dylan "Bro! Please club join kar lo. Kisi dost ki help hi samajh lo!"
    show ep1 mon_bookstore_simondylan_surprise with None
    simon "(Ye... kya bakwas hai?!)"
    simon "(Iska bolne ka andaaz kahan gaya?!)"
    play music coffee volume 0.2
    show ep1 mon_bookstore_realdylan_hehe with d
    dylan "Main toh bas ladkiyon ka dhyan khichne ke liye dusre desh ke accent ki acting karta hu!"
    dylan "...Aur sach mein, ye trick kaam bhi karti hai!"
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "Par baat thodi haath se nikal rahi hai..."
    show ep1 mon_bookstore_simondylan_what with d
    simon "Ruko, toh matlab tum Russia se nahi ho?"
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "Nahi, yaar! Main ek chhote se gaon se hu!"
    show ep1 mon_bookstore_realdylan_hair with d
    dylan "Maine toh apne baal bhi dye kar liye the taaki thoda alag dikhu."
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "Aur fir, wo wahi style bhi toh hai!"
    dylan "Par matlab, mera naam Dylan hai, bro!"
    show ep1 mon_bookstore_realdylan_asks with d
    dylan "Toh tumhe ye kisi Russian jaisa naam lagta hai kya?"
    show ep1 mon_bookstore_simondylan_dontknow with d
    simon "Mujhe... kuch khaas pata nahi..."
    show ep1 mon_bookstore_realdylan_confused with d
    dylan "Mujhe bhi nahi!"
    dylan "Pata nahi in logo ko samajh kaise nahi aata ki main Russia se nahi hu!"
    show ep1 mon_bookstore_simondylan_loosescrew with d
    simon "(Mujhe lagta hai is bande ka dimag thoda hila hua hai...)"
    show ep1 mon_bookstore_simondylan_what with d
    simon "Par tum ye sab kar hi kyu rahe ho?"
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "Tum nahi samjhoge..."
    dylan "Tumhe nahi pata ye kaisa hota hai, yaar..."
    show ep1 mon_bookstore_darkdylan_drama_sad with d
    dylan "Sahi hai, ladkiyan mujhe dekhti hain, par sirf dekhne se thodi kaam chalta hai."
    dylan "Mujhe toh samajh hi nahi aata ki kisi se baat kaise kare, bro."
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "Ladkiyon ko bas apni feelings aur bakwas baatein karni hoti hain."
    dylan "Main is sab mein achha nahi hu."
    show ep1 mon_bookstore_darkdylan_drama_sad with d
    dylan "Aur uske alawa..."
    dylan "Main utna hi interesting hu jitna sukhta hua paint."
    dylan "Isliye main Russian hone ka natak karta hu."
    dylan "...Aur yahi waja hai ki maine book club join kiya tha."
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "Main Chloe ko sach batane hi wala tha..."
    dylan "...Par fir maine tumhe dekha, aur tumhare bhi kaafi saare secrets lagte hain."
    show ep1 mon_bookstore_darkdylan_drama_bro with d
    dylan "Toh, ab tumhe mera secret pata chal gaya hai, bro."
    dylan "Pls, ek bro ki help kar do!"
    show ep1 mon_bookstore_darkdylan_drama_silent with d
    simon "Tumhe dekh ke lagta hai ki tumhari life mein kaafi trauma hai..."
    show ep1 mon_bookstore_darkdylan_drama_bro with d
    dylan "Iska matlab tum meri help karoge, bro?"
    menu:
        "Okay"(True):
            show ep1 mon_bookstore_realdylan_happy with d
            $ points_dylan += 1
            simon "Theek hai. Main dekhta hu ki main kya kar sakta hu."
            dylan "Thanks, bro!"
            dylan "Tum mere hero ho!"
            show ep1 mon_bookstore_realdylan_talks with d
            dylan "Jab bhi mauka milega, main is ehsaan ko chukaane ki koshish karunga."
        "Mujhe sure nahi hai...":
            show ep1 mon_bookstore_realdylan_sad with d
            simon "Mujhe sure nahi hai. Sunne mein lag raha hai ki tum bohot bada risk le rahe ho."
            show ep1 mon_bookstore_realdylan_talks with d
            dylan "Bro, main bhi tumhari help kar sakta hu."
    dylan "Agar tumhe ladkiyan chahiye, toh main ladkiyan dila sakta hu."
    dylan "Agar log tumhe mere sath ghoomte hue dekhenge, toh tum aur popular ho jaoge."
    show ep1 mon_bookstore_realdylan_talks_sad with d
    dylan "Mera koi dost nahi hai kyunki main nahi chahta ki kisi aur ko sach pata chale."
    show ep1 mon_bookstore_realdylan_talks_happy with d
    dylan "Par ab, tumhe mera secret pata chal gaya hai!"
    dylan "Toh hum dost ban sakte hain!"
    show ep1 mon_bookstore_simondylan_deal with d
    simon "Ummeed hai mujhe iska baad mein pachtawa na ho."
    stop music fadeout 2
    show ep1 mon_bookstore_realdylan_talks_happy with d
    play sound door_shop_bell volume 0.3
    dylan "Nahi hoga, bro! Promise!"
    play music horizon volume 0.25
    show ep1 mon_bookstore_chloe_isback with d
    chloe "Main aa gayi!"
    show ep1 mon_bookstore_sit_dylan with d
    dylan "Hey. Wapas aane par swagat hai, Chloe." (what_bold=True)
    simon "(Ye fir se wahi style marne laga.)"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "Tum dono kis baare mein baat kar rahe the?"
    show ep1 mon_bookstore_sit_dylan_nervous with d
    dylan "Oh... Ahem."
    show ep1 mon_bookstore_sit_dylan_relief with d
    simon "Dylan ne abhi mujhe book club join karne ke liye mana liya hai."
    show ep1 mon_bookstore_sit_dylan_happy with d
    dylan "Thanks, bro - Uh..."
    show ep1 mon_bookstore_sit_dylan with d
    dylan "Matlab... mujhe achha laga, dost." (what_bold=True)
    show ep1 mon_bookstore_sit_chloe_happy with d
    chloe "Yay! Ye toh bohot badhiya hai!"
    chloe "Classes shuru hone ke baad tum bhi join karna."
    chloe "Hum har Tuesday library mein milte hain!"
    simon "Zaroor karunga!"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "Oh, aur agar tumhe aur books chahiye ho toh..."
    show ep1 mon_bookstore_sit_chloe_whispers with d
    chloe "*Whispers.* Campus wali library mein aana, main tumhe dila dungi." (what_italic=True)
    simon "Oh, thanks!"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "Chalo, ab mujhe chalna chahiye."
    chloe "Tumse milke bohot achha laga, [name]."
    show ep1 mon_bookstore_sit_chloe_leave_bookclub with d
    chloe "Ummeed hai book club mein tumse phir mulakat hogi."
    show ep1 mon_bookstore_simon_bye with d
    simon "Theek hai. Phir milte hain guys!"
    show ep1 mon_bookstore_sit_leaving_chloe with d
    stop music fadeout 2
    chloe "Bye!"
    show ep1 mon_bookstore_sit_leaving_dylan with d
    dylan "Phir se thanks, bro! Ye toh ekdum zabardast safar hoga!" (what_bold=True)
    play music fly_that_kite volume 0.7
    show ep1 mon_bookstore_sit_theyleft with d
    simon "Woh toh waqt hi batayega."
    $ went_bookstore = True
    jump ep1_05_mall_fr