label ep2_02_chloecall:
    show white as ep2 with long_dissolve
    play sound phone_vibrate volume 0.15
    "*Bzzzt...*"
    hide white
    simon "Huh?"
    play sound phone_vibrate volume 0.15
    "*Bzzzzt.*"
    show ep2 thu_simonhome_phonering with long_dissolve
    play sound phone_vibrate volume 0.15
    simon "..."
    show ep2 thu_simonhome_pickup_phone with long_dissolve
    simon "Hello..."
    play music early_morning volume 0.3 
    show ep2 thu_chloehome_chloe_excited with long_dissolve
    chloe "Hey, you!"
    show ep2 thu_simonhome_simon_heychloe with d
    simon "Oh. Hey, Chloe."
    show ep2 thu_chloehome_chloe_worried with d
    chloe "Is baar mujhe pakka pata hai, maine tumhe utha diya."
    show ep2 thu_chloehome_chloe_silent with d
    simon "Main is baat ko confirm ya deny nahi kar sakta." (what_italic=True)
    show ep2 thu_chloehome_chloe_smiles with d
    chloe "Chalo, next time main promise karti hu ki subah itni subah call nahi karungi."
    show ep2 thu_chloehome_chloe_talks with d
    chloe "Mere paas tumhare liye kuch info hai."
    if not chose('ep1_chloe_susan'):
        chloe "Maine bola tha na ki apne boss ke baare mein pata mat karna, par mujhe kuch aisa mila jo tumhe pata hona chahiye."
        show ep2 thu_chloehome_chloe_silent with d
        simon "Mujhe is baare mein itna sure nahi hu." (what_italic=True)
        simon "Par sunte hain, batao kya hai." (what_italic=True)
    show ep2 thu_chloehome_chloe_proud with d
    chloe "Ye info nikalna bohot mushkil tha."
    chloe "Shayad Dylan theek keh raha tha. Mujhe lagta hai mujhe private investigator ban jana chahiye."
    menu:
        "Compliment her"(True):
            show ep2 thu_chloehome_chloe_silent with d
            simon "Tum abhi se ek pro jaisi baat kar rahi ho." (what_italic=True)
            show ep2 thu_chloehome_chloe_laughs with d
            chloe "Hahaha!"
            $ points_chloe += 1
            $ ep2_chloe_gooddetective = True
        "*Chup chaap*":
            $ ep2_chloe_gooddetective = False
            pass
    show ep2 thu_chloehome_chloe_serious with d
    chloe "Par, suno, aage baat karne se pehle..."
    chloe "Mujhe tumhare aur tumhari family ke baare mein thodi research karni padi."
    show ep2 thu_chloehome_chloe_sad with d
    chloe "Mujhe us incident ke baare mein pata chal gaya... aur coma ke baare mein bhi."
    chloe "Mujhe sach mein bahut bura lag raha hai."
    show ep2 thu_simonhome_simon_fine with fade
    simon "Koi baat nahi. Lagta hai jaise sadiyan beet gayi ho."
    show ep2 thu_chloehome_chloe_talks with fade
    chloe "Par mujhe ek baat puchni hai..."
    show ep2 thu_chloehome_chloe_silent with d
    simon "Kya puchna hai?" (what_italic=True)
    show ep2 thu_chloehome_chloe_excited with d
    chloe "Kya tumhe koi superpowers mil gayi kya?!"
    show ep2 thu_chloehome_chloe_silent with d
    simon "Tum serious ho kya?" (what_italic=True)
    show ep2 thu_chloehome_chloe_talks with d
    chloe "Well, accidents ke baad log badal jaate hain."
    chloe "Ek banda tha jiska dimag ka operation hua tha aur wo utha toh uske bolne ka tarika hi badal gaya tha."
    show ep2 thu_simonhome_simon_strange with fade
    simon "Yeh... koi khaas superpower toh nahi lag rahi."
    simon "Par jahan tak meri baat hai..."
    menu:
        "*Gusse mein*":
            show ep2 thu_simonhome_simon_serious with d
            simon "Woh kaafi darawana aur traumatic experience tha."
            simon "Mujhe apne gujre hue kal ya apne dad ke baare mein zyada kuch yaad nahi hai."
            simon "Aur meri mom kuch batane ko taiyar hi nahi hoti."
            simon "Upar se, mujhe kaafi saari physical therapy se bhi guzarna pada."
            simon "Toh nahi. Mere paas koi super powers ya koi naya bolne ka andaz nahi hai."
            show ep2 thu_chloehome_chloe_sad with fade
            chloe "Mujhe maaf kar do. Mera matlab zyada interefere karne ka nahi tha."
            show ep2 thu_simonhome_simon_serious with fade
            simon "Koi baat nahi. Bas is baare mein baat karna mere liye thoda mushkil hota hai."
            show ep2 thu_chloehome_chloe_talks with fade
            chloe "Main ummeed karti hu ki waqt ke sath sab aasan ho jayega."
            $ ep2_dictionarygirl = False
        "Joke"(True):
            show ep2 thu_simonhome_simon_jokes with d
            simon "Agar mujhe super powers mil bhi jaati, tab bhi main tumhe aise nahi bata pata."
            simon "Akhirkaar, tumhe meri secret pehchan pehle se hi pata hai."
            show ep2 thu_chloehome_chloe_excited with fade
            chloe "Main tumhari partner ban sakti hu!"
            show ep2 thu_chloehome_chloe_silent with d
            simon "Kya? Jaise Thunder Boy aur Inspector Girl?" (what_italic=True)
            show ep2 thu_chloehome_chloe_explains with d
            chloe "Waise, garaj toh bas wo aawaz hoti hai jo bijli se banti hai."
            show ep2 thu_chloehome_chloe_silent with d
            simon "Fir toh hume naam change kar lene chahiye, haina?" (what_italic=True)
            simon "Thunder Boy aur Dictionary Girl kaisa rahega?" (what_italic=True)
            show ep2 thu_chloehome_chloe_laughs with d
            chloe "Sahi hai. Hahaha!"
            $ points_chloe += 1
            $ ep2_dictionarygirl = True
            show ep2 thu_chloehome_chloe_talks with d
    chloe "Chalo aage badhte hain."
    chloe "Toh... tum pehle kya sunna chahte ho?"
    show ep2 thu_chloehome_chloe_silent with d
    simon "Mujhe mere dad ke baare mein batao." (what_italic=True)
    show ep2 thu_chloehome_chloe_notebook with d
    chloe "Tumhare dad ke baare mein kuch bhi dhoondhna kaafi mushkil tha."
    chloe "Tumhe unke baare mein kya yaad hai?"
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "Kuch khaas nahi, sach bolu toh." (what_italic=True)
    simon "Main bahut chhota tha jab woh gayab hue the." (what_italic=True)
    show ep2 thu_chloehome_chloe_n_talks with d
    chloe "Achha."
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Well, woh isi town mein kaam karte the."
    chloe "Mall mein unka ek office tha."
    chloe "Jahan tak mujhe pata chala, woh koi technical office tha."
    show ep2 thu_chloehome_chloe_n_closer with d
    play sound keyboard volume 0.5
    chloe "Woh Mr. Alderson naam ke kisi bande ke sath kafi close hokar kaam karte the."
    show ep2 thu_simonhome_simon_thinking with fade
    simon "Yeh toh Lily ka last name hai..."
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "Yeh Lily kaun hai?"
    show ep2 thu_simonhome_simon_thinking with fade
    simon "Woh meri landlady hain. Unke husband ka naam Mr. Alderson tha."
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "Waise, yeh last name aam hai, par main check karke dekhti hu."
    stop music fadeout 4
    show ep2 thu_simonhome_simon_thinking with fade
    simon "Ek baat aur hai."
    simon "Lily aur Susan ek dusre ko jaanti hain..."
    play music a_travelers_gloom fadein 2 volume 0.2
    show ep2 thu_chloehome_chloe_n_surprised with None
    chloe "Sahi hai!"
    chloe "Toh phir yeh sab koi aisi waise baat nahi lag rahi."
    show ep2 thu_simonhome_simon_talks with fade
    simon "Aur Susan ke baare mein kya khayal hai?"
    show ep2 thu_chloehome_chloe_n_odd with fade
    chloe "Kitni ajeeb aurat hai woh."
    chloe "Lagta hai Susan achanak se hi kahin se tapak padi hai."
    chloe "Usne kisi ameer bande se shaadi ki thi, aur dono sath mein kaam karne lage."
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Phir woh ameer banda mar gaya, aur unke koi bachhe nahi the, toh saari property uske paas chali gayi."
    chloe "Mujhse pucho toh kuch gadbad lagti hai."
    show ep2 thu_simonhome_simon_question with fade
    simon "Tumhe kya lagta hai, uski maut ke peeche iska koi haath tha?"
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "Kehna mushkil hai."
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "Mujhe yaad hai accident wali raat mere paas Susan ki ek photo thi." (what_italic=True)
    simon "In sab ke peeche kisi na kisi ka haath toh zaroor hai." (what_italic=True)
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Sach kahun toh, woh kisi bhoot ki tarah hai."
    chloe "Uska online record toh na ke barabar hai."
    chloe "Store pe jo clients aate hain, woh zaroor achhe reviews chhor jaate hain."
    show ep2 thu_chloehome_chloe_n_closer with d
    chloe "Ho sakta hai uska koi dark secret ho jo hume pata nahi."
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "Aisa sochne wale sirf tum akeli nahi ho." (what_italic=True)
    show ep2 thu_chloehome_chloe_s_excited with medium_dissolve
    chloe "Tumhe kuch aisi baat pata hai jo mujhe nahi pata?"
    chloe "Mujhe sab kuch batao!"
    show ep2 thu_simonhome_simon_thinking with fade
    menu:
        "Tell her"(True):
            show ep2 thu_simonhome_simon_talks with d
            simon "Uski bhanji ko bhi yhi lagta hai ki woh kuch chhipa rahi hai."
            simon "Aur sach kahun toh, mujhe bhi yahi lagta hai."
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "Uski bhanji... wahi jo kapde wale store mein kaam karti hai, right?"
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "Kisi ne uska homework kar diya tha." (what_italic=True)
            if chose('ep1_chloe_sue'):
                show ep2 thu_chloehome_chloe_s_sad with medium_dissolve
                chloe "Haan. Tumne pehle bhi bataya tha."
                simon "Tum theek keh rahi ho. Maine bataya tha." (what_italic=True)
                show ep2 thu_chloehome_chloe_s_silent with medium_dissolve
            simon "Humne Susan ke ghar ke aas-paas thoda check kiya tha, aur woh kuch zyada hi clean lag raha tha." (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "Ek dikhava."
            chloe "Badi galti."
            show ep2 thu_simonhome_simon_question with fade
            simon "Tumhara kya matlab hai?"
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "Tumhe toh pata hi hai, movies mein jaise hota hai jab police kisi ko check karti hai aur pata chalta hai ki uske record mein ek bhi traffic ticket nahi hai."
            chloe "Kuch zyada hi clean..."
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "Toh tum maanti ho ki woh kuch chhipa rahi hogi?" (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "Ab mujhe poora yakeen ho gaya hai."
            $ points_chloe += 1
            $ ep2_chlow_knowsabout_sue_search = True
        "Use mat batao":
            simon "Shayad tumhe bhool jana chahiye ki maine aisa kuch kaha."
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "Oh, please!"
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "Jab tak main thoda aur pata na laga lu, tab tak is baat ko secret hi rakhte hain, theek hai?" (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "Theek hai."
            $ ep2_chlow_knowsabout_sue_search = False
    show ep2 thu_chloehome_chloe_sits with medium_dissolve
    chloe "Maine Susan ke baare mein ek aur baat pata lagayi hai."
    chloe "Woh in charity events mein jaati hai."
    chloe "Waise mujhe zyada time nahi mila details check karne ka."
    show ep2 thu_chloehome_chloe_up with medium_dissolve
    chloe "Agli hafte ek aur hai, toh main dekhti hu ki iske baare mein kya pata chal sakta hai."
    show ep2 thu_chloehome_chloe_up_silent with d
    simon "Good. Thanks, Chloe." (what_italic=True)
    show ep2 thu_chloehome_chloe_up with d
    chloe "Koi baat nahi. Main tumhe update rakhungi."
    chloe "Kaisa rahega agar hum is hafte ke end mein milke apni baatein share karein?"
    stop music fadeout 4
    show ep2 thu_chloehome_chloe_up_silent with d
    simon "Sahi hai." (what_italic=True)
    show ep2 thu_chloehome_chloe_up with d
    chloe "Milte hain phir!"
    jump ep2_03_emily