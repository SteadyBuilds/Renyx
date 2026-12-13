label ep1_27_julia_call:
    show ep1 wed_simonhome_aft_phone_ringing with d
    play sound phone_vibrating volume 0.3
    phone "*Bzzzt...*"
    stop sound fadeout 0.5
    show ep1 wed_simonhome_aft_phone_hello with d
    simon "H-hallo-"
    show ep1 wed_juliaroom_julia_happy_talks with d
    play music grateful volume 0.35
    julia "Heeeyy, Twinkle Toes!"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Hi, Julia."
    simon "Kya chal raha hai?"
    show ep1 wed_juliaroom_julia_confident_talks with d
    julia "Main ye batane ke liye call kar rahi hu ki main bohot practice kar rahi hu. Sachi!"
    if not chose('ep1_win_arcade'):
        julia "Tumne mujhe bewakoof banaya tha, isliye mujhe pata nahi ki tum sach mein kitna achha khelte ho."
        julia "Par agli baar main tumhe poori tarah se haraungi!"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Theek hai. Shayad main bhi thodi practice kar lu!"
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "Bas, yehi sunna chahti thi main."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "To phir, hamara rematch kab ho raha hai?"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Well, main har Monday mall mein hoti hu."
    julia "Par hum usse pehle bhi mil sakte hain."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Mera matlab, mere boss mall mein hi kaam karte hain, toh main bhi wahan aas-paas hi hounga."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "Cool. Phir jab main next time wahan aaungi toh tumhe call karungi."
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Waise, pichle din mere sath khelne ke liye thanks."
    julia "Aam taur par logon ko lagta hai ki wo game bekaar hai."
    julia "Aur mere colleagues ke paas toh bahar jaane ka time hi nahi hota."
    show ep1 wed_simonhome_phone_schoolgirl with d
    simon "(Yeah. Julia kuch zyada hi busy lagti hai.)"
    simon "(Main to ye bhul hi gaya tha.)"
    simon "(Kya mujhe sach mein iska itna time lena chahiye?)"
    menu:
        "Sure {#ep1_27_julia_call}"(True):
            show ep1 wed_simonhome_phone_answer with d
            simon "(Matlab, isme itni badi baat bhi kya hai, right?)"
            simon "(Ye meri company enjoy karti lagti hai.)"
            $ ep1_hangout_julia = True
            $ player_choice("ep1_hangout_julia:true")
            $ points_julia += 1
        "No {#ep1_27_julia_call}":
            $ player_choice("ep1_hangout_julia:false")
            show ep1 wed_simonhome_phone_answer with d
            simon "(Hmm, shayad nahi.)"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "[name]?"
    julia "[name], tum wahan ho kya?"
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Haan, sorry. Main yahin hu."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "Tum toh bilkul chup hi ho gaye the."
    show ep1 wed_simonhome_phone_checks with d
    play sound smartphone_notification volume 0.5
    simon "Huh?"
    simon "(Shit. Lily ka call aa raha hai!)"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Sun, ek aur baat thi jo mujhe tumse karni thi..."
    show ep1 wed_juliaroom_julia_reg_silent with d
    simon "Sorry, kisi aur ka call aa raha hai. Tum kya bol rahi thi?"
    show ep1 wed_juliaroom_julia_reg_talks with d
    julia "Koi baat nahi. Chhoro."
    show ep1 wed_juliaroom_julia_reg_silent with d
    simon "Nahi, kuch important lag raha tha."
    show ep1 wed_juliaroom_julia_happy_talks with d
    julia "Jab agli baar milenge tab baat karenge."
    julia "Tum zyada socho mat."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Theek hai."
    show ep1 wed_juliaroom_julia_happy_talks with d
    stop music fadeout 4
    julia "Baad mein baat hoti hai."
    show ep1 wed_juliaroom_julia_happy_silent with d
    simon "Bye."
    jump ep1_28_lily_sink