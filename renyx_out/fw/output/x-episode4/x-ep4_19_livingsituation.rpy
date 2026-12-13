label ep4_19_livingsituation:
show ep4 livingsituation_001 with long_fade
play music stay_lost_with_me fadein 2 volume 0.4
simon "(Ye jagah kitni achhi hai.)"
show ep4 livingsituation_002 with d
simon "(Pata nahi party kaisi rahegi.)"
show ep4 livingsituation_003 with d
simon "(Wahan mujhe koi pehchanega kya?)"
simon "(Us aadmi ka beta jise samman mil raha hai?)"
show ep4 livingsituation_004 with d
simon "(Nahi. Main shart laga sakta hoon ki woh mere papa ka naam tak nahi lenge.)"
show ep4 livingsituation_005 with d
alyssa "[name]?"
show ep4 livingsituation_006 with d
simon "Oh. Kya chal raha hai?"
show ep4 livingsituation_007 with d
alyssa "Blink."
show ep4 livingsituation_008 with d
alyssa "Tum itne dhyaan mein the ki palak jhapalna hi bhool gaye."
show ep4 livingsituation_009 with d
simon "Hmm. Mujhe pata hi nahi chala."
show ep4 livingsituation_010 with d
alyssa "Focus ki baat hai toh... tumhara rehne ka kya scene hai?"
alyssa "Tumne decide kiya ki aaj raat kahan rukna hai?"
show ep4 livingsituation_011 with d
simon "(Haan. Lagta hai ab koi final decision lene ka time aa gaya hai.)"
menu:
    "Here"(True) if choice_made_skip_debug('ep4_alyssa_invite') or config.developer:
        $ ep4_livingsituation_here = True
        $ player_choice("ep4_livingsituation_here:true")
        show ep4 livingsituation_012 with d
        simon "Maine tumhari baat sochi, aur mujhe lagta hai main yahin rukunga - agar koi zyada problem nahi hai toh."
        show ep4 livingsituation_013 with d
        alyssa "Nahi, bilkul bhi nahi!"
        alyssa "Bohot maza aayega jab koi baat karne ke liye hoga."
        show ep4 livingsituation_014 with d
        simon "Ruko, tum bhi yahin ruk rahi ho?"
        show ep4 livingsituation_015 with d
        alyssa "Haan. Maine kal ki chhutti li hai taaki subah practice kar sakoon."
        alyssa "Umeed hai tumhe subah jaldi uthne se problem nahi hogi."
        show ep4 livingsituation_017 with d
        simon "Bilkul nahi."
        simon "Thank you, Alyssa."
        show ep4 livingsituation_018 with d
        simon "Abhi zyada der nahi hui hai, toh mujhe apne ghar jaakar apna saamaan le aana chahiye."
        show ep4 livingsituation_019 with d
        alyssa "Oh, right. Tum wahi karo."
        alyssa "Tab tak main yahin sab thik thak kar deti hoon."
        show ep4 livingsituation_020 with d
        alyssa "Jaldi milte hain, [name]!"
    "Julia"(True) if choice_made_skip_debug('ep4_julia_invite') or config.developer:
        $ ep4_livingsituation_julia = True
        $ player_choice("ep4_livingsituation_julia:true")
        show ep4 livingsituation_021 with d
        simon "Main kisi dost ke ghar ruk raha hoon, par bas tab tak jab tak koi pakki jagah na mil jaye."
        show ep4 livingsituation_022 with d
        alyssa "Yeh toh great hai! Achha laga ki tumhe rukne ke liye jagah mil gayi!"
        show ep4 livingsituation_018 with d
        simon "Baat chal rahi hai toh bata du, abhi mujhe nikalna chahiye."
        show ep4 livingsituation_019 with d
        alyssa "Haan bilkul."
        show ep4 livingsituation_020 with d
        alyssa "Baad mein milte hain, [name]!"
    "Chloe"(True) if choice_made_skip_debug('ep4_chloe_invite') or config.developer:
        $ ep4_livingsituation_chloe = True
        $ player_choice("ep4_livingsituation_chloe:true")
        show ep4 livingsituation_021 with d
        simon "Main abhi ek dost ke ghar ruk raha hu, par bas tab tak jab tak koi pakki jagah na mil jaye."
        show ep4 livingsituation_022 with d
        alyssa "Yeh toh great hai! Achha laga ki tumhe rukne ke liye jagah mil gayi!"
        show ep4 livingsituation_018 with d
        simon "Baat chal rahi hai toh bata du, abhi mujhe nikalna chahiye."
        show ep4 livingsituation_019 with d
        alyssa "Haan bilkul."
        show ep4 livingsituation_020 with d
        alyssa "Baad mein milte hain, [name]!"
    "Sue"(True) if choice_made_skip_debug('ep4_sue_invite') or config.developer:
        $ ep4_livingsituation_sue = True
        $ player_choice("ep4_livingsituation_sue:true")
        show ep4 livingsituation_021 with d
        simon "Main abhi ek dost ke ghar ruk raha hu, par bas tab tak jab tak koi pakki jagah na mil jaye."
        show ep4 livingsituation_022 with d
        alyssa "Yeh toh great hai! Achha laga ki tumhe rukne ke liye jagah mil gayi!"
        show ep4 livingsituation_018 with d
        simon "Baat chal rahi hai toh bata du, abhi mujhe nikalna chahiye."
        show ep4 livingsituation_019 with d
        alyssa "Haan bilkul."
        show ep4 livingsituation_020 with d
        alyssa "Baad mein milte hain, [name]!"
    "Dylan"(True):
        $ ep4_livingsituation_dylan = True
        $ player_choice("ep4_livingsituation_dylan:true")
        show ep4 livingsituation_023 with d
        simon "Tumhe mera woh Russian dost yaad hai?"
        show ep4 livingsituation_024 with d
        alyssa "Haan bilkul. Woh gentleman!"
        show ep4 livingsituation_025 with d
        simon "Yeah... Wahi wala."
        show ep4 livingsituation_026 with d
        simon "Main ab usi ke ghar rukne wala hu."
        simon "Woh ek accha dost hai."
        show ep4 livingsituation_027 with d
        alyssa "Muje khushi hai ki tum abhi se itne saare dost bana rahe ho!"
        show ep4 livingsituation_018 with d
        simon "Baat chal rahi hai toh bata du, abhi mujhe nikalna chahiye."
        show ep4 livingsituation_019 with d
        alyssa "Haan bilkul."
        show ep4 livingsituation_020 with d
        alyssa "Baad mein milte hain, [name]!"
$ debug_other_path()
jump ep4_20_homelasttime