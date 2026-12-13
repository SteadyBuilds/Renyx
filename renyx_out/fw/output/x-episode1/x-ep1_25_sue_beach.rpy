label ep1_25_sue_beach:
    if not renpy.emscripten:
        $ renpy.block_rollback()
    hide screen ep1_fr_bh_multi_suitcaseroom
    hide screen cellphone
    scene ep1 wed_beach_simon_heavycase with d
    simon "(Yeh bag kitna bhaari hai...)"
    simon "(Mujhe isko Sue tak pahunchana chahiye.)"
    show ep1 wed_beach_sue_beach with wipeleft
    play music cowboy_junkies volume 0.35
    simon "Bakwaas band karo."
    show ep1 wed_beach_sue_close with d
    menu:
        "Check her out a little"(True):
            show ep1 wed_beach_sue_beach_check with d
            pause
        "Thoda tareef karo":
            simon "Tum achhi lag rahi ho, Sue."
        "Kuch mat karo":
            pass
    show ep1 wed_beach_sue_view with d
    sue "Nazarein sek rahe ho kya?"
    show ep1 wed_beach_simon_shethere with d
    simon "Tumne bataya nahi ki tumhari mausi wahan andar hone wali hain!"
    show ep1 wed_beach_sue_what with d
    sue "Kya?"
    sue "Usne tumhe pakad toh nahi liya?!"
    show ep1 wed_beach_simon_youdknow with d
    simon "Tumhe yeh baat pata hoti agar tum sach mein bahar nazar rakh rahi hoti."
    show ep1 wed_beach_sue_intown with d
    sue "Mujhe laga tha woh town wale ghar mein hogi."
    show ep1 wed_beach_sue_gotcase with d
    sue "Chalo kam se kam bag toh mil gaya."
    simon "Yeah. Tumhari wajah se toh bilkul nahi."
    simon "Aur nahi, usne mujhe nahi dekha."
    show ep1 wed_beach_sue_badass with d
    sue "Sach mein?"
    sue "Yeh toh kaafi cool hai."
    show ep1 wed_beach_sue_findout with d
    sue "Toh phir, kya pata chala?"
    show ep1 wed_beach_simon_sue_nothing with d
    simon "Kuch nahi. Woh bilkul clean hai."
    simon "Mera matlab... shayad kuch zyada hi clean."
    simon "Wahan ek photo frame tha par usme tasveer nahi thi."
    stop music fadeout 4
    show ep1 wed_beach_simon_hiding with d
    simon "Aisa lag raha hai... ki woh kuch chhupa rahi hai..."
    show ep1 wed_beach_sue_getit with d
    sue "Ab aayi na line pe."
    simon "Anyway, ab aage kya?"
    show ep1 wed_beach_sue_leave with d
    sue "Ab hum tumhe ghar chod dete hain."
    sue "Par ye baat yahan khatam nahi hoti."
    show ep1 wed_beach_sue_eyeonher with d
    sue "Kya tum mere liye uspar dhyan rakhoge?"
    menu:
        "Fine, I'll keep an eye on her"(True):
            simon "Theek hai."
            $ ep1_agree_help_sue = True
            $ player_choice("ep1_agree_help_sue:true")
            sue "Achha."
        "Nahi, main nahi karunga.":
            $ player_choice("ep1_agree_help_sue:false")
            simon "Mujhe nahi lagta, Sue. Ye thoda risky hai."
            sue "Itna daro mat."
            sue "Main tumhe sochne ke liye thoda time deti hu."
        "Sayad":
            $ player_choice("ep1_agree_help_sue:false")
            simon "Mujhe is baare mein sochne do, okay?"
            sue "Theek hai. Par zyada time mat lagana."
    jump ep1_26_back_home