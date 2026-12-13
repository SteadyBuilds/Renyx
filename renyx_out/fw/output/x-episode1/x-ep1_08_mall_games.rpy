label ep1_08_mall_games:
    hide screen cellphone
    stop music fadeout 4
    play sound door_shop_bell
    show ep1 mon_arcade_arcade_entrance with fade
    simon "(Whoa. Yeh jagah kitni achhi hai!)"
    simon "Pata nahi yahan Dance Dance Supreme hai ya nahi."
    show ep1 mon_arcade_julia_shows with hpunch
    j "Tumne abhi kya kaha... DANCE DANCE SUPREME?!"
    show ep1 mon_arcade_simon_jumps with d
    simon "(Holy shit! Ye ladki kahan se achanak tapak padi!)"
    j "HAHAHA!"
    play music red_light_boogie volume 0.15
    show ep1 mon_arcade_julia_ent_talks_laugh with d
    j "Bada darr gaya tum toh, hai na?"
    show ep1 mon_arcade_julia_ent_silent_reg with d
    simon "K-kya kaun ho tum?!"
    simon "(Mera toh dil hi baith gaya tha!)"
    show ep1 mon_arcade_julia_ent_silent_checkedout with d
    simon "(Par yeh ladki thodi cute toh hai.)"
    show ep1 mon_arcade_simon_ent_talks_sorry with d
    simon "Sorry, bas main yahan naya hu na, isliye expect nahi kiya tha ki koi achanak mujhse baat karega..."
    show ep1 mon_arcade_julia_ent_talks_reg with d
    j "Maine tumhe Dance Dance Supreme bolte hue sun liya..."
    j "...Toh main ek solid rival ko dhoondhne ka mauka kaise chhod sakti thi!"
    show ep1 mon_arcade_julia_ent_talks_smiles with d
    julia "Mera naam Julia hai waise."
    show ep1 mon_arcade_julia_ent_talks_teasing with d
    julia "Yaad rakhna jab main 1v1 match mein tumhara haal kharab kar dungi."
    show ep1 mon_arcade_julia_ent_silent_reg with d
    simon "(Kya...?!)"
    show ep1 mon_arcade_julia_ent_talks_reg with d
    julia "Main is duniya ki sabse best Dance Dance Supreme player hu!"
    show ep1 mon_arcade_julia_ent_talks_points with d
    julia "Woh wahan un losers ko dekh rahi ho? Unhe laga tha ki woh mujhe hara denge."
    julia "Fir maine unhe bataya ki asli cheez kya hoti hai."
    show ep1 mon_arcade_kids with d
    simon "(Woh teeno wahan jo hain...?)"
    show ep1 mon_arcade_kids2 with d
    simon "(...Aisa lag raha hai jaise unki aatma hi nikal gayi ho.)"
    show ep1 mon_arcade_kids3 with d
    simon "(Lagta hai life ki saari khushi khatam ho chuki hai inki.)"
    show ep1 mon_arcade_kids4 with d
    simon "(Inki nazrein bilkul bejaan aur khoyi hui hain.)"
    show ep1 mon_arcade_kids with d
    simon "(Kya yeh game mein itni achhi hai?)"
    show ep1 mon_arcade_julia_ent_talks_teasing with d
    stop music fadeout 2
    julia "Oye? Darr ke bhaag toh nahi raha hai?"
    show ep1 mon_arcade_simonmind_1 with fade
    play music free_will_possession volume 0.4
    simon "Pagal, paagal Julia..."
    simon "Kitna confidence hai."
    simon "Chahe mujhe accident se pehle ki zyada baatein yaad na ho..."
    show ep1 mon_arcade_simonmind_hospital with d
    simon "Lekin jab se hospital se aaya hu, mera ye game khelne ka bada mann kar raha tha."
    show ep1 mon_arcade_simonmind_2 with d
    simon "Pata nahi maine kitne ghante is game pe bitaye hain..."
    simon "Maine jo skills seekhi hain..."
    show ep1 mon_arcade_simonmind_3 with hpunch
    simon "Jab baat Dance Dance Supreme ki aati hai..."
    show ep1 mon_arcade_simonmind_4 with vpunch
    simon "MAIN PRO HU!"
    stop music
    show ep1 mon_arcade_simon_ent_talks_confident with None
    simon "Chal, khelte hain."
    play music slime_time volume 0.15
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "Main machine mein apne naam daal deti hu. Tumhara naam kya hai?"
    simon "Mera naam [name] hai."
    julia "[name]... Ho gaya!"
    show ep1 mon_arcade_julia_play_talks_teasing with d
    julia "Waise bhi jab main tumhe hara dungi, toh tumhara naam wahan dikhne wala nahi hai."
    julia "Hahahaha!"
    show ep1 mon_arcade_julia_play_talks_curious with d
    julia "Interesting... Meri baat sunke zara sa bhi reaction nahi diya."
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "Pata hai? Humein isko thoda aur interesting banana chahiye..."
    show ep1 mon_arcade_julia_play_silent_reg with d
    simon "Kaise?"
    show ep1 mon_arcade_julia_play_talks_happy with d
    julia "Jeetne wale ke liye ek inaam hona chahiye na!"
    show ep1 mon_arcade_julia_play_talks_sexy with d
    julia "Agar tum jeete, toh main tumhe aisi cheez dungi jo tum miss nahi karna chahoge."
    show ep1 mon_arcade_julia_play_talks_reg with d
    julia "Lekin aisa hone wala nahi hai."
    julia "Aur jab main jeetungi, toh apna inaam khud chunungi."
    julia "Kaisa laga idea?"
    show ep1 mon_arcade_julia_play_silent_reg with d
    simon "Done, deal pakki."
    show ep1 mon_arcade_simon_play_silent_thinking with d
    simon "(Ye kafi confident lag rahi hai, par main is game mein BAHUT ACHHA hu...)"
    "(Main kaise khelu?)"
    menu:
        "Fair game"(True):
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "Dikhao tum mein kitna dam hai!"
            jump ep1_08_mall_games_fair
        "Use buri tarah harao":
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "Tumhe pachtawa hoga mujhse bet lagane ka!"
            jump ep1_08_mall_games_crush
        "Shayad mujhe ise jeetne dena chahiye":
            show ep1 mon_arcade_simon_play_talks_reg with d
            simon "Dekhte hain kya hota hai!"
            jump ep1_08_mall_games_lose
    return
    label ep1_08_mall_games_fair:
        show ep1 mon_arcade_both_play_talking with wipeup
        play sound game_sfx_1 volume 0.5
        simon "Whoa, tum kafi acchi ho!"
        pause 0.5
        play sound game_sfx_2 volume 0.5
        julia "Tum bhi kuch kam nahi ho!"
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        simon "Ab asli test shuru hone wala hai..."
        pause 0.5
        play sound game_sfx_error volume 3
        julia "Ugh... Aisa ho hi nahi sakta!"
        show ep1 mon_arcade_both_play_simonwins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "[name!u] JEET GAYA!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Manna padega, maine socha nahi tha tum itna accha kheloge."
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Tum toh hawa ki tarah move kar rahe ho, Twinkle Toes."
        julia "Par ye toh bas lucky the ki main thodi out of practice thi."
        show ep1 mon_arcade_simon_play_silent_thinking2 with d
        simon "(Huh? Kya isne ye nahi kaha tha ki ye abhi un doosre bando ke khilaaf khel rahi thi?)"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Well, mujhe ab chalna chahiye..."
        show ep1 mon_arcade_simon_play_talks_prize with d
        simon "Ruko. Mera inaam kahan hai?"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Oh, mainooli nahi hoon."
        show ep1 mon_arcade_julia_play_talks_service with d
        julia "Mere paas tumhare liye ekdum geeli aur mulayam cheez hai."
        julia "Kaisa laga idea?"
        show ep1 mon_arcade_simon_play_silent_surprised with d
        simon "Gulp."
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Abhi aayi bas."
        show ep1 mon_arcade_simon_play_silent_happy with d
        simon "(Oh, boy. Ye toh kuch zyada hi accha hai!)"
        simon "(Zyadatar log mera mazak udate agar mujhe aise game khelte dekhte.)"
        simon "(Kash ye sab mujhe abhi dekh sakte!)"
        show ep1 mon_arcade_julia_ent_silent_ice with wipeup
        simon "(Woh aa gayi!)"
        stop music fadeout 4
        simon "Tumhare paas kya hai wahan?"
        stop music
        show ep1 mon_arcade_julia_ent_talks_giveice with None
        julia "Jo jeetega, uske liye ice cream!"
        play music red_light_boogie volume 0.17
        show ep1 mon_arcade_simon_ent_talks_looksice with d
        simon "Oh..."
        show ep1 mon_arcade_simon_ent_silent_disappointed with d
        simon "(Yeh pehle hi dekh lena chahiye tha...)"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Tumhe dekh ke lagta hi nahi ki tumne ye game pehle nahi khela."
        julia "Maine toh pichle saal Japan mein rehne ke time se khelna shuru kiya tha."
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Oh, tum foreign mein rehti thi? Wahan kaafi maza aaya hoga."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Maza toh aaya tha, par ghar ki bahut yaad aati thi."
        show ep1 mon_arcade_julia_ent_silent_ice_happy with d
        simon "Wahan kya kar rahi thi tum? Agar student exchange program tha, toh pakka tum padhai mein bahut tez hogi!"
        show ep1 mon_arcade_julia_ent_talks_ice_unsure with d
        julia "Pata nahi tez kehna theek hoga ya nahi..."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Maine wahan ki bhasha seekhi aur ek part-time job bhi ki thi."
        julia "Par wapas aane ke baad usse mujhe koi acchi job milne mein help nahi hui."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Iski job itni buri hai kya?)"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Galat mat samjhna. Job acchi hai meri, par mujhe saare boring kaam karne padte hain."
        show ep1 mon_arcade_flashback_01 with d
        julia "Bas Excel sheets aur reports."
        julia "Bade bade numbers. Bahut saari maths."
        show ep1 mon_arcade_flashback_02 with d
        julia "Aur non-stop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Mujhe toh sunne mein theek-thaak job lag rahi hai.)"
        show ep1 mon_arcade_julia_ent_talks_ice_unsure with d
        julia "Upar se mera schedule bilkul kharab rehta hai."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Isi liye main yahan itni baar aati hu."
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Iska matlab mujhe tumse dobara milne ka mauka milega?"
        show ep1 mon_arcade_julia_ent_talks_ice_happy with d
        julia "Kya tum isme interested ho?"
        julia "Agli baar, shart thodi aur interesting banayein kya?"
        julia "Kuch aisi jo..."
        show ep1 mon_arcade_julia_ent_talks_ice_service with d
        julia "...aur zyada interesting ho."
        show ep1 mon_arcade_julia_ent_talks_ice_confident with d
        julia "Main tab tak peeche nahi hatungi jab tak tumhe hara na du."
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Abhi toh mujhe jaana hoga. Shayad main kisi meeting ke liye late ho rahi hu."
        show ep1 mon_arcade_julia_ent_silent_ice_happy with d
        simon "Agli baar agle hafte same time pe milte hain?"
        show ep1 mon_arcade_julia_ent_talks_ice_reg with d
        julia "Apna number do mujhe. Rematch ke liye call karungi tumhe!"
        show ep1 mon_arcade_julia_ent_silent_ice_reg with d
        simon "Theek hai!"
        show ep1 mon_arcade_julia_ent_talks_ice_happy with d
        julia "Yeh hui na baat!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Milte hain fir, Twinkle Toes!"
        $ ep1_win_arcade = True
        $ player_choice("ep1_win_arcade:true")
        jump ep1_08_mall_games_finale
    label ep1_08_mall_games_crush:
        show ep1 mon_arcade_both_play_talking with wipedown
        play sound game_sfx_1 volume 0.5
        julia "Damn, tum bahut fast ho!"
        pause 0.5
        play sound game_sfx_2 volume 0.5
        simon "Maine toh abhi shuru kiya hai."
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        julia "Ohh, ab asli mushkil part aane wala hai!"
        show ep1 mon_arcade_both_play_simonwins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "[name!u] JEET GAYA!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_sad with d
        julia "Ouch..."
        julia "Lagta hai maine tumhe kam aankh liya tha..."
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "Tumne yeh kaise kiya?"
        julia "Tum cheating kar rahe the kya?"
        show ep1 mon_arcade_simon_ent_talks_confident with d
        simon "Main bas itna accha hu."
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Toh fir tumhe koi inaam nahi milne wala!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Yeh fair game nahi tha."
        show ep1 mon_arcade_simon_play_talks_prize with d
        simon "Arre yaar, maine koi cheating nahi ki!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Nahi, par jis tarah se tum move kar rahe the, lagta hai tum koi pro ho."
        show ep1 mon_arcade_simon_play_talks_reg with d
        simon "Main ye game bachpan se khel raha hu."
        show ep1 mon_arcade_simon_play_silent_thinking with d
        simon "(Shayad...)"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Achha, toh yeh baat hai!"
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Maine toh bas pichle saal hi khelna shuru kiya tha."
        julia "...Waise Japan mein ye game kaafi popular hai."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Haan, bilkul. Wahan toh kaafi achhe honge hi."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Hote hi hain. Maine bhi best logon se hi seekha hai."
        stop music fadeout 2
        julia "Main jab Tokyo mein rehti thi, tab meri practice kaafi achhi ho gayi thi."
        show ep1 mon_arcade_simon_play_talks_surprised with d
        simon "Tum game seekhne ke liye Japan gayi thi?"
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "Nahi, bhala aise kaise!"
        play music red_light_boogie volume 0.2
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Main wahan bhasha padhne gayi thi."
        julia "Wahan rehke maine part-time job try karne ki bhi koshish ki thi."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Oh, yeh toh kaafi cool hai."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Haan, par sab kuch plan ke hisaab se nahi hua."
        julia "Toh phir, ab yahan wapas kaam pe lagna pada."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Jisse yaad aaya, mujhe shayad koi meeting ya kuch attend karna hai."
        show ep1 mon_arcade_flashback_01 with d
        julia "Wahi Excel sheets aur reports wala din."
        julia "Bade numbers. Dher saari maths."
        show ep1 mon_arcade_flashback_02 with d
        julia "Aur non-stop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Mujhe toh kisi aam job jaisi hi lagti hai.)"
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Par tumhare sath khelne mein maza aaya."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Agli baar, main aur bhi achha khelungi. Tum is baat pe bharosa rakh sakte ho!"
        julia "Tab hum rewards ke baare mein baat karenge."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Mujhe apna number do. Rematch ke liye tumhe call karungi!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Theek hai!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Baad mein milte hain!"
        show ep1 mon_arcade_julia_ent_silent_leaving with d
        simon "Haan, milte hain..."
        $ ep1_win_arcade = True
        $ player_choice("ep1_win_arcade:true")
        jump ep1_08_mall_games_finale
    label ep1_08_mall_games_lose:
        show ep1 mon_arcade_both_play_talking with wipeleft
        play sound game_sfx_1 volume 0.5
        julia "Hahaha. Mujhe laga tha tum kam se kam try toh karoge!"
        pause 0.5
        play sound game_sfx_error  volume 3
        simon "..."
        pause 0.5
        play sound game_sfx_2 volume 0.5
        julia "Yeh toh kisi bachhe se toffee cheenne jaisa tha!"
        pause 0.5
        play sound game_sfx_error volume 3
        simon "..."
        show ep1 mon_arcade_both_play_toughpart with d
        play sound game_sfx_6 volume 0.5
        julia "Bwahahaha! Agar mujhe pata hota ki tum itne bure ho, toh main apne aankh band karke khelti!"
        show ep1 mon_arcade_both_play_juliawins with vpunch
        play sound game_sfx_9 volume 0.5
        ep1_arcade_machine "JULIA JEET GAYI!" (what_bold=True)
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Umeed hai tum haarne ke baad rone wale nahi ho!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "(Yeh ladki bhi na, badi ajeeb hai!)"
        menu:
            "Rematch ke liye pucho":
                show ep1 mon_arcade_simon_play_talks_reg with d
                simon "Sahi hai. Ek baar aur khelte hain."
                show ep1 mon_arcade_julia_play_talks_teasing with d
                julia "Kya sabke samne bezzati karwana kaafi nahi tha?"
                julia "Chalo, jaisi tumhari marzi."
                jump ep1_08_mall_games_crush
            "Kuch mat kaho":
                pass
        show ep1 mon_arcade_julia_play_talks_queen with d
        julia "Abhi bhi queen main hi hu, baby!"
        show ep1 mon_arcade_julia_play_talks_teasing with d
        julia "Par tumme talent hai. Itna toh main dekh sakti hu."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Lagta hai hume ek baar aur try karna chahiye."
        stop music fadeout 4
        julia "Kisi aur din, matlab."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Mujhe ab kaam pe waapas jana chahiye."
        show ep1 mon_arcade_flashback_01 with d
        julia "Abhi toh office ke kaam aur reports mera wait kar rahe hain."
        julia "Bade numbers. Bohot saara math."
        show ep1 mon_arcade_flashback_02 with d
        julia "Aur non-stop meetings."
        show ep1 mon_arcade_simon_ent_silent_thinking with d
        simon "(Sunne mein toh kaafi normal job lag rahi hai.)"
        play music red_light_boogie volume 0.15
        julia "Par main apna inaam liye bina kahin nahi jaane wali, of course."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Oh, main toh iske baare mein bhul hi gaya tha."
        simon "Toh meri queen, tumhara kya hukum hai?"
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Oh, mujhe yahi sab toh pasand hai!"
        julia "Tum jaan buch ke apni performance chupaa rahe the, hai na?"
        show ep1 mon_arcade_simon_play_talks_oops with d
        simon "Kyaaa? Aisa kuch nahi hai..."
        show ep1 mon_arcade_julia_play_talks_serious with d
        julia "Pakka na ki tum cheat nahi kar rahe the..."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Agle hafte fir se khelte hain."
        show ep1 mon_arcade_julia_play_talks_happy with d
        julia "Ye lo mera hukm."
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Jo tumhara hukum."
        show ep1 mon_arcade_julia_play_talks_reg with d
        julia "Mujhe apna number do. Rematch ke liye call karungi tumhe!"
        show ep1 mon_arcade_julia_play_silent_reg with d
        simon "Theek hai!"
        show ep1 mon_arcade_julia_play_talks_leaving with d
        julia "Sahi hai. Mujhe ab chalna padega."
        show ep1 mon_arcade_julia_ent_silent_leaving with d
        julia "Milte hain, Twinkle Toes!"
        simon "Bye Julia!"
        $ ep1_win_arcade = False
        $ player_choice("ep1_win_arcade:false")
        jump ep1_08_mall_games_finale
label ep1_08_mall_games_finale:
    show ep1 mon_arcade_simon_ent_leaving with d
    stop music fadeout 4
    simon "(Mujhe bhi ab yahan se nikalna chahiye.)"
    simon "(Mere paas abhi thoda time hai.)"
    play sound door_shop_bell
    $ went_games = True
    jump ep1_05_mall_fr
    return