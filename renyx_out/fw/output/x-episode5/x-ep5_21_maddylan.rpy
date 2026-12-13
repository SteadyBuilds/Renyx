label ep5_21_maddylan:
if chose("ep5_beerpong_hit_the_ball"):
    play music muddy_up_the_dirt fadein 5 volume 0.37
    show ep5 maddylan_001 with d
    simon "Dylan! Ruk ja, yaar. Kya chal raha hai?"
    dylan "Tum thoda aaram se khel sakte the yaar."
    dylan "Thoda toh real bro ki tarah act kar sakte the."
    show ep5 maddylan_002 with d
    simon "Par main tumhara bro hi hu."
else:
    show ep5 maddylan_003 with d
    play music muddy_up_the_dirt fadein 5 volume 0.37
    dylan "[name]! 1 minute ruko, yaar. Kya chal raha hai?"
    simon "Tumne limit cross kar di, Dylan."
    show ep5 maddylan_004 with d
    dylan "Maine kya kar diya?"
    show ep5 maddylan_005 with d
    simon "Tumne poori party ke saamne Alyssa ko embarrass kar diya."
    simon "Main bas yahi ummeed kar raha hu ki woh mujhpe bhi gussa na ho."
    show ep5 maddylan_004 with d
    dylan "Sorry, dude. Main toh bas ek bro ki help karna chahta tha, jaise hamesha karta hu."
    show ep5 maddylan_005 with d
    simon "Tumhe lagta hai wahan wahi sab karna mera bro hona tha?"
    show ep5 maddylan_004 with d
    dylan "Par main tumhara bro hi hu."
$ debug_other_path()
if chose("let_dylan_help"):
    show ep5 maddylan_006 with d
    dylan "Jab tumne bola tha, tab maine Chloe ke sath set karne mein tumhari help ki thi na."
    dylan "Aur main abhi bhi wait kar raha hu ki tum ehsaan wapas karo."
    simon "Badla? Maine tumhare liye book club tak join kar liya tha."
    dylan "Mera matlab girls ke mamle mein overall help karne se hai."
    show ep5 maddylan_007 with d
    simon "Toh phir kisi ek ko choose kar! Abhi kar! Ishi party mein yahin par."
    simon "Kisi ek ladki ko choose kar. Main tumhara partner banunga."
    dylan "Main aise randomly kisi ko bhi choose nahi karne wala."
    dylan "Tumhe lagta hai ye sab bas sex ke baare mein hai?"
$ debug_other_path()
show ep5 maddylan_007_1 with d
simon "Mujhe samajh nahi aa raha tum itna gussa kyun ho rahe ho."
show ep5 maddylan_006 with d
dylan "Oviously tumhe samajh nahi aayega. Kyunki tum sirf apne baare mein sochte ho."
simon "Damn it, Dylan. Tum ye sab chhod kar seedhe kyun nahi batate ki maine kya galat kiya hai?"
dylan "Maine tumhe in ladkiyon ke sath mix hone mein help karne ko bola tha, par tum sirf apni help kar rahe ho."
dylan "Main tumhe us coffee shop mein mila tha, aur tum mujhe wahan se seedha kheech kar bahar le aaye the."
show ep5 maddylan_007_1 with d
simon "Dylan, ye sab daaru ka asar hai."
simon "Aur waise bhi, bhalu ke baare mein baat shuru kisne ki thi?"
show ep5 maddylan_006 with d
dylan "Shaayad main tumhari friend ko ek cool story sunana chahta tha!"
show ep5 maddylan_008 with d
dylan "Wese yaad aaya, tum in sab ladkiyon se actually kaise mile the?"
dylan "Mujhe toh tumhara partner banna tha."
if chose("ep5_universityclass_apologize"):
    show ep5 maddylan_016 with d
    dylan "Aur professor ne jab mere baare mein woh sab kaha, toh tumne bhi unki baat maan li thi!"
    show ep5 maddylan_009 with d
    simon "Woh galat toh nahi bol rahi thi."
    show ep5 maddylan_016 with d
    dylan "Tum sach mein yahi sochte ho kya?"
else:
    show ep5 maddylan_007_1 with d
    simon "Tum mere partner ho, bro. Par kabhi-kabhi tum kuch zyada hi kar dete ho."
    simon "Wahi toh professor ne bhi kaha tha tumhare baare mein."
    simon "Phir bhi, maine tumhare liye stand liya tha."
    show ep5 maddylan_008 with d
    dylan "Kam se kam itna toh tum kar hi sakte the."
$ debug_other_path()
show ep5 maddylan_010 with d
simon "Aisa thodi hai ki maine ye sab plan kiya tha. Sab bas apne aap ho gaya..."
show ep5 maddylan_011 with d
dylan "Chal na, yaar. Tum jaante ho main kis baare mein baat kar raha hu."
show ep5 maddylan_007 with d
simon "Bro, jab main un girls se mil raha tha, tab main tumhare baare mein thodi sochne wala tha."
simon "Woh toh aur bhi zyada weird ho jata."
if chose("ep3_04_challenge_won"):
    show ep5 maddylan_012 with d
    simon "Mujhe teeno challenges jeetne ke liye kitni mehnat karni padi thi tab jaakar main tumhe jail se nikalwa paya tha."
    simon "Kya iski koi value nahi hai?"
    show ep5 maddylan_008_1 with d
    dylan "Chal ye baat toh sahi hai."
else:
    show ep5 maddylan_008 with d
    dylan "The Station pe jo kuch bhi hua, uske baad mujhe samajh jaana chahiye tha ki tum asli mein kaun ho."
    show ep5 maddylan_013 with d
    simon "Yr, woh challenge sach mein pagalpan hai. Use jeetna impossible hai."
    simon "Tumhe tab pata chalta jab tum khud andar hote."
    show ep5 maddylan_008 with d
    dylan "Fuck off, [name]."
    show ep5 maddylan_015 with d
    simon "Tumhe bhi fuck off."
$ debug_other_path()
show ep5 maddylan_007_1 with d
simon "Mujhe samajh nahi aa raha tum kya chahte ho."
dylan "Maine tumhe pehle hi bata diya tha."
show ep5 maddylan_014 with d
simon "Kya? Tum chahte ho ki main 1 ladki ko pakdu, tum dono ko nanga karu, aur ek room mein band kar du?"
dylan "Woh bhi itna bura idea nahi hai."
simon "Problem yeh hai ki tum try hi nahi kar rahe ho!"
show ep5 maddylan_007_1 with d
dylan "Tumhara kya matlab hai?"
simon "Tum us fake tone ke peeche chupe rehte ho taaki cool lago."
show ep5 maddylan_008 with d
dylan "Meri tone fake nahi hai."
show ep5 maddylan_015 with d
simon "Maine kabhi tumhe kisi ladki se baat karte hue bhi nahi dekha."
show ep5 maddylan_016 with d
dylan "Main baat karta hu ladkiyon se."
show ep5 maddylan_015 with d
simon "Tum aur Chloe kaafi time se friends ho. Mujhe lagta hai woh tumhe chance de deti."
show ep5 maddylan_017 with d
dylan "Mujhe kisi aur ka chhodaa hua nahi chahiye, [name]."
dylan "Pata hai kya? Chhoro."
show ep5 maddylan_018 with d
simon "(Yeh sab achanak kahan se aa raha hai?)"
simon "(Shayad woh theek keh raha hai. Main thodi aur help kar sakta tha.)"
show ep5 maddylan_019 with d
simon "(Mujhe umeed hai ki kal tak uska mood theek ho jaye.)"
simon "(Phir hum aaram se baat kar lenge.)"
simon "(Mujhe Julia ko dekhna chahiye. Mujhe use akele nahi chhodna tha.)"
stop music fadeout 8
show ep5 maddylan_020 with d
simon "(Kahan hogi woh?)"
show ep5 maddylan_021 with d
simon "(Mujhe umeed hai ki woh mujhse bhi gussa na ho.)"
show ep5 maddylan_022 with d
simon "Tum kahan ho?"
julia "Balcony mein."
show ep5 maddylan_023 with d
simon "Balcony mein?"
show ep5 maddylan_024 with d
julia "Yahan upar se view ekdum incredible hai. Tum bhi aakar dekho ek baar!"
show ep5 maddylan_025 with wipeup
pause
jump ep5_22_juliaroof