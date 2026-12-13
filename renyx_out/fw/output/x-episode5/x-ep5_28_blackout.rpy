label ep5_28_blackout:
    show ep5 blackout_001 with longer_fade
    deliveryman "Ye itna time kyun laga raha hai?"
    play music ritual_mole_sacrifice volume 0.3
    scene black with longer_fade
    pause 1
    show ep5 blackout_002 with longer_fade
    emily "Utho-utho!"
    simon "Ye kya...?"
    show ep5 blackout_003 with long_dissolve
    simon "Emily!"
    show ep5 blackout_004 with d
    emily "Main hi hu, bilkul sahi!"
    show ep5 blackout_003 with d
    simon "Kya hua? Mujhe itna chakkar kyun aa raha tha aur...?"
    show ep5 blackout_005 with d
    simon "Sam?!"
    simon "Kya woh -?"
    show ep5 blackout_004 with d
    emily "Haan, woh zinda hai."
    emily "Abhi ke liye toh..."
    simon "Abhi ke liye toh? Iska kya matlab hai?"
    show ep5 blackout_006 with d
    simon "Aur mujhe bandh ke kyun rakha hai?"
    simon "Chal kya raha hai Emily?"
    show ep5 blackout_007 with d
    emily "Woh? Tumhari safety ke liye."
    emily "Main nahi chahti thi ki hosh aane par tum khud ko chot pahuncha lo."
    show ep5 blackout_008 with d
    simon "Toh... ye sab kya hai phir?"
    show ep5 blackout_009 with d
    emily "Tumhe sach mein kuch yaad nahi, hai na?"
    show ep5 blackout_010 with d
    simon "Main... mujhe kuch cheezein yaad hain."
    emily "Jaise kya?"
    show ep5 blackout_011 with d
    simon "Mujhe yaad hai kuch saal pehle hum dance party mein the."
    show ep5 blackout_012 with d
    emily "Khushi hui ki us photo se tumhari yaadasht wapas aani shuru ho gayi."
    show ep5 blackout_013 with d
    simon "Kya chahiye tumhe Emily?"
    emily "Wohi jo mujhe hamesha se chahiye tha!"
    emily "Tumhari help karna!"
    show ep5 blackout_014 with d
    simon "Aur mujhe bandh ke rakhne se kaise help hogi?!"
    play sound rope_untie_knot volume 0.5
    show ep5 blackout_015 with d
    emily "Tum theek keh rahe ho. Ruko, main help karti hu."
    simon "Achha hai. Thanks."
    show ep5 blackout_016 with d
    simon "Ab isko khol do."
    emily "Kya?"
    show ep5 blackout_017 with d
    emily "Par abhi tumhare paas mauka hai!"
    show ep5 blackout_018 with d
    simon "Main isko marne thodi wala hu, Emily!"
    show ep5 blackout_019 with d
    emily "Par tum yahi toh chahte the na?!"
    emily "Usne tumhare dad ke saath jo kiya, uske liye!"
    show ep5 blackout_020 with d
    simon "Kya tumhe pata hai usne mere dad ke saath kya kiya tha?"
    show ep5 blackout_021 with d
    emily "Bilkul!"
    emily "Ye mujhe tumne hi bataya tha. Apne accident se pehle."
    emily "Ye, Charlie, Susan... Sab iske zimmedaar hain."
    emily "Aur main in sabka khatam karne mein tumhari help karungi."
    show ep5 blackout_018 with d
    simon "Nahi, Emily! Main ye nahi chahta!"
    simon "Mujhe jawaab chahiye."
    show ep5 blackout_022 with d
    simon "Main pehle jaisa tha..."
    simon "...bohot impulsive aur aggressive tha."
    simon "Ab main waise nahi rehna chahta."
    simon "Aur ye log bohot dangerous hain. Agar humne ye sab kiya toh apni jaan risk mein daal denge."
    show ep5 blackout_023 with d
    emily "Theek hai. Par main use aise jaane nahi dungi."
    emily "Agar tumhe jawaab chahiye, toh wo theek tumhare saamne hai."
    emily "Kya tum sach mein ise jaane de rahe ho?"
    menu:
        "Sam se poochhtaaj karo":
            $ save("ep5_blackout_interrogate_sam")
            show ep5 blackout_024 with d
            simon "Theek hai. Main ise hurt nahi karunga, par lagta hai main isse kuch details nikal sakta hu."
            simon "Tumhe pakka pata hai na ki jab tak main ye kar raha hu, yahan koi wapas nahi aayega?"
            show ep5 blackout_025 with d
            emily "Main nazar rakh sakti hu."
            play sound jail_door_cell4 volume 0.7
            show ep5 blackout_026 with vpunch
            emily "Oh."
            emily "Lagta hai koi pehle se hi yahan aa gaya hai."
            emily "Jitna maine socha tha, usse zyada jaldi."
            show ep5 blackout_027 with d
            deliveryman "Yahan kya chal raha hai?"
            show ep5 blackout_028 with d
            simon "Oh! Ye waisa nahi hai jaisa lag raha hai!"
            show ep5 blackout_029 with d
            deliveryman "Toh phir kya hai?"
            deliveryman "K-kya ye..."
            simon "Ye zinda hai."
            simon "Ye theek hai."
            show ep5 blackout_030 with d
            deliveryman "Achha. Isme Sam ka ek bahut important role hai."
            show ep5 blackout_031 with d
            deliveryman "Aur tum, ladki."
            deliveryman "Delivery tumne hi arrange karwai thi na?"
        "Sam ko chhod do":
            $ save("ep5_blackout_release_sam")
            show ep5 blackout_032 with d
            simon "Use jaane do, Emily."
            simon "Ye sab bilkul galat hai."
            show ep5 blackout_033 with d
            emily "Ye toh mujhe tumhe bolna chahiye!"
            show ep5 blackout_034 with d
            emily "Yeh sach mein bahut bura hai ki tum cheezon ko waisi nahi dekh pa rahe jaise woh sebenarnya hain, [name]."
            emily "Hamara delivery man aa gaya hai."
            play sound jail_door_cell4 volume 0.7
            show ep5 blackout_035 with vpunch
            simon "Kaun?!"
            show ep5 blackout_036 with d
            emily "Hello, Mr. Delivery Man. Aapka saamaan yahin hai."
            show ep5 blackout_037 with d
            deliveryman "Kya? Yahan kya chal raha hai?"
            show ep5 blackout_038 with d
            simon "Ye pagal ho gayi hai. Please, meri help karo."
            show ep5 blackout_039 with d
            deliveryman "Kya ye Sam hai?"
            show ep5 blackout_040 with d
            simon "Haan, tumne hi usse delivery leni thi na?"
            show ep5 blackout_030 with d
            deliveryman "Haan."
            show ep5 blackout_031 with d
            deliveryman "Toh tum hi ho woh ladki jisne ye sab arrange kiya?"
    $ debug_other_path()
    show ep5 blackout_041 with d
    emily "Haan, sab kuch maine hi kiya hai."
    show ep5 blackout_042 with d
    deliveryman "Toh phir tumhe yahan se chale jana chahiye."
    deliveryman "Aur ruko, ladke. Tum mere sath chaloge."
    show ep5 blackout_043 with d
    deliveryman "Mujhe dukh hai ki tumhe is sab mein ghaseetna pada, par ye mamla jitna tum soch rahe ho usse kahin zyada gehra hai."
    simon "Tum kya bakwas kar rahe ho?!"
    play sound body_thud volume 0.7
    show ep5 blackout_044 with hpunch
    simon "Ruko, main-"
    simon "Mmmph..."
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_045 with medium_fade
    pause
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_046 with medium_fade
    pause
    play sound hit_reverb_dark volume 0.7
    show ep5 blackout_047 with medium_fade
    pause
    play sound jeep_start_idle volume 0.3
    show ep5 blackout_049 with medium_fade
    deliveryman "Suno ladki, mujhe nahi pata tum kaun ho ya kiske liye kaam karte ho..."
    deliveryman "Par mujhe Sam tak pahunchane ke liye thanks."
    deliveryman "Aur sabse zaroori baat..."
    stop music fadeout 3
    show ep5 blackout_050 with medium_fade
    play sound_2 horror_ghostly volume 0.5
    deliveryman "...mere bete tak."
    stop sound fadeout 3
jump ep5_31_finale