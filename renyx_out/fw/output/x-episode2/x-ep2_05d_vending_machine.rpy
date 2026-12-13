label ep2_05_simon_lost:
    play music the_south fadein 3 volume 0.15
    show ep2 fri_game_lost_empty with fade
    simon "Kitna accha hai ki yahan aas-paas koi nahi hai."
    julia "Usme phir maza kahan hai?!"
    show ep2 fri_game_lost_where with long_dissolve
    simon "Woh vending machine kahan thi yaar?"
    julia "Tumhare liye achhi baat hai, neeche hi hai."
    show ep2 fri_game_lost_shit with fade
    simon "(Oh shit!)"
    show ep2 fri_game_lost_safe with None
    simon "Mujhe batana jab rasta saaf ho."
    show ep2 fri_game_lost_gone with long_dissolve
    julia "Okay, wo ladki chali gayi."
    show ep2 fri_game_lost_have with fade
    simon "Toh bolo, kya chahiye tumhe?"
    show ep2 fri_game_lost_wonder with d
    julia "Hmm... main kya lun samajh nahi aa raha..."
    show ep2 fri_game_lost_faster with d
    simon "Thoda jaldi soch sakti ho kya?"
    simon "Hamein jaldi wapas chalna padega!"
    show ep2 fri_game_lost_soda with d
    julia "Theek hai! Phir ek cold drink hi sahi."
    show ep2 fri_game_lost_comeon with d
    simon "Jaldi karo, jaldi!"
    simon "Emily ke wapas aane se pehle!"
    play sound vending_machine volume 0.5
    show ep2 fri_game_lost_there with long_dissolve
    simon "Finally!"
    play sound photo volume 0.5
    show ep2 fri_game_lost_what with flash
    simon "Yeh kya...?"
    stop music fadeout 4
    show ep2 fri_game_lost_moment with d
    julia "Main yeh moment yaad rakhna chahti hu."
    show ep2 fri_game_lost_deal with wiperight
    simon "Yeh toh hamari deal mein bilkul nahi tha."
    play music swamp_shack fadein 3 volume 0.15
    show ep2 fri_game_lost_no with d
    $ ep2_lily_no_pants = True
    lily "[name]? Tum ho kya?"
    show ep2 fri_game_lost_tense with d
    simon "(Oh no. Oh no. Oh shit. Oh no.)"
    show ep2 fri_game_lost_heylily with d
    simon "Hey, Lily."
    simon "Aap yahan kya kar rahi hain?"
    show ep2 fri_game_lost_here with d
    lily "Yeh building meri hai. Main apne tenants ko check karne aayi hu."
    lily "Par, umm, tum aise corridor mein kya kar rahe ho?"
    show ep2 fri_game_lost_justsoda with d
    simon "Main bas..."
    simon "..."
    simon "Main bas cold drink lene ke liye bahar gaya tha!"
    show ep2 fri_game_lost_simon_talks with d
    simon "Kya main un tenants mein se hu jinki checking honi zaroori hai?"
    show ep2 fri_game_lost_lily_talks with d
    lily "Kyun? Tumhe apne apartment se koi problem hai kya?"
    show ep2 fri_game_lost_simon_talks with d
    simon "Nahi, koi problem nahi hai."
    show ep2 fri_game_lost_lily_talks with d
    lily "Toh phir nahi, humein aisi koi baat karne ki zaroorat nahi hai."
    show ep2 fri_game_lost_dressed with wiperight
    lily "Oh, aur agli baar apne apartment se nikalne se pehle thode kapde pehn liya karo."
    lily "Agar ye aadat ban gayi toh neighbors shikayat karna shuru kar sakte hain."
    show ep2 fri_game_lost_dontlike with d
    julia "Woh aurat kaun thi?"
    show ep2 fri_game_lost_landlady with d
    simon "Woh meri landlady hai."
    show ep2 fri_game_lost_dontlike with d
    julia "Mujhe woh pasand nahi hai."
    stop music fadeout 7
    show ep2 fri_game_lost_letsgo with None
    julia "Waise, chalo wapas chalte hain! Mujhe aur khelna hai."
    show ep2 fri_game_lost_match with long_fade
    simon "Tumhe ek aur match khelna hai?"
    show ep2 fri_game_lost_okay with d
    julia "Haan, par us sab ke baad tum theek ho na?"
    show ep2 fri_game_lost_sure with d
    simon "Main theek ho jaunga. Mere baare mein chinta mat karo."
    show ep2 fri_game_lost_sithere with long_dissolve
    julia "Waise, mujhe yahi rukne, thodi baatcheet karne ya movie dekhne ka idea cool lag raha hai."
    show ep2 fri_game_lost_movie with long_dissolve
    simon "Movie dekhna mazedaar rahega."
    show ep2 fri_game_lost_corset with long_dissolve
    julia "Thodi der baad ye outfit pehnne mein bekaar lagta hai."
    julia "Tumhare paas kuch aur hai jo main pehn sakti hu?"
    simon "Mere paas kuch ho sakta hai."
    show ep2 fri_game_lost_huge with medium_fade:
        yalign 1.0
        ease 10.0 yalign 0.0
    julia "Ye mujh par bohot bada lag raha hai!"
    julia "Par phir bhi kaafi comfortable hai."
    jump ep2_05_ending
label ep2_05_simon_wins:
    show ep2 fri_game_wins_machine with fade
    simon "Toh, woh vending machine exactly kahan par hai?"
    show ep2 fri_game_wins_downstairs with long_dissolve
    julia "Woh bas neeche hi hai, achha hua."
    show ep2 fri_game_wins_someone with fade
    julia "Neeche koi hai."
    julia "Chal, thoda wait karte hain iske jaane ka."
    show ep2 fri_game_wins_courage with fade
    simon "Pehle toh bada attitude dikha rahi thi, ab kahan gaya sab?"
    show ep2 fri_game_wins_flasher with d
    julia "Main nahi chahti ki log mujhe galat samjhein!"
    julia "Aaja. Woh chali gayi."
    show ep2 fri_game_wins_way with d
    simon "Chal, tum lead kar."
    stop music fadeout 4
    show ep2 fri_game_wins_worthit with d
    simon "(Full paisa vasool ho gaya.)"
    show ep2 fri_game_wins_left with fade
    julia "Main kya lun...?"
    simon "(Sahi hai.)"
    play music swamp_shack fadein 3 volume 0.15
    show ep2 fri_game_wins_lily with medium_fade
    $ ep2_lily_no_pants = False
    lily "[name], tum ho kya?"
    simon "(Shit...)"
    show ep2 fri_game_wins_snack with d
    simon "Oh. Hi, Lily."
    simon "Hum bas kuch khane ke liye niche aaye the."
    show ep2 fri_game_wins_isee with d
    lily "Woh toh mujhe dikh hi raha hai."
    show ep2 fri_game_wins_business with d
    lily "Waise isse mera koi lena-dena nahi hai."
    show ep2 fri_game_wins_talk with d
    simon "Umm... Kya hum thodi der baad baat kar sakte hain?"
    show ep2 fri_game_wins_apartment with d
    lily "Agar apne apartment ko lekar koi problem hai, toh mujhe text kar dena."
    show ep2 fri_game_wins_nothing with d
    lily "Aur agar aisa kuch nahi hai, toh aapas mein baat karne ki koi zaroorat nahi hai."
    show ep2 fri_game_wins_who with medium_dissolve
    julia "Jeez. Kaun thi woh?"
    show ep2 fri_game_wins_who2 with d
    simon "Meri landlady hai."
    show ep2 fri_game_wins_dontlike with d
    julia "Mujhe bilkul pasand nahi aayi."
    stop music fadeout 4
    show ep2 fri_game_wins_alright with long_dissolve
    julia "Sab theek toh ho jayega na uske sath?"
    show ep2 fri_game_wins_alright2 with d
    simon "Haan. Sab theek rahega."
    show ep2 fri_game_wins_letsgo with None
    julia "Chalo, abhi ke liye nikalte hain."
    julia "Mujhe abhi aur khelna hai!"
    show ep2 fri_game_wins_movie with medium_fade
    stop music fadeout 4
    julia "Waise, agar tum chaho toh hum movie bhi dekh sakte hain."
    show ep2 fri_game_wins_good with d
    simon "Movie dekhne ka plan ek dum mast hai!"
    jump ep2_05_ending