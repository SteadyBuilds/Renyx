label ep2_06_night_job:
    show ep2 fri_night_simonhome_wondering with long_fade
    simon "(Ek aur ajeeb din [name] ki life mein.)"
    simon "(Julia, Lily ke sath jo hua, aur upar se mere missing underwear-saas lene ka bhi time nahi mila.)"
    show ep2 fri_night_simonhome_susanjob with medium_dissolve
    simon "(Upar se, Susan ke paas baad mein ek kaam bhi hai mere liye.)"
    simon "(Jaise Friday night ko mere paas karne ke liye aur kuch behtar nahi tha.)"
    simon "(Thoda time hai, kam se kam ek nap toh le hi sakta hu.)"
    show ep2 fri_night_simonhome_goodrest with medium_fade
    simon "Ahhhh."
    simon "(Finally, thoda aaram karne ka mauka mila.)"
    show ep2 fri_night_simonhome_mall with d
    simon "(Mujhe jaldi se mall ke liye nikalna padega.)"
    show ep2 fri_night_simonhome_underwear with d
    simon "(Whoa. Mere missing underwear!)"
    simon "(Aur lagta hai kisi ne inhe dho bhi diya hai!)"
    simon "(Ye kya pagalpan hai!)"
    show ep2 fri_night_susans_bike with medium_fade
    simon "(Ye yahan tak kaise pahunche?)"
    play music util_paisagem fadein 5 volume 0.15
    show ep2 fri_night_susans_sense with medium_fade
    simon "Isme se kuch bhi samajh nahi aa raha hai!"
    show ep2 fri_night_susans_susan_what with medium_dissolve
    susan "Ismein se kisi baat ka koi matlab nahi banta, [name]?"
    show ep2 fri_night_susans_susan_silent with d
    simon "Umm... sorry, lekin hum kis baare mein baat kar rahe the?"
    show ep2 fri_night_susans_susan_talks with d
    susan "Main ye samjha rahi thi ki tum yahin rukoge aur Sue ki help karoge hamara extra stock theek karne mein."
    susan "Tum is kaam ke liye ready ho na?"
    show ep2 fri_night_susans_susan_silent with d
    simon "Haan, bilkul."
    show ep2 fri_night_susans_susan_what with d
    susan "Sab kuch theek hai na, [name]?"
    show ep2 fri_night_susans_susan_silent with d
    simon "(Susan sach mein kaafi achhi hai.)"
    simon "(Wo serious professional wale look ke baad bhi sach mein care karti hai.)"
    simon "Sab theek hai."
    stop music fadeout 4
    show ep2 fri_night_susans_susan_back with d
    susan "Achhi baat hai, kyunki Sue pichhe tumhara wait kar rahi hai."
    susan "Tum jaakar apna kaam start kar sakte ho."
    play music it_was_never_enough fadein 3 volume 0.15 
    play sound door volume 0.7
    show ep2 fri_storage_suethere with fade
    simon "Hey, Sue!"
    sue "Main bas yahan piche ka kaam khatam karne wali hu."
    show ep2 fri_storage_sue_helpme with d
    sue "Tum yahan help karne aaye ho kya?"
    show ep2 fri_storage_simon_ahand with medium_dissolve
    simon "Haan. Susan ne mujhe kaha tha ki main tumhari help kar doon."
    show ep2 fri_storage_sue_boxes with medium_dissolve
    sue "Achha, toh phir niche jo box rakha hai, use uthane mein meri help kar do."
    sue "Mera back pain nahi hona chahiye."
    show ep2 fri_storage_sue_breasts with d
    simon "(Inke boobs itne heavy hain, pakka inko bohot back pain hota hoga.)"
    show ep2 fri_storage_sue_so with fade
    sue "Toh...?"
    play sound lock volume 0.8
    "*Click.*"
    sue "Kuch aisa pata chala jo mere kaam aa sake?"
    show ep2 fri_storage_simon_shelisten with d
    simon "Shhh... Woh sun legi na?"
    sue "Nahi. Ye room kaafi door hai, use hamari awaaz nahi sunai degi."
    if not chose('ep1_agree_help_sue'):
        show ep2 fri_storage_simon_nohelp with medium_dissolve
        simon "Sunno, maine bola tha na ki main is sab mein nahi padna chahta."
        show ep2 fri_storage_sue_yousure with d
        sue "Tumhe pakka lagta hai?"
        menu:
            "Help Sue"(True):
                show ep2 fri_storage_simon_fine with d
                simon "Theek hai, fine. Main tumhe bata deta hu."
                simon "Lekin mujhe nahi lagta ki yahan is baare mein baat karna koi achha idea hai."
                simon "Better hoga ki hum pehle kaam khatam karein aur baad mein baat karein."
                show ep2 fri_storage_sue_whatever with d
                sue "Theek hai."
                $ points_sue += 1
                $ ep1_agree_help_sue = True
                pass
            "Haan, main sure hu.":
                show ep2 fri_storage_simon_nohelp with d
                simon "Apna dhyan kaam pe rakhna aur jaldi se khatam karna hi theek rahega."
                simon "Aur waise bhi, main yahan is baare mein baat nahi karna chahta."
                show ep2 fri_storage_simon_myjob with medium_dissolve
                simon "Mera aaj hi job se nikalwane ka koi mood nahi hai!"
                show ep2 fri_storage_sue_whatever with medium_dissolve
                sue "Jaise tum theek samjho."
                show ep2 fri_storage_simon_friendship with medium_dissolve
                simon "(Sue ke sath dosti karna sach mein mushkil hone wala hai.)"
                simon "(Ye toh poori tarah Susan ki fan bani phirti hai.)"
                $ ep1_agree_help_sue = False
    else:
        show ep2 fri_storage_simon_fine with d
        simon "Theek hai. Main tumhe sab bata deta hu."
        simon "Par mujhe nahi lagta ki yahan is baare mein baat karna koi achha idea hai."
        simon "Yahi theek rahega ki hum pehle apna kaam khatam karein aur baad mein baat karein."
        show ep2 fri_storage_sue_whatever with d
        sue "Theek hai."
    jump ep2_07_sue_conversation