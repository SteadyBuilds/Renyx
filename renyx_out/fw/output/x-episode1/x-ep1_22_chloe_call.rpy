label ep1_22_chloe_call:
    play sound phone_vibrating volume 0.4
    show ep1 wed_simonhome_phone_ringing with d
    phone "*Bzzzt.*"
    stop sound fadeout 0.5
    show ep1 wed_simonhome_phone_hello with d
    play music happy_before_we_get_old volume 0.25
    simon "Hello?"
    show ep1 wed_chloeroom_chloe_hey with d
    chloe "Hey, [name]!"
    chloe "Sorry itni subah phone karne ke liye."
    show ep1 wed_chloeroom_chloe_question with d
    chloe "Maine tumhe utha diya kya?"
    menu:
        "No, you didn't"(True):
            show ep1 wed_chloeroom_chloe_silent with d
            simon "Nahi. Tum tension mat lo."
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "Oh, ye toh achha hua!"
            $ points_chloe += 1
        "Nahi, kisi aur ladki ne uthaya tha":
            show ep1 wed_chloeroom_chloe_silent with d
            simon "Tumne nahi uthaya."
            simon "Par kisi aur ne uthaya tha."
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "Roommate ne?"
            show ep1 wed_chloeroom_chloe_silent with d
            simon "Nahi. Bas work ki ek ladki thi."
            show ep1 wed_chloeroom_chloe_sad_speaks with d
            chloe "Oh..."
            show ep1 wed_chloeroom_chloe_silent with d
            simon "Aisa kuch nahi hai. Main-"
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "Koi baat nahi."
            $ ep1_chloe_sue = True
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "Toh suno, mujhe tumse kisi cheez ke baare mein baat karni thi."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Haan?"
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "Main bas thodi research shuru karne wali thi, par socha pehle hum is baare mein baat kar lein."
    chloe "Tum chahte the ki main tumhare dad ko dhundhu, right?"
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Haan!"
    show ep1 wed_chloeroom_chloe_concerned_speaks with d
    chloe "Mere hisaab se, woh lagbhag 13 saal se missing hain..."
    chloe "Main help karna chahti hu, par main chahti hu ki tum ye bhi jaan lo ki -"
    show ep1 wed_simonhome_phone_iknow with d
    simon "Mujhe pata hai."
    simon "Humare paas unhe dhundhne ke chances bahut zyada nahi hain."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Main bas ye jaanna chahta hu ki kya hua tha."
    simon "Par agar ab tum ye sab nahi karna chahti ho, toh main samajh sakta hu."
    show ep1 wed_chloeroom_chloe_happy_speaks with d
    chloe "Kya? Main bilkul serious hu."
    chloe "Tum is baare mein tension mat lo. Main dekh lungi."
    chloe "Mujhe is baare mein aur details jaldi hi mil jayengi."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Thanks, Chloe."
    stop music fadeout 3
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "Baad mein baat karte hain, [name]."
    jump ep1_23_roadtrip_sue