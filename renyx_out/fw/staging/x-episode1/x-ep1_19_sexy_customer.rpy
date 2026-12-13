label ep1_19_sexy_customer:
    show ep1 tue_delivery_mae_cake with long_fade
    play sound prepare_cake volume 0.5
    pause
    show ep1 tue_delivery_mae_bake with d
    stop sound fadeout 1
    play sound kitchen_oven volume 0.5
    pause
    show ep1 tue_delivery_simon_hello with fade
    stop sound fadeout 1
    play sound door_bell volume 0.4
    simon "Hello! Susan's Clothing Store se delivery hai Miss Mae ke liye!"
    play sound opening_door_1
    show ep1 tue_delivery_mae_opendoor with wiperight
    play music strange_behaviour volume 0.25
    customer "Oh, aa gaya. Thank you so much!"
    show ep1 tue_delivery_mae_analyzing with d
    customer "(Wow! Ye delivery boy pehle wale se kitna zyada handsome hai...)"
    show ep1 tue_delivery_mae_opendoor with d
    customer "Dear, ye mere liye thoda zyada heavy hai. Kya tum ise andar le aaoge?"
    show ep1 tue_delivery_mae_thisway with d
    customer "Aao andar! Idhar hi aao."
    simon "Okay."
    show ep1 tue_delivery_simon_boxdown with fade
    simon "Fuh! Jaan mein jaan aayi, wo parcel sach mein kaafi heavy tha."
    show ep1 tue_delivery_mae_thankyou with d
    customer "Thank you so much."
    show ep1 tue_delivery_mae_tense_shoulders with d
    customer "Honey, tumhare shoulders kitne tense ho rakhe hain!"
    customer "Agar tumne ye tension door nahi ki na, toh kal tumhe bahut dard hoga."
    show ep1 tue_delivery_mae_masseuse with d
    customer "Aur dekho, tum kitne lucky ho! Main ek professional masseuse hu, toh mujhe pata hai tumhe kya chahiye."
    show ep1 tue_delivery_mae_sithere with d
    customer "Bas 1 minute ke liye baitho. Agar tumhe massage achhi na lage, toh tum jab chahe ja sakte ho."
    simon "Mere paas aaj thoda time hai, toh try karne mein koi problem nahi hai."
    show ep1 tue_delivery_simon_noproblem with wipeup
    customer "Ye lo! Mujhe abhi ek muscle ki gaanth mil gayi."
    simon "(Wow... Ye kamaal ki hai. Aur iske haath kitne soft hain...)"
    show ep1 tue_delivery_simon_shoulder_thinks with d
    customer "(Iske shoulders kitne strong aur firm hain...)"
    show ep1 tue_delivery_mae_shoulder_talks with d
    customer "Ye tumhe kaisa lag raha hai? Ah, maine tumhara naam nahi pucha."
    show ep1 tue_delivery_simon_shoulder_talks with d
    simon "Main [name] hu, aur ye bahut achha hai! Mujhe abhi se kitna relax feel ho raha hai, Mae!"
    show ep1 tue_delivery_mae_biceps_talks with d
    customer "Mujhe Mae bulao, theek hai?"
    customer "Wo heavy box uthane ke baad tumhe apne haath ache se stretch karne chahiye."
    show ep1 tue_delivery_simon_biceps_yeah with d
    simon "Yeah... Aisa lag toh raha hai..."
    customer "Apni shirt utaro. Main tumhare baazuon ki massage kar deti hu."
    show ep1 tue_delivery_mae_shirt_off with d
    simon "Theek hai. Main kisi professional ki free massage thodi mana karunga, hai na?"
    show ep1 tue_delivery_simon_feeling with d
    simon "(Ye feel... Kya ye iske...?)"
    show ep1 tue_delivery_simon_feeling_tits with d
    simon "(Sahi hai...)"
    show ep1 tue_delivery_mae_takecare with d
    customer "Tumhare jaise handsome ladke ko apna khayal rakhna chahiye, warna chot lag jayegi..."
    show ep1 tue_delivery_simon_mae_gentle with d
    simon "(Kya zabardast feel hai... Ye kitni gentle hai...)"
    show ep1 tue_delivery_mae_takecare with d
    customer "Kya tum Minerva Bay College ke student ho?"
    show ep1 tue_delivery_simon_mae_breasts with d
    simon "(Ye jaan-bujh ke kar rahi hai kya?)"
    simon "(Iske boobs kitne soft hain...)"
    show ep1 tue_delivery_simon_mae_breasts2 with d
    simon "Haan hoon! Main abhi hi aaya hu, aur agle hafte se classes start hain."
    show ep1 tue_delivery_mae_liedown with d
    customer "Ye toh bohot acchi baat hai!"
    customer "[name], main chahti hu ki tum let jao taaki main tumhare dimag tak blood flow badhane ke liye ek special head massage de saku..."
    customer "... Lekin uske liye tumhe apne pants utaarne honge taaki main apna massage table saaf rakh saku."
    customer "Aur waise bhi, ye heavy jeans tumhe bohot suffocating lag rahi hongi."
    simon "(Mujhe lagta hai ye sab kahan jaane wala hai...)"
    menu:
        "Take the jeans off"(True):
            $ player_choice('ep1_mae_sex:true')
            stop music fadeout 2
            simon "(... Aur main poori tarah ready hu.)"
            simon "Theek hai fir."
            play sound taking_pants_off volume 0.6
            show ep1 tue_delivery_simon_pantsoff with medium_wipedown
            play music la_nuit_est_longue_instrumental volume 0.25
            simon "Mere legs ko thoda aaram mil jayega..."
            stop sound fadeout 1
        "Inhe mat utaaro" if not _in_replay:
            $ player_choice('ep1_mae_sex:false')
            stop music fadeout 4
            show ep1 tue_delivery_simon_shouldgo with d
            simon "Sorry, par mujhe lagta hai ab mujhe nikalna chahiye."
            simon "Waise massage ke liye thanks."
            show ep1 tue_delivery_simon_go with d
            simon "Mera yahan ka kaam ho gaya!"
            jump ep1_20_alyssa_streets
    show ep1 tue_delivery_simon_mae_headmassage with wipeup
    customer "Ye massage tumhare dimag ko relax karegi taaki tum aur acche se padh sako."
    show ep1 tue_delivery_simon_mae_nipple_pov with d
    simon "(Damn... Mujhe iska ek nipple dikh raha hai...)"
    show ep1 tue_delivery_simon_mae_nipple with d
    customer "(Wow... Iske underwear mein jo saman hai woh toh dekho... Ye pakka bohot bada hoga...)"
    show ep1 tue_delivery_simon_mae_headmassage with d
    customer "Tumhe pata hai? Tum meri ek sabse special massage ke layak ho..."
    simon "Aur woh kaisi hoti hai?"
    show ep1 tue_delivery_mae_explains with d
    customer "Bahot simple... main tumhare saare stress points ka tension release karne wali hu. Tum ab kaafi easy feel karoge."
    customer "Par tum itne strong boy ho, toh mujhe apna poora weight use karna padega."
    simon "Iska matlab ye hai ki...?"
    show ep1 tue_delivery_mae_over with d
    simon "!!!"
    customer "Hile bina leti raho, okay?"
    customer "Agar tum hile, toh is massage ka woh asar nahi hoga jo chahiye."
    customer "Ab mujhe apna jaadu chalane do."
    show ep1 tue_delivery_mae_rubbing with d
    simon "(Wow... ye mere upar dry hump kar rahi hai... kya amazing feel aa raha hai...)"
    simon "(Ise pata hai ise kya chahiye, aur ye bina kisi hesitation ke wo le leti hai...)"
    show ep1 tue_delivery_mae_moans with d
    customer "*Halke se karahate hue.*"
    customer "Main feel kar sakti hu... tumhara poora system kitna block ho rakha hai... bas sukoon maang raha hai..."
    simon "(Hmmmm... mujhe niche kuch geela feel ho raha hai...)"
    show ep1 tue_delivery_mae_wet with d
    simon "(Kya ye...?)"
    customer "Huff..."
    show ep1 tue_delivery_mae_nopanties with d
    simon "(Mmm... isne koi panties nahi pehni hain...)"
    show ep1 tue_delivery_mae_gettinghot with d
    customer "Yahan kitni garmi ho gayi hai."
    show ep1 tue_delivery_mae_takeoff with d
    customer "Better hoga ki main ye utar du."
    show ep1 tue_delivery_mae_woman with d
    customer "Kya tum mera heart rate check kar sakte ho?"
    simon "(Mujhe iska andaaz bohot pasand hai...)"
    show ep1 tue_delivery_simon_wonderful with d
    simon "Tumhara heart rate bilkul normal lag raha hai."
    show ep1 tue_delivery_mae_hug with d
    customer "Mujhe apni baahon mein lo, [name]!"
    show ep1 tue_delivery_simon_control with d
    simon "(Ye sach mein poori situation apne control mein le rahi hai...)"
    simon "*Muffled* Hmmph..."
    show ep1 tue_delivery_mae_closeeyes with d
    customer "Apni aankhein band karo, [name]..."
    stop music fadeout 4
    simon "Okay."
    scene black with d
    customer "Kya tumne band kar li?"
    simon "Haan..."
    customer "Aankhein band rakho..."
    play sound underwear_off volume 0.2
    simon "(Ye mere underwear utaar rahi hai...)"
    customer "Wow..."
    customer "Maine itna bada pehle kabhi nahi dekha!"
    play music the_release volume 0.25
    show ep1 tue_delivery_simon_tip with d
    customer "Ab time aa gaya hai ki tum mujhe massage ke badle payback karo, [name]. Andar se..."
    customer "(Kya ye fit aayega?)"
    show ep1 tue_delivery_simon_omg with d
    simon "Oho..."
    simon "Tum kitni tight ho."
    show ep1 tue_delivery_mae_bigger with d
    customer "WOW!! JAB TUM ANDAR HOTE HO TOH YE AUR BHI BADA LAGTA HAI!"
    show ep1 tue_delivery_mae_howisit with d
    customer "Tumhe kaisa lag raha hai, [name]?"
    simon "Bahut hi zyada sahi lag raha hai."
    show ep1 tue_delivery_mae_faster with d
    customer "Mmmm..."
    simon "(Ye speed badha rahi hai...)"
    show ep1 tue_delivery_mae_faster_even with d
    customer "Yes..."
    simon "Bahut achha..."
    show ep1 tue_delivery_mae_having_fun with d
    customer "Bahut time ho gaya tha mujhe kisi ke sath maze kiye hue."
    show ep1 tue_delivery_mae_hands with d
    simon "(Ye kuch zyada hi tezi se kar rahi hai...)"
    simon "Sab theek hai na?"
    simon "(Ye kitni tight hai. Aisa lag raha hai mera lund hi crush kar degi.)"
    show ep1 tue_delivery_mae_imgonna with d
    customer "[name]..."
    customer "Main bas..."
    show ep1 tue_delivery_mae_cum with vpunch
    customer "CUM KARNE WALI HU!!"
    show ep1 tue_delivery_mae_phew with d
    customer "Bas... Huff..."
    customer "Haha... Wow..."
    simon "Kaisa laga?"
    show ep1 tue_delivery_mae_allineeded with d
    customer "Wahi jo mujhe chahiye tha."
    customer "Main impress ho gayi hu. Ye umeed nahi thi ki sab aise hoga..."
    show ep1 tue_delivery_simon_meneither with d
    simon "Mujhe bhi nahi..."
    show ep1 tue_delivery_mae_smell with d
    customer "Ye kaisa smell hai?"
    stop music
    show ep1 tue_delivery_mae_mycake_smoke with None
    play sound beeps_fire_alarm volume 0.4
    customer "MERA CAKE!!!"
    show ep1 tue_delivery_mae_mycake with None
    simon "Shit..."
    stop sound fadeout 2
    customer "Sorry, par ab tumhe jana hoga, delivery boy."
    show ep1 tue_delivery_mae_havetogo with d
    customer "Main tumhe gate tak chhod deti hu."
    simon "Theek hai."
    show ep1 tue_delivery_mae_door with d
    customer "Tumhari help ke liye thanks."
    $ renpy.end_replay()
    show ep1 tue_delivery_old_rest with None
    old_customer "Ye sab hone ke baad, meri kamar kuch dino ke liye gayi kaam se."
    show ep1 tue_delivery_simon_wait with d
    simon "(Ruko, kya?! Ye toh pehle se kitni young lag rahi thi!)"
    simon "(Kya main sapna dekh raha tha?)"
    show ep1 tue_delivery_old_thanks with d
    old_customer "Tum Susan ki shop se sabse best delivery boy ho jo mujhe mila hai."
    show ep1 tue_delivery_simon_go with d
    simon "Jo bhi ho. Mera kaam yahan ho gaya."
    jump ep1_20_alyssa_streets