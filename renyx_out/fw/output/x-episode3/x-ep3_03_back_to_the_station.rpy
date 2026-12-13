define episode_3_name = _("Episode 3 - Spy Novels")
label ep3_03_back_to_the_station:
    show ep3 sun_stationout_mess with wipeleft
    simon "Is baar phir kis chakkar mein fas gaye ho, Dylan?"
    show ep3 sun_stationout_thatguy with d
    simon "(Arre, ye toh wahi ladka hai jo us raat mila tha.)"
    simon "Suniyega zara."
    simon "Kya aapko pata hai ki mera dost yahan hai ya nahi?"
    show ep3 sun_stationout_badsign with d
    simon "(Ye koi achhi sign nahi hai...)"
    play sound door volume 0.6
    show ep3 sun_stationout_mood with medium_dissolve
    stop music fadeout 7
    simon "Aaj kuch bolne ke mood mein nahi ho, Alfredo?"
    simon "Theek hai."
    show ep3 sun_station_simon_hello with fast_fade
    simon "Um... Hello?"
    simon "Hmm... Ye kuch zyada hi ajeeb hai."
    simon "(Pata nahi Dylan sach mein yahan hai bhi ya nahi...)"
    play music on_the_way volume 0.15
    show ep3 sun_station_simon_whatthe with d
    simon "Ye kya..."
    show ep3 sun_station_dylan_brobail with d
    dylan "Bro!"
    dylan "Mujhe pata tha tum zaroor aaoge!"
    dylan "Mera bail karwao, aur yahan se dafa hote hain."
    show ep3 sun_station_simon_howitworks with d
    simon "Ruko zara."
    simon "Ye sab kaam kaise karta hai?"
    simon "Mera matlab hai, ye koi asli police chowki thodi hai!"
    simon "Agar tum chahte toh yahan se chupchaap nikal sakte the."
    show ep3 sun_station_angela_questioning with d
    angela "Ye toh seedhe The Station ke rules pe sawal utha raha hai, Devilla!"
    show ep3 sun_station_dylan_howitis with d
    dylan "Tum dekh hi rahe ho na yahan kya chal raha hai?"
    dylan "Main yahan se nahi ja sakta."
    dylan "Aur ye sab ek tarah se tumhari hi galti hai..."
    show ep3 sun_station_simon_confused with d
    simon "Mhari galti kaise hui?"
    simon "Maine toh kuch kiya hi nahi."
    simon "Hum log bas wahan gaye the, thodi drinks pi aur thoda maze kiye. Phir main nikal gaya tha."
    show ep3 sun_station_dylan_wenthome with d
    dylan "Aur tumhe kya lagta hai, tum ghar kaise pahuche hoge?"
    show ep3 sun_station_simon_acab with d
    simon "Pata nahi. Shayad maine koi cab ya kuch liya hoga."
    simon "Mujhe theek se yaad nahi hai."
    show ep3 sun_station_dylan_feelingcold with d
    dylan "Tumhe yaad nahi hai ki us raat kitni thand lag rahi thi?"
    show ep3 sun_station_simon_thinking with d
    simon "Nahi, mujhe toh yaad hai ki kaafi garmi thi, aur phir..."
    show ep3 sun_station_simon_nowait with medium_dissolve
    simon "...Nahi, ruko..."
    simon "Haan, mujhe thand toh lag rahi thi!"
    simon "Tumne hi kaha tha ki apni coat pehnne doge."
    show ep3 sun_station_dylan_feelingcold with d
    dylan "Aur kya tumhe yaad hai ki uske baad tumne kya kaha tha?"
    show ep3 sun_station_simon_thinking with d
    simon "Mujhe lagta hai maine kuch bola tha ki Russians ko thand nahi lagti..."
    show ep3 sun_station_devilla_audacity with vpunch
    devilla "TUMHARI HIMMAT KAISE HUI MATRIBHOOMI KE BAARE MEIN AISE BAAT KARNE KI?!" (what_bold=True)
    show ep3 sun_station_devilla_audacity1 with d
    simon "Kis kiske baare mein?"
    show ep3 sun_station_simon_whatnow with d
    angela "Is kamine ki toh..."
    show ep3 sun_station_devilla_littlefriend with medium_dissolve
    devilla "Mujhe pata chala ki tumhara ye dost meri hi country ke logo ki nakal kar raha tha." (what_bold=True)
    show ep3 sun_station_simon_actuallyrussian with d
    simon "(Oh, toh ye sach mein Russian hai!)"
    simon "(Asli Russian sunne ke baad Dylan ka tone kitna ganda lag raha hai.)"
    simon "(Sach mein, mujhe samajh nahi aa raha isne itne saare logo ko kaise bewakoof banaya.)"
    show ep3 sun_station_simon_igetit with d
    simon "Lagta hai mujhe samajh aa gaya ki kya hua tha."
    simon "Shayad maine galti se bol diya hoga ki Dylan Russian hone ka natak karta hai, aur ab tumhe bura lag raha hai."
    menu:
        "Defend Dylan"(True):
            $ ep3_station_defend_dylan = True
            $ player_choice("ep3_station_defend_dylan:true")
            $ points_dylan += 1
            show ep3 sun_station_simon_heslikethat with d
            simon "Par waise ye hai thoda ajeeb."
            simon "Main kasam khata hu iska irada galat nahi hota."
            simon "Iska dil bahut saaf hai."
            show ep3 sun_station_dylan_thanks with d
            dylan "Thanks, bro."
            dylan "Tum sach mein ek real bro ho."
            show ep3 sun_station_simon_heslikethat with d
            simon "Please, yaar, ispe thoda aaram se pesh aao."
            simon "Itni choti si galti ke liye isko andar rakhna bilkul fair nahi hai."
        "Dylan ko dosh do":
            $ ep3_station_defend_dylan = False
            $ player_choice("ep3_station_defend_dylan:false")
            show ep3 sun_station_simon_him with d
            simon "Waise isme meri se zyada iski galti hai."
            simon "Iska aisi harkat karne ka decision lene se mera koi lena-dena nahi tha."
            show ep3 sun_station_simon_nobro with d
            dylan "Bro..."
            show ep3 sun_station_simon_him with d
            simon "Par phir bhi, kya ye sab thoda zyada nahi ho raha?"
            simon "Itni choti si galti ke liye isko detain karna bilkul theek nahi hai."
    show ep3 sun_station_devilla_notwhole with d
    devilla "Oh, par baat sirf itni nahi hai." (what_bold=True)
    show ep3 sun_station_devilla_accent with d
    devilla "Tumhe kya lagta hai main sirf isliye gussa hu kyunki ek bewakoof ladke ne nakli bolne ka tarika banaya tha?" (what_bold=True)
    show ep3 sun_station_simon_madforless with d
    simon "(Yeh aisi type ki lagti hai jo choti-choti baaton par bhi gussa ho jaye.)"
    simon "(Yeh mujhe yaad dila rahi hai...)"
    show ep3 sun_station_simon_lily with d
    simon "... Lily."
    play sound snap volume 0.7
    show ep3 sun_station_devilla_boy with d
    play sound snap volume 0.7
    devilla "Sunno, kid." (what_bold=True)
    show ep3 sun_station_devilla_iwassaying with d
    devilla "Jaise ki main keh rahi thi..." (what_bold=True)
    show ep3 sun_station_devilla_iwassaying_1 with d
    devilla "Problem yeh hai ki tum dono ne hamare pet bhaaloo ko drink pila di." (what_bold=True)
    devilla "Aur phir tumne use chhod diya." (what_bold=True)
    show ep3 sun_station_simon_weletloose with d
    simon "Humne chhod diya..."
    show ep3 sun_station_simon_petbear with d
    simon "TUMHARA PET BEAR?!"
    show ep3 sun_station_angela_hemattered with d
    angela "Woh hamare liye bahut matter karta hai."
    angela "Pata nahi abhi woh kahan hoga?"
    angela "Bahar un sardi bhari, udaas sadko par."
    show ep3 sun_station_simon_theresabear with d
    simon "Tumhara matlab hai city mein koi bhalu khula ghum raha hai?!"
    show ep3 sun_station_simon_andyou with d
    simon "Aur tumhe sirf is baat ki fikar hai ki use thand lag rahi hogi?"
    simon "Bhaaluon ke fur isliye hi toh hota hai na?"
    show ep3 sun_station_devilla_timetopay with d
    devilla "Ye thoda disrespect karne jaisa hai." (what_bold=True)
    devilla "Aakhirkaar, mujhe lagta hai ki ye sab tumhari hi galti hai." (what_bold=True)
    devilla "Aur ab time aa gaya hai ki tum iski price chukaao." (what_bold=True)
    show ep3 sun_station_dylan_youleft with d
    dylan "Jab tum bhaag gaye, toh saara blame mujhpe aa gaya."
    show ep3 sun_station_simon_overwith with d
    simon "Theek hai, ab isse khatam karte hain."
    simon "Mujhe kya karna hoga sab theek karne ke liye aur Dylan ko yahan se nikalne ke liye?"
    show ep3 sun_station_devilla_wdym with d
    devilla "Tumhara kya matlab hai?" (what_bold=True)
    devilla "Usne tumhe pehle hi bata diya. Bas bail bhar do." (what_bold=True)
    show ep3 sun_station_simon_comeon with d
    simon "Acha ji... Ye toh koi asli police station bhi nahi hai!"
    show ep3 sun_station_angela_rules with d
    angela "Haan, par rules toh phir bhi follow karne padenge na."
    show ep3 sun_station_angela_here with d
    angela "Yeh lo. Jitna amount tumhe pay karna chahiye."
    show ep3 sun_station_simon_looking with d
    pause
    show ep3 sun_station_simon_allthis with vpunch
    simon "YEH TOH BAHUT ZYADA HAI!"
    show ep3 sun_station_simon_ajoke with d
    simon "Tum mazaak kar rahi ho kya!"
    simon "Main iska kharcha nahi utha sakta."
    simon "Koi aur tarika bhi toh hoga..."
    show ep3 sun_station_angela_hecant with d
    angela "Devilla! Isne bola na ki yeh iska kharcha nahi utha sakta!"
    angela "Fir toh hume isse khud hi karwana padega..."
    show ep3 sun_station_simon_that with d
    simon "Tumhara is \"is\" se exact kya matlab hai?"
    show ep3 sun_station_devilla_withouthbear with d
    devilla "Tumhe pata hai na ki hum apne bhaaloo ke bina The Test nahi kar sakte!" (what_bold=True)
    show ep3 sun_station_dylan_wow with None
    dylan "Wow."
    dylan "Kya yeh log tumhe The Test dene denge?"
    dylan "Main hamesha se The Test dena chahta tha!"
    show ep3 sun_station_devilla_quiet with hpunch
    devilla "Chup raho, impostor!" (what_bold=True)
    show ep3 sun_station_simon_whattest with d
    simon "Ruko. Ye kaisa test hai?"
    show ep3 sun_station_dylan_triathlon with d
    dylan "Ye test ek aise erotic triathlon jaisa hai jahan sirf sabse strong log end tak pahonchte hain."
    show ep3 sun_station_simon_notbad with d
    simon "Mujhe toh ye itna bura nahi lag raha."
    simon "Par is sab mein bhaaloo kahan se beech mein aa gaya?!"
    show ep3 sun_station_dylan_iwannaknow with d
    dylan "Ye toh main bhi hamesha se jaanna chahta tha!"
    show ep3 sun_station_devilla_improvise with d
    devilla "Mujhe lagta hai hum thoda improvising karke bhaaloo wale part ko hata sakte hain." (what_bold=True)
    devilla "Par phir Ye Test lagbhag impossible ho jayega." (what_bold=True)
    show ep3 sun_station_angela_doit with d
    angela "Hum ye kar sakte hain, Devilla!"
    angela "Use ye test lene do. Please!"
    show ep3 sun_station_devilla_fine with d
    devilla "Theek hai." (what_bold=True)
    devilla "Agar tumne test paas kar liya, toh main tumhare dost ko chhod dungi." (what_bold=True)
    show ep3 sun_station_simon_neversaid with hpunch
    simon "1 minute ruko!"
    show ep3 sun_station_devilla_shh1 with d
    simon "Maine toh abhi haan bhi nahi bola hai!"
    play sound throw_bag volume 0.7
    show ep3 sun_station_devilla_shh with d
    pause 0.25
    show black_screen as ep3 with d
    stop music fadeout 1
    devilla "Shhh..." (what_bold=True)
    play music you_cant_stop_me fadein 4
    show oppaiman_presents with medium_fade
    pause 2
    scene black as ep3 with medium_fade
    show black_screen as ep3 with d
    show ep3 titlecard with None
    $ on_screen_translation(episode_3_name, interact=False)
    pause 4
    $ on_screen_translation(episode_3_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_3_name, interact=False)
    pause 4
    simon "Arey girls, mano baat!"
    simon "Tum log aisa nahi kar sakti!"
    simon "Dylan?!"
    simon "Koi hai? Sun raha hai koi?!"
    jump ep3_04_challenge