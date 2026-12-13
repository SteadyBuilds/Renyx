label ep2_05_the_game:
    show black_screen with long_dissolve
    scene ep2 fri_simonhome_morning with long_fade
    simon "(Aaj ke din kya kya hone wala hai?)"
    play sound phone_pop volume 0.7
    show ep2 fri_simonhome_morning_phone with d
    simon "(Mujhe Julia ka message aaya hai!)"
    if not_english():
        julia "Hey, Twinkle Toes. Mujhe ek aisi jagah mili hai jo purane games se bhari hai. Mere sath chalogi kya?" (what_italic=True)
    if not chose('ep1_hangout_julia'):
        simon "(Wese, usse milne aur video games khelne mein koi burai nahi hai.)"
    else:
        simon "(Kitna accha hai ki mere paas ek dost hai jiske sath main video games khel sakta hu.)"
        simon "(Shayad dosti se bhi kuch zyada?)"
        menu:
            "Best friends":
                $ ep2_more_than_friends = False
                simon "(Shayad... best friend se bhi zyada?)"
            "Friends with benefits":
                $ ep2_more_than_friends = True
                simon "(Haan, main aisa kuch hote hue dekh sakta hu.)"
                $ points_julia += 1
            "Maybe a long-term relationship"(True):
                $ ep2_more_than_friends = True
                simon "(Bas shayad?)"
                $ points_julia += 2
    show ep2 fri_simonhome_morning_thinking with medium_dissolve
    simon "(Khair, baaton ko zyada jaldi aage nahi badhate.)"
    simon "(Pehle dekhte hain ki hum kis tarah ki jagah ja rahe hain.)"
    show ep2 fri_simonhome_morning_looking with d
    simon "(Ye yahan se zyada door nahi hai!)"
    simon "(Mere paas abhi bhi tayyar hone ke liye thoda time hai.)"
    show ep2 fri_arcade_bench with long_fade
    simon "(Mujhe nahi lagta woh yahan abhi aayi hai.)"
    show ep2 fri_arcade_lookinside with d
    simon "(Kitni ajeeb jagah hai...)"
    play music outgoing volume 0.15
    show ep2 fri_arcade_julia_fight with d
    julia "Hey, Twinkle Toes!"
    show ep2 fri_arcade_julia_hi with d
    simon "Oh! Hi, Julia."
    simon "Mujhe laga tum mujhse dar kar bhaag jaogi."
    show ep2 fri_arcade_julia_fight with d
    julia "Main kisi bhi fight se pehle peeche nahi hatti."
    show ep2 fri_arcade_theplace with d
    julia "Toh, kya yahi woh jagah hai?"
    simon "Haan, lagta toh yahi hai."
    show ep2 fri_arcade_julia_likethis with medium_dissolve
    julia "Maine nahi socha tha ki ye aisi hogi."
    julia "Maine bas purane games wali jagah search ki thi, aur map pe ye wali aa gayi."
    show ep2 fri_arcade_julia_silent with d
    simon "Lag toh sahi raha hai ekdum purana."
    show ep2 fri_arcade_julia_oldpeople with d
    julia "Haan, par lagta hai yahan saare ajeeb log bhare pade hain."
    show ep2 fri_arcade_julia_goin with d
    julia "Chalo, waise bhi hum yahan aa hi gaye hain. Ek baar andar chal ke dekh lete hain."
    show ep2 fri_arcade_simon_classic with d
    simon "Tumhe bas kuch classic games khelne hain, hai na?"
    show ep2 fri_arcade_julia_talks with d
    julia "Haan. Bas baat ye hai ki bachpan mein mujhe zyada video games khelne ko nahi milte the."
    julia "Isliye maine zyada purane games khele nahi hain."
    show ep2 fri_arcade_julia_thinks with d
    julia "Par jab se tumse mili hu, gaming ke baare mein hi sochti rehti hu."
    julia "College ki waiting list ka jo tension hai na, usse thoda dhyan hat jata hai..."
    show ep2 fri_arcade_simon_thinking with d
    simon "(Hmm. Toh ye waiting list pe hai...)"
    simon "(Ho sakta hai ye meri classmate hi ho!)"
    show ep2 fri_arcade_julia_silent with d
    simon "Mere room par ek purana video game system rakha hai."
    show ep2 fri_arcade_julia_excited with d
    julia "Sach mein? Abhi bhi chalta hai kya?"
    show ep2 fri_arcade_julia_silent with d
    simon "Haan. Bachpan ki unhi few cheezon mein se ek hai jo mujhe yaad hain."
    simon "Isliye main ise apne sath le aaya tha."
    show ep2 fri_arcade_julia_talks with d
    julia "Main dekh sakti hu kya?"
    show ep2 fri_arcade_simon_mess with d
    simon "Abhi mera room thoda messy pada hai..."
    show ep2 fri_arcade_julia_laughs with d
    julia "Haha, aur tumhe lagta hai mujhe in sab se koi farak padta hai?"
    show ep2 fri_arcade_julia_talks with d
    julia "Tumne Tokyo mein mera room nahi dekha."
    julia "Waise, konsa gaming system hai yeh?"
    show ep2 fri_arcade_julia_silent with d
    simon "Wo ek Super System 64 hai."
    show ep2 fri_arcade_julia_excited with d
    julia "MUJHE YAKEEN NAHI HO RAHA!"
    julia "Mujhe abhi ke abhi dekhna hai!"
    show ep2 fri_arcade_julia_talks with d
    julia "Tumhe pata bhi hai aajkal inme se ek milna kitna mushkil hota hai?"
    show ep2 fri_arcade_simon_thinking with d
    simon "(Ye kuch zyada hi excited ho rahi hai.)"
    show ep2 fri_arcade_julia_talks with d
    julia "Tumhare koi roommates hain kya?"
    show ep2 fri_arcade_julia_silent with d
    simon "Nahi, main akele rehta hu."
    show ep2 fri_arcade_julia_okay with d
    julia "Okay... Par hum wahan sirf video games khelne ja rahe hain."
    julia "Koi ajeeb harkat nahi chalegi."
    show ep2 fri_arcade_simon_thinking with d
    simon "(Yeh kaafi alag-alag signals bhej rahi hai.)"
    simon "(Main toh poori tarah confuse ho gaya hu!)"
    show ep2 fri_arcade_simon_go with wipeleft
    simon "Chalein fir?"
    stop music fadeout 8
    jump ep2_05b_julia_play