define episode_2_name = _("Episode 2 - Raw Encounters")
label ep2_01_the_station:
    hide ep1
    scene black with Fade(1,0,0)
    $ validate_mods()
    play music throbbing_anxiety volume 0.3 fadein 3
    pause 2
    show ep2 thu_road_simon_arrested with intro_dissolve
    simon "(Maine life mein pehle kabhi arrest nahi karwaya hai.)"
    simon "(Jahan tak mujhe pata hai.)"
    show ep2 thu_road_simon_station with medium_dissolve
    simon "Tumne hi toh kaha tha na ki mujhe thane le ja rahe ho?"
    show ep2 thu_road_cop_doing with d
    cop "Wahi toh kar raha hu main."
    show ep2 thu_road_simon_another with d
    simon "(Ye mujhe kisi aur thane le ja raha hai kya?)"
    simon "(Ya phir kisi doosre town ke station?)"
    simon "(Kahin ise Lily ke husband ne toh nahi bheja hai?)"
    show ep2 thu_road_simon_handcuff with d
    simon "(Chalo, kam se kam isne hathkadi toh nahi lagayi.)"
    simon "(Kya chalte hue car se koodna sach mein possible hota hai?)"
    show ep2 thu_road_simon_thinking with d
    simon "(Main kya soch raha hu?)"
    show ep2 thu_road_simon_out with d
    simon "(Ye banda mujhe kabhi jaane nahi dega.)"
    simon "(Kahin ye underworld gang se toh nahi?)"
    play sound hit_reverb_dark_1 volume 0.7
    show ep2 thu_road_simon_finger with d
    simon "(Ye log toh meri ungliyan kaat denge!)"
    simon "(Maine movies mein dekha hai ye sab!)"
    play sound door_car2 volume 0.7
    show ep2 thu_road_simon_aaa with None
    simon "AAGGHH!"
    show ep2 thu_road_simon_illgo with d
    simon "Theek hai, theek hai. Main ja raha hu."
    show ep2 thu_road_simon_pinky with medium_dissolve
    simon "Aisa ho sakta hai ki tum meri bas ek choti ungli kaat lo?"
    show ep2 thu_road_cop_what with d
    cop "..."
    show ep2 thu_road_simon_mafia with d
    simon "Tum underworld gang se toh nahi ho na?"
    show ep2 thu_road_simon_smellsbad with d
    simon "Yahan kuch toh gadbad hai."
    show ep2 thu_road_simon_nochoice with d
    simon "(Mujhe lagta nahi ki mere paas koi aur option hai.)"
    stop music fadeout 5
    show ep2 thu_station_simon_thehell with fast_fade
    simon "(Ye sab kya chal raha hai?)"
    simon "(Ye kaun si jagah hai?)"
    show ep2 thu_station_simon_here with d
    simon "(Main yahan kya kar raha hu?!)"
    play music game_changer volume 0.17
    show ep2 thu_station_dylan_long with None
    dy "Aakhirkar aa hi gaye!"
    dy "Aane mein bohot time laga diya, bro."
    show ep2 thu_station_simon_dylan with d
    simon "Dylan! Tum kya... matlab tum kya kar rahe ho...?"
    show ep2 thu_station_simon_holdon with d
    simon "Ek second..."
    simon "...yeh sab tumhara idea tha kya?"
    show ep2 thu_station_simon_pickup with d
    dylan "Tum kahin mil nahi rahe the, toh mujhe tension ho gayi thi."
    dylan "Fir mujhe yaad aaya ki tumne pehle apni location bheji thi aur live location off karna bhool gaye the."
    dylan "Toh maine unse kaha ki tumhe pick kar lein."
    show ep2 thu_station_dylan_preaching with d
    if chose('join_bookclub'):
        dylan "Jab tumne book club join karke meri Russian problem solve karne mein help karne ka socha hi hai..."
        dylan "Toh maine socha ki mujhe bhi tumhare liye kuch karna chahiye."
        dylan "Meri yeh girls tumhara dhyan rakhengi."
    else:
        dylan "Shayad meri yeh girls tumhe book club join karne ke liye mana lein."
        dylan "Isse pakka meri Russian problem solve karne mein help milegi."
    show ep2 thu_station_dylan_ride with d
    dylan "Par mujhe batao... yahan tak ka safar kaisa laga?"
    show ep2 thu_station_dylan_thegirls with d
    dylan "Aur yeh ladkiyan kaisi lagi?"
    dylan "Maine badhiya kiya na, huh?"
    show ep2 thu_station_simon_cop with d
    simon "Tumhe laga ki kisi cop ko bhej kar mujhe arrest karwana ek accha idea hai?"
    dylan "Haan! Woh mast tha na?"
    show ep2 thu_station_dylan_what with d
    dylan "Ruko. Cop?"
    show ep2 thu_station_simon_bigguy with d
    simon "Wahi bada banda jo mujhe lene aaya tha."
    show ep2 thu_station_dylan_alfredo with d
    dylan "Oh, tum Alfredo ki baat kar rahe ho!"
    dylan "Woh yahan ka security guard hai."
    dylan "Gate par uske hone se guarantee rehti hai ki andar-bahar sirf badhiya maal hi jaye."
    show ep2 thu_station_simon_products with d
    simon "Maal se tumhara kya matlab hai?"
    show ep2 thu_station_dylan_thegoods with medium_dissolve
    dylan "Girls! Inhe maal dikhao!"
    show ep2 thu_station_simon_goods with d
    simon "Maal mil gaya?"
    show ep2 thu_station_strippers with fast_fade
    simon "(Pata nahi iska matlab kya tha...)"
    show ep2 thu_station_simon_notthat with fast_fade
    simon "(Aisa toh kuch nahi keh raha tha woh.)"
    simon "(Sach kahoon toh, mujhe samajh nahi aa raha ki Lily ke sath sab hone ke baad main abhi bhi sex ke baare mein kaise soch raha hu.)"
    show ep2 thu_station_simon_notknowing with d
    simon "(Dylan ne bina soche-samjhe meri help hi kar di thi.)"
    simon "(Agar Lily ke yahan aur rukta, toh baat zyada hi badh jaati.)"
    play music lost_days fadeout 2 fadein 2 volume 0.17
    show ep2 thu_station_simon_whatsthis with d
    simon "Toh phir, kya scene hai yahan?"
    show ep2 thu_station_dylan_holdon with d
    dylan "Ruk ja, buddy."
    dylan "Aaram se."
    show ep2 thu_station_dylan_important with medium_dissolve
    dylan "Ye ek important choice hai."
    show ep2 thu_station_dylan_blue with d
    dylan "Tum blue drink uthakar chup chaap aaram se high enjoy kar sakte ho."
    show ep2 thu_station_dylan_red with d
    dylan "Ya fir red drink lo, jisse tumhe aur bhi zyada intense experience milega."
    show ep2 thu_station_dylan_important with d
    dylan "Main baat ye hai ki kisi na kisi tarah tum apni manzil tak pahunch hi jaoge."
    show ep2 thu_station_simon_whatdrinks with d
    simon "In dono drinks mein kya hai?"
    show ep2 thu_station_dylan_trustme with d
    dylan "Bro... bas mujh par bharosa rakh."
    dylan "Tum ek chuno, baaki doosri main loonga."
    menu:
        "Blue"(True):
            show ep2 thu_station_angela_enjoy with d
            angela "Sahi choice hai!"
            angela "Ek baar mein khatam karo!"
            show ep2 thu_station_dylan_blue_cheers with d
            play sound wineglass volume 0.7
            dylan "Cheers!"
            $ red_drink = False
        "Red"(True):
            show ep2 thu_station_devilla_enjoy with d
            devilla "Oho, lagta hai kisi ko maze karna pasand hai!"
            devilla "Enjoy karo!"
            show ep2 thu_station_dylan_red_cheers with d
            play sound wineglass volume 0.7
            dylan "Cheers!"
            $ red_drink = True
    play sound human_drink_water volume 0.75
    show ep2 thu_station_dylan_bro with d
    dylan "Bro..."
    play sound whoosh_metallic_5 volume 0.7
    play music you_cant_stop_me fadeout 1 fadein 1
    show oppaiman_presents_white as ep2 with Fade(1,1.3,0.3, color= "#fff")
    pause 2
    show white as ep2 with white_fade
    scene white with None
    show ep2 titlecard with d
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    pause 4
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    stop music fadeout 4
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    pause 4
    jump ep2_02_chloecall