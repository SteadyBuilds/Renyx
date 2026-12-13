label ep1_26_back_home:
    show ep1 wed_suecar_simon_rideback with wipeleft
    play music iguana_americana volume 0.35
    simon "(Wapas aate waqt rasta kitna shant hai.)"
    simon "(Mujhe Dylan ko The Beach House ka location bhej dena chahiye.)"
    if chose('ep1_agree_help_sue'):
        simon "(Agar main Sue ki help karne wala hu, toh shayad woh meri help kar sake.)"
    else:
        simon "(Maine Sue ki help ke liye haan nahi bola, iska matlab ye nahi ki mujhe uski aunty ke baare mein kuch nahi jaanna.)"
    show ep1 wed_suecar_befriends with d
    simon "(Mujhe lagta hai hum dono acche friends ban sakte hain.)"
    show ep1 wed_suecar_sue_mad with d
    sue "Kis baat pe has raha hai, idiot?"
    show ep1 wed_suecar_befriends with d
    simon "(Ya shayad nahi.)"
    show ep1 wed_suecar_simon_go with wipeleft
    simon "Chalo, ab main nikalta hu."
    show ep1 wed_suecar_sue_hey with d
    sue "Sun."
    show ep1 wed_suecar_simon_whatnow with d
    simon "Ab kya hai?"
    show ep1 wed_suecar_sue_thanks with d
    sue "Thanks."
    simon "Oh."
    show ep1 wed_suecar_simon_welcome with d
    simon "Koi baat nahi."
    stop music fadeout 2
    simon "Aisa hi samajh lo."
    show ep1 mon_simonhome_afternoon with long_fade
    simon "Wow, dopahar ke 12 toh kab ke baj gaye."
    jump ep1_27_julia_call