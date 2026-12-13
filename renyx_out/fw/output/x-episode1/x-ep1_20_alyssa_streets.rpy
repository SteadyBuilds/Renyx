label ep1_20_alyssa_streets:
    show ep1 tue_street_simonout with long_fade
    simon "Wow, kaafi late ho raha hai."
    show ep1 tue_street_simonbike with d
    simon "Mujhe ghar nikalna chahiye. Aaj ka din bada weird tha."
    show ep1 tue_street_simonhuh with d
    simon "Huh?"
    play music alyssa volume 0.15
    show ep1 anim_alyssarun with d
    simon "Alyssa?"
    pause
    show ep1 tue_street_alyssa_sawme with d
    simon "Lagta hai usne mujhe dekh liya."
    menu:
        "Wave"(True):
            show ep1 tue_street_simon_wave with d
            pause
        "Kuch mat karo":
            pass
    show ep1 tue_street_alyssa_hi with fade
    alyssa "Oh, hey! [name] na, tumhi ho na?"
    simon "Haan."
    show ep1 tue_street_alyssa_question with d
    alyssa "Tum yahin aas-paas rehte ho kya?"
    simon "Nahi. Main toh bas apne boss ke liye ek delivery dene aaya tha."
    show ep1 tue_street_alyssa_wow with d
    alyssa "Wow. College ke pehle hi din, aur tumne job bhi shuru kar di?"
    alyssa "Ye toh bohot shaandaar hai!"
    simon "Aur tum? Tum yahin rehti ho kya?"
    show ep1 tue_street_alyssa_goinghome with d
    alyssa "Haan, main bas ghar hi ja rahi thi. Mera ghar us taraf hai."
    simon "Mera bhi wahi rasta hai. Hum saath chal sakte hain."
    simon "Toh, aaj raat dance classes nahi hain?"
    alyssa "Nahi. Woh parso hain."
    show ep1 tue_street_alyssa_question with d
    if chose('ep1_joindance'):
        alyssa "Tum aa rahe ho na?"
        simon "Haan. Miss thodi karunga."
    else:
        alyssa "Wohi yaad dilane aayi thi, tumne socha ya nahi ki tum aa rahe ho ya nahi?"
        show ep1 tue_street_simon_thinks with d
        simon "Maine is baare mein zyada socha nahi hai."
        simon "Kya main tumhe baad mein bata sakta hu?"
        show ep1 tue_street_alyssa_sure with d
        alyssa "Sahi hai."
    show ep1 tue_street_alyssa_number with fade
    alyssa "Mujhe apna number do. Main baad mein tumhe yaad dilane ke liye text karungi."
    alyssa "Tum itni aasani se nahi bachne wale, [name]."
    show ep1 tue_street_alyssa_question2 with d
    alyssa "Sunno, main tumse ek baat puch sakti hu?"
    simon "Haan, bilkul."
    alyssa "Tum is town mein shift kyun hue?"
    show ep1 tue_street_alyssa_imean with d
    alyssa "Mera matlab, tumne bataya toh tha ki college ke liye."
    alyssa "Par log toh usually ye town chhodna chahte hain, yahan aana nahi."
    show ep1 tue_street_simon_city with d
    simon "Kya is jagah mein koi problem hai kya?"
    show ep1 tue_street_alyssa_city with d
    alyssa "Main yeh toh nahi kahungi ki isme koi aisi badi problem hai..."
    alyssa "Mausam achha hai, beach bhi hai, jo theek-thaak hai..."
    show ep1 tue_street_alyssa_silent with d
    simon "Par?"
    alyssa "Par... bas utna hi."
    alyssa "Yahan karne ke liye aur kuch khaas hai nahi, samjhe?"
    show ep1 tue_street_alyssa_question2 with d
    alyssa "Tumhara purana town kaisa tha?"
    show ep1 tue_street_simon_guess with d
    simon "Theek-thaak hi hoga, shayad."
    simon "Main bas guess kar raha hu kyunki mujhe zyada kuch yaad nahi hai."
    show ep1 tue_street_alyssa_what with d
    alyssa "Matlab kya hai tumhara?"
    show ep1 tue_street_simon_accident with d
    simon "Well, lagbhag ek saal pehle kuch ho gaya tha, aur maine kaafi time hospital mein bitaya."
    simon "Aur ab meri memory thodi blur ho chuki hai."
    show ep1 tue_street_alyssa_poorthing with d
    alyssa "Oh, bechara!"
    alyssa "Toh matlab tumhe pehle ka kuch bhi yaad nahi hai?"
    show ep1 tue_street_simon_remember with d
    simon "Kuch cheezein yaad hain mujhe."
    simon "Log, feelings, jagaein."
    simon "Par woh sab bas achanak flash ki tarah aate hain."
    show ep1 tue_street_simon_parents with d
    simon "Meri Mom ne bohot help ki thi."
    stop music fadeout 4
    simon "Starting mein toh mujhe woh bilkul yaad nahi thi."
    simon "Par jitna zyada time maine unke sath spend kiya, utna hi mujhe yaad aane laga."
    show ep1 tue_street_alysa_tough with d
    alyssa "Woh sach mein kaafi tough raha hoga."
    alyssa "Yahan aao."
    show ep1 tue_street_alyssa_hug with long_dissolve
    play music light_storm volume 0.15
    queue music light_song
    pause
    alyssa "Tum kam se kam nayi yaadein toh bana hi sakte ho."
    show ep1 tue_street_alyssa_whathappened with d
    alyssa "Par tumhare saath kya hua tha? Agar tumhe bura na lage toh..."
    show ep1 tue_street_alyssa_silent2 with d
    simon "Promise karo tum hasogi nahi?"
    show ep1 tue_street_alyssa_serious with d
    alyssa "Main kyun hasungi? Ye toh kaafi serious lag raha hai."
    show ep1 tue_street_alyssa_silent2 with d
    simon "Mujhe bijli ne maar diya tha."
    show ep1 tue_street_alyssa_lightning with d
    alyssa "Tum serious ho? Main pehli baar kisi se mili hu jiske saath aisa hua ho."
    show ep1 tue_street_alyssa_silent2 with d
    simon "Aisi cheez roz-roz thodi hoti hai."
    show ep1 tue_street_alyssa_serious with d
    alyssa "Par tum serious ho na, mazak toh nahi kar rahe?"
    show ep1 tue_street_alyssa_silent2 with d
    simon "Bilkul serious hu."
    show ep1 tue_street_simon_scars with d
    simon "Mere paas iske nishaan bhi hain proof ke liye."
    alyssa "Oh, sach mein?!"
    menu:
        "Take shirt off"(True):
            show ep1 tue_street_simon_shirtoff with d
            simon "Khud hi dekh lo."
            show ep1 tue_street_alyssa_omg with d
            alyssa "Oh shit!"
            alyssa "Tumhe ye sab karne ki zaroorat nahi thi! Haha!"
            alyssa "Main maan gayi tumhe."
            show ep1 tue_street_simon_shirton with d
            simon "Sahi hai. Ab tumhe bhi pata chal gaya!"
            alyssa "Hahaha!"
            $ ep1_shirt_off_alyssa = True
            $ player_choice("ep1_shirt_off_alyssa:true")
        "Isse mat utaaro":
            $ player_choice("ep1_shirt_off_alyssa:false")
    show ep1 tue_street_alyssa_battlescars with d
    alyssa "Battle scars. Mujhe ye pasand aaya."
    show ep1 tue_street_simon_twothings with d
    simon "Arey. Ye do embarrassing cheezein hain jo tumhe mere baare mein pata hain!"
    simon "Hume score equal karna padega."
    show ep1 tue_street_alyssa_wasnt with d
    alyssa "Kya?! Ye embarrassing thodi hai!"
    alyssa "Waise ye kaafi personal zaroor tha."
    show ep1 tue_street_alyssa_seedance with d
    alyssa "Meri dance dekhne aana. Tabhi baat barabar hogi."
    simon "Aunga. Yeh mera promise raha."
    show ep1 tue_street_alyssa_really with d
    alyssa "Sach mein?"
    simon "Sach mein!"
    show ep1 tue_street_alyssa_seeyou with d
    alyssa "Great! Phir jaldi milte hain."
    show ep1 tue_street_alyssa_me with d
    alyssa "Toh, yeh raha mera ghar."
    show ep1 tue_street_simon_good with d
    simon "P.S. Score barabar karne ke liye badhiya hona chahiye!"
    alyssa "Kya badhiya hona chahiye?"
    simon "Wohi dance."
    stop music fadeout 4
    show ep1 tue_street_alyssa_nopromise with d
    alyssa "Main koi promise nahi kar rahi!"
    menu:
        "Check Alyssa out"(True):
            show ep1 tue_street_alyssa_ass with d
            pause
        "Use ghoorna mat.":
            pass
    show ep1 tue_street_simon_goodday with medium_fade
    simon "(Aaj ka din kaafi acha tha.)"
    call ask_for_purcharse from _call_ask_for_purcharse
    call ask_for_review from _call_ask_for_review_1
    scene ep1 tue_simonhome_night with long_dissolve
    pause
    jump ep1_21_wakeup_sue