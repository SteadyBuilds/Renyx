label ep2_05c_julia_glitch:
    show ep2 fri_game_simon_thinking with fade
    simon "(Agar ye aise hi khelti rahi, toh main kisi bhi haal mein nahi jeet paunga.)"
    simon "(Par wo controller wala bug hai, jisko main use kar sakta hu.)"
    simon "(Yeh thoda unfair hoga, par kam se kam isse main ise hara toh sakunga.)"
    simon "(Ab mujhe kya karna chahiye?)"
    menu:
        "Exploit the glitch in the controller"(True):
            $ ep2_julia_glitch = True
            jump ep2_05_the_game_glitch
        "Fair khelo":
            $ ep2_julia_glitch = False
            $ ep2_julia_glitch_2 = False
            jump ep2_05_the_game_noglitch
label ep2_05_the_game_glitch:
    show ep2 fri_game_glitch_bugged with d
    julia "Is game mein poore bugs bhare pade hain!"
    show ep2 fri_game_glitch_bugged2 with d
    simon "Purane games hain. Tumhe pata hi hai ye kaise hote hain."
    simon "Ab tumhari baari hai kuch utaarne ki."
    show ep2 fri_game_glitch_youwon with wipeup
    julia "Tum sirf isliye jeete kyunki tumne us bug ka fayda uthaya... par chalo, main ek de deti hu."
    show ep2 fri_game_glitch_dontstare with d
    julia "Ghooro mat!"
    show ep2 fri_game_glitch_letsgo with wipedown
    julia "Sahi hai. Chalo shuru karte hain."
    simon "(Mujhe iske chhote, cute boobs bade pasand hain.)"
    simon "(Shart laga lo, main iske boobs ko poora apne muh mein fit kar sakta hu.)"
    show ep2 fri_game_glitch_boobs with d
    simon "(Mast!)"
    simon "(Shit. Agar mera dhyan bhatka, toh main fir se haar jaunga.)"
    simon "(Aur mujhe sach mein aur dekhna hai!)"
    show ep2 fri_game_glitch_letsgo with d
    julia "Agla match tum nahi jeet paoge!"
    show ep2 fri_game_glitch2_focus with d
    simon "(Main wahi controller bug fir se use kar sakta hu, par wo thoda risky lag raha hai.)"
    simon "(Ab mujhe kya karna chahiye?)"
    menu:
        "Bug fir se use karo":
            play sound lost volume 0.5
            $ ep2_julia_glitch_2 = True
            show ep2 fri_game_glitch2_notagain with d
            julia "Oh no. Aisa fir se nahi!"
            show ep2 fri_game_glitch2_wait with d
            julia "Ek minute..."
            julia "Kya ye sab tumhari wajah se ho raha hai?"
            simon "(Oh shit!)"
            show ep2 fri_game_glitch2_cheating with None
            julia "TUM CHEAT KAR RAHE HO!"
            show ep2 fri_game_glitch2_onlyway with d
            julia "Sirf tabhi tum mujhe hara sakte ho."
            julia "Par tum mujhe bewakoof nahi bana sakte."
            julia "Ab time aa gaya hai ki tum jaake hamare liye kuch snack laao."
            show ep2 fri_game_glitch2_simon_youwin with d
            simon "Achha baba, tum jeet gayi."
            show ep2 fri_game_glitch2_simon_youwin2 with d
            julia "Itni jaldi nahi, Twinkle Toes."
            julia "Tum kuch bhul rahe ho kya?"
            stop music fadeout 5
            show ep2 fri_game_glitch2_simon_youwin with d
            simon "Kya?"
            show ep2 fri_game_glitch2_simon_happynow with d
            simon "Theek hai, theek hai."
            simon "Ab khush ho tum?"
            show ep2 fri_game_glitch2_julia_wego with d
            julia "Haan. Ab hum chal sakte hain!"
            jump ep2_05_simon_lost
        "Don't use it a second time"(True):
            $ ep2_julia_glitch_2 = False
            show ep2 fri_game_glitch2_focus with d
            simon "(Mujhe focus karna padega.)"
            simon "(Main aise usko ghur nahi sakta.)"
            simon "(Chahe woh kitni paas baithi ho.)"
            simon "(Aur upar se almost kuch nahi pehna hai.)"
            show ep2 fri_game_glitch2_shenoticed with None
            simon "(Damn, isne dekh liya!)"
            show ep2 fri_game_glitch2_juia_obvious with d
            julia "Tum thodi toh sharam kar lo, itna saaf-saaf pata mat chalne do?!"
            play sound win volume 0.5
            show ep2 fri_game_glitch2_simon_wins with fade
            simon "Oh, main jeet gaya!"
            show ep2 fri_game_glitch2_julia_guessso with d
            julia "Lagta hai jeet hi gaye."
            julia "Theek hai. Chalo woh snack lene chalte hain."
            show ep2 fri_game_glitch2_forgetting with d
            simon "Tum kuch bhul rahi ho kya?"
            show ep2 fri_game_glitch2_julia_almostnaked with medium_dissolve
            julia "Kya? Main toh pehle se hi almost naked hu!"
            julia "Kya tum chahte ho ki main aur kapde utaar du?"
            show ep2 fri_game_glitch2_alot with d
            simon "Tumhare paas abhi bhi utaarne ke liye kaafi kuch hai."
            show ep2 fri_game_glitch2_julia_almostnaked with d
            julia "Theek hai, par pehle tum ghumo."
            show ep2 fri_game_glitch2_alot with d
            simon "Yeh toh deal mein nahi tha."
            show ep2 fri_game_glitch2_julia_almostnaked with d
            julia "Bas karo na!"
            show ep2 fri_game_glitch2_fine with medium_dissolve
            simon "Theek hai."
            menu:
                "Sneak a peek"(True):
                    show ep2 fri_game_glitch2_service with d
                    pause
                "Mat dekho":
                    pass
            show ep2 fri_game_glitch2_julia_looknow with medium_dissolve
            julia "Ab tum dekh sakte ho."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "(Whoa...)"
            show ep2 fri_game_glitch2_julia_looknow with d
            julia "Khush ho ab?"
            julia "Apni shirt dena mujhe. Main is haalat mein bahar nahi ja sakti."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "Yeh bhi deal ka hissa nahi tha."
            show ep2 fri_game_glitch2_julia_looknow with d
            julia "Haan, par main ek ladki hu. Aise bahar thodi ja sakti hu."
            show ep2 fri_game_glitch2_julia_looknow_s with d
            simon "Chalo theek hai!"
            stop music fadeout 10
            show ep2 fri_game_glitch2_julia_shallwe with d:
                yalign 1.0
                ease 8 yalign 0.0
            simon "Wow!"
            show ep2 fri_game_glitch2_julia_huge with d
            julia "Mujhpe kitni badi lag rahi hai! Par kaafi comfortable hai."
            julia "Chalein phir?"
            $ points_julia += 1
            play music the_south fadein 3 volume 0.15
            jump ep2_05_simon_wins
    return
label ep2_05_the_game_noglitch:
    simon "(Main yeh kar sakta hu!)"
    play sound lost volume 0.5
    show ep2 fri_game_julia_wins with d
    simon "Tumne mujhe kaise hara diya?!"
    show ep2 fri_game_julia_badass with d
    julia "Saalo ki training."
    julia "Tum itne bhi bure nahi the, par main abhi bhi unbeaten hu."
    julia "Ab kuch utarne ka time aa gaya hai!"
    simon "Theek hai! Chalo khatam karte hain isko."
    jump ep2_05_simon_lost