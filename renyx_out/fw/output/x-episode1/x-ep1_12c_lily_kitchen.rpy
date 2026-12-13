label ep1_12c_lily_kitchen:
    show ep1 mon_lilyhome_simon_outofbath with d
    simon "Bathroom use karne dene ke liye thanks."
    show ep1 mon_lilyhome_lilytea with d
    play music high_line volume 0.20
    lily "Kya tum 1 cup chai loge?"
    menu:
        "Tea sounds nice"(True):
            show ep1 mon_lilyhome_simondryingtalks with d
            simon "Haan, please."
            $ ep1_accept_tea = True
        "Mujhe kuch khaas pasand nahi":
            show ep1 mon_lilyhome_simondryingtalks with d
            simon "Tea mujhe utni pasand nahi hai."
            $ ep1_accept_tea = False
    show ep1 mon_lilyhome_lily_clothes with d
    lily "Main kettle chadhati hu. Tum ye pehan lo."
    show ep1 mon_lilyhome_simondressing with d
    simon "Toh, aapke husband kab wapas aa rahe hain?"
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Agar andaza lagau toh 1-2 hafte mein."
    show ep1 mon_lilykitchen_simontalks with d
    simon "Kya wo kaam ke silsile mein zyada travel karte hain?"
    show ep1 mon_lilykitchen_lilyangry_talks with d
    lily "Itna ki tumhe lagega wo bhul hi gaya hai ki uski ek wife aur ghar bhi hai."
    show ep1 mon_lilykitchen_lilyangry_sink with d
    lily "Us harami ne kaha tha ki is baar jaane se pehle kitchen ka sink theek kar dega."
    show ep1 mon_lilykitchen_lilyangry_talks with d
    lily "Shayad wo ye bhi bhul gaya."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Main aapke liye theek kar sakta hu."
    show ep1 mon_lilykitchen_lilydoubts with d
    lily "Tumhe kharab sink theek karna aata hai?"
    show ep1 mon_lilykitchen_simonexplain with d
    simon "Jab main chhota tha, toh main chizein khol kar wapas jod diya karta tha."
    simon "Aur jiss ghar mein main bada hua wahan kafi gandagi rehti thi, isliye saalon mein maine har tarah ki chizein theek ki hain."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Lagta hai bachpan kafi tough tha."
    lily "Kya tumhare dad ne ye sab sikhaya tha?"
    show ep1 mon_lilykitchen_simonthinks with d
    simon "Mujhe apne dad ke baare mein zyada yaad nahi hai..."
    show ep1 mon_lilykitchen_lilyscoffs with d
    lily "Haan. Mard..."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Aisi baat nahi hai. Bas, meri yaadashth utni achhi nahi hai."
    show ep1 mon_lilykitchen_simonexplain with d
    simon "Mera ek accident ho gaya tha, isliye mujhe bachpan ka zyada kuch yaad nahi hai."
    show ep1 mon_lilykitchen_lilyoh with d
    lily "Oh!"
    show ep1 mon_lilykitchen_lilysorry with d
    lily "Ye sunkar bura laga!"
    show ep1 mon_lilykitchen_simonnice with d
    simon "Tension mat lo. Doctors ka kehna hai ki yaadein dheere-dheere wapas aa jayengi."
    simon "Aur waise bhi, ek fresh start milna kaafi cool baat hai."
    show ep1 mon_lilykitchen_lilyunderstands with d
    lily "Acha."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Waise, jab bhi tum free ho, tum aakar sink theek karne ki koshish kar sakte ho."
    lily "Abhi ke liye, tumhe jaakar thoda aaram karna chahiye. Raat kaafi ho rahi hai."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Theek hai. Mujhe nahane dene ke liye thanks again."
    simon "Aur itni raat ko pareshan karne ke liye sorry."
    show ep1 mon_lilykitchen_lilytalks with d
    lily "Koi baat nahi. Mujhe company achhi lagti hai."
    stop music fadeout 4
    lily "Bas agli baar aane se pehle text kar dena. Tumhare paas mera number hai."
    show ep1 mon_lilykitchen_lilysilent with d
    simon "Good night, Lily."
    lily "Good night."
    jump ep1_14_dreams