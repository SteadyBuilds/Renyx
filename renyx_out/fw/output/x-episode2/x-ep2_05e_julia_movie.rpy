label ep2_05_ending:
    show ep2 fri_game_ending_goodmovie with long_fade
    julia "Ye movie kitni achhi hai!"
    show ep2 fri_game_ending_verygood with d
    simon "Haan, bohot achhi..."
    simon "(Kitni sundar hai ye.)"
    show ep2 fri_game_ending_doingthis with medium_dissolve
    julia "Hmm?"
    menu:
        "Kiss her"(True):
            $ ep2_julia_kiss = True
            $ player_choice("ep2_julia_kiss:true")
            $ points_julia += 1
            play music like_seasons_change fadein 4 volume 0.17
            show ep2 fri_game_ending_outfit with long_dissolve
            simon "Mujhe lagta hai tumhari work uniform se ye look zyada pasand hai."
            show ep2 fri_game_ending_doingit with long_dissolve
            julia "(Ahh... isne sach mein kar diya!)"
            julia "(Pata nahi main sahi se kar rahi hu ya nahi.)"
            julia "(Bas ummeed hai ise pasand aaye.)"
            show ep2 fri_game_ending_julia_bitelips with d
            julia "(Kitna soft hai ye...)"
            julia "(Isne mujhe kiss karne ke liye ekdum perfect time choose kiya!)"
            show ep2 fri_game_ending_rightway with d
            julia "(Main khud ko mushkil se control kar pa rahi hu.)"
            julia "(Meri body apne aap move ho rahi hai!)"
            show ep2 fri_game_ending_toofast with d
            julia "(Main isko zyada fast nahi le jaana chahti, par...)"
            julia "Mujhe ummeed hai tumhe isse koi problem nahi hai."
            show ep2 fri_game_ending_simon_good with d
            simon "Mujhe koi problem nahi hai agar tumhe nahi hai toh."
            show ep2 fri_game_ending_gentleman with d
            julia "(Kitna gentleman hai!)"
            julia "(Ab jab mujhe permission mil gayi hai...)"
            show ep2 fri_game_ending_happening with medium_dissolve
            julia "Ah..."
            julia "(Yaqeen nahi ho raha ye sach mein ho raha hai...)"
            julia "[name]..."
            show ep2 fri_game_ending_barelytalk with d
            julia "(Mujhse toh bolte bhi nahi ban raha!)"
            show ep2 fri_game_ending_simoni with d
            julia "[name], I..."
            julia "(Main kitni geeli ho rahi hu!)"
            julia "(Par main aise hi seedha nahi bol sakti!)"
            show ep2 fri_game_ending_whatswrong with d
            simon "Kya hua?"
            show ep2 fri_game_ending_canthelp with d
            simon "(Main khud ko rok nahi pa raha...)"
            simon "(Mera lund dhadak raha hai!)"
            julia "(Ye kaisa feel ho raha hai?)"
            show ep2 fri_game_ending_notice with d
            julia "(Kya ise pata chalega ki main andar se kitni wet ho chuki hu?)"
            show ep2 fri_game_ending_comingatme with d
            simon "(Wah, ye toh poore full mood mein hai!)"
            julia "(Iske kisses se mujhe kitna acha feel ho raha hai...)"
            julia "(Par mujhe khud samajh nahi aa raha ki main kya kar rahi hu.)"
            show ep2 fri_game_ending_insideme with medium_dissolve
            julia "(Ye andar se aisi aag kyu bhadak rahi hai?)"
            julia "(Maine pehle kabhi kisi guy ke sath itna sab nahi kiya.)"
            julia "(Mujhe lag raha hai main bas phat padungi.)"
            show ep2 fri_game_ending_explode with long_dissolve
            julia "(Par ye ek aisi cheez hai jo main sach mein chahti hu!)"
            simon "(Ye kitni zor se saansein le rahi hai. Kya isne pehle kabhi kisi guy ke sath sex nahi kiya?)"
            show ep2 fri_game_ending_allover with long_dissolve
            julia "(Main chahti hu ki iske haath meri poori body pe chalein!)"
            show ep2 fri_game_ending_handling with medium_dissolve
            simon "(Ye thodi nervous lag rahi hai, par agar sach mein aisi baat hai, toh ye sab kuch kaafi ache se handle kar rahi hai!)"
            show ep2 fri_game_ending_ahand with medium_dissolve
            simon "(Main bhi iski thodi help kar deta hu.)"
            show ep2 fri_game_ending_toofar with d
            julia "Aahhh..."
            simon "(Kya main kuch zyaada aage toh nahi ja raha?)"
            show ep2 fri_game_ending_touched with d
            julia "(Mmmm... Isse pehle mujhe kisi ne is tarah se touch nahi kiya!)"
            show ep2 fri_game_ending_softlips with long_dissolve
            julia "(Iske lips kitne soft hain...)"
            julia "(Sochti hu agar ye mere nipples pe touch karenge toh kaisa lagega.)"
            show ep2 fri_game_ending_experience with long_dissolve
            simon "(Jitna iska experience lagta hai, us hisab se ye kamaal ki kisser hai.)"
            julia "(Kya main zyaada aage badh rahi hu?)"
            simon "(Kya ye chahti hai ki main aur aage jaun?)"
            show ep2 fri_game_ending_simon2 with d
            julia "[name], I..."
            stop music
            play sound phone_vibrate2 volume 0.1
            show ep2 fri_game_ending_allright with None
            "*Bzzzt.*"
            simon "Kya hua?"
            show ep2 fri_game_ending_mymom with d
            julia "Meri mom ka phone hai!"
            show ep2 fri_game_ending_behome with long_dissolve
            julia "Yaar, woh kitni strict hai!"
            show ep2 fri_game_ending_runhome with long_dissolve
            julia "Mujhe ghar jaana padega."
            menu:
                "Ask her to stay"(True):
                    play music midsummer_waltz volume 0.15 
                    show ep2 fri_game_ending_longer with d
                    simon "Tum thodi der aur kyon nahi rukti?"
                    show ep2 fri_game_ending_could with d
                    julia "Mera bhi bohot dil hai ki ruk jaun!"
                    show ep2 fri_game_ending_icant with long_dissolve
                    julia "Par main nahi ruk sakti..."
                    show ep2 fri_game_ending_imglad with d
                    julia "Waise, ye sun kar mujhe bohot achha laga."
                    show ep2 fri_game_ending_holdback with long_dissolve
                    julia "(Main mushkil se khud ko isse alag kar paayi hu!)"
                    julia "(Mera sach mein yahan rukne ka dil tha!)"
                    show ep2 fri_game_ending_yousure with d
                    simon "Tumhe pakka pata hai?"
                    simon "Aisa kya karu ki tum apna irada badal lo?"
                    show ep2 fri_game_ending_noneed with d
                    julia "Tumhe kuch karne ki zaroorat nahi hai."
                    julia "Par agar tum chahte ho ki hum dobara milen aur thoda aur time spend karen..."
                    show ep2 fri_game_ending_letgo with medium_dissolve
                    julia "Toh tumhe mujhe jaane dena hoga."
                    julia "Matlab, wo mujhe room mein thodi band kar degi ya kuch."
                    julia "Par main unka ye bhashan sunna nahi chahti ki koi ladka mujhe pregnant kar dega."
                    play sound dress volume 0.5
                    show ep2 fri_game_ending_soclose with long_dissolve
                    simon "(Damn!)"
                    show ep2 fri_game_ending_moretime with long_dissolve
                    julia "Par main pakka wapas aaungi, aur agli baar hum aur zyaada time sath spend karenge."
                    stop music fadeout 6
                    show ep2 fri_game_ending_begreat with wiperight
                    simon "Ye toh bohot badhiya hoga!"
                    julia "Milte hain, [name]!"
                    $ points_julia += 1
                "Use jaane do":
                    show ep2 fri_game_ending_shame with long_dissolve
                    simon "Bada bura lag raha hai ki tumhe jaana pad raha hai."
                    play sound dress volume 0.5
                    show ep2 fri_game_ending_behave with long_dissolve
                    julia "Agar tum acche se rahoge, toh shayad main kisi aur din wapas aa sakti hu."
                    stop music fadeout 3
                    show ep2 fri_game_ending_begreat with wipeleft
                    julia "Milte hain, [name]!"
                    simon "Bye, Julia!"
        "Use kiss mat karo":
            $ ep2_julia_kiss = False
            $ player_choice("ep2_julia_kiss:false")
            $ points_julia -= 1
            show ep2 fri_game_ending_badidea with d
            simon "(Sahi hai...)"
            simon "(Ye kuch zyada theek idea nahi hai.)"
            show ep2 fri_game_ending_focus with d
            simon "(Yehhi sahi rahega ki movie pe dhyan du.)"
            show ep2 fri_game_ending_didntgo with long_dissolve
            julia "Jaisa socha tha, waisa bilkul nahi gaya."
            show ep2 fri_game_ending_themovie with d
            simon "Tumhara matlab movie ki baat kar rahi ho?"
            play sound dress2 volume 0.5
            show ep2 fri_game_ending_yesmovie with long_dissolve
            julia "Haan, movie hi..."
            julia "Kaafi late ho gaya hai. Ab mujhe nikalna chahiye."
            play sound dress volume 0.5
            show ep2 fri_game_ending_youok with long_dissolve
            simon "Sab theek toh hai na?"
            show ep2 fri_game_ending_worry with d
            julia "Haan, sab bilkul theek hai!"
            julia "Bahut maza aaya."
            show ep2 fri_game_ending_seeyou with long_dissolve
            julia "Milte hain, [name]!"
            simon "Bye, milte hain!"
    jump ep2_06_night_job