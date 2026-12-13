label ep2_08_sue_sexy:
    $ award_manager.block_notify()
    show ep2 fri_sexy_simon_secret with d
    simon "Asli trick ye hai ki haath garam rakhne chahiye."
    simon "Tum apne thighs ke beech mein rakh ke unhe garam kar sakti ho."
    show ep2 fri_sexy_sue_howso with d
    sue "Matlab kaise?"
    show ep2 fri_sexy_simon_likethis with d
    simon "Aise."
    show ep2 fri_sexy_sue_sleepy with d
    sue "Haah..." (what_italic=True)
    sue "Achha, ye baat hai..."
    show ep2 fri_sexy_simon_also with medium_dissolve
    simon "Uh..."
    simon "(Good night, Sue.)"
    show ep2 fri_sexy_simon_sleepy with d
    simon "(Mujhe utni thand nahi lag rahi jitni shayad isse lag rahi hogi.)"
    simon "(Par is mausam ki wajah se mujhe bhi neend aa rahi hai.)"
    show ep2 fri_sexy_simon_rest with long_dissolve
    simon "(Thodi der aaram hi kar leta hu.)"
    show black as ep2 with longest_dissolve
    simon "Zzzzzzzz."
    show ep2 fri_sexy_sue_wakesup with long_fade
    sue "Hmm..."
    sue "(Yahan toh bhalu jaisi thand hai.)"
    show ep2 fri_sexy_sue_howhe with d
    sue "(Ye aise kaise calm baitha hai?)"
    sue "(Ye abhi tak kitna garam hai.)"
    show ep2 fri_sexy_sue_wontmind with d
    sue "(Mujhe nahi lagta isko bura lagega agar main ye karu toh.)"
    show ep2 fri_sexy_simon_muchbetter with d
    sue "(Ahhhh...)"
    stop music fadeout 6
    show black as ep2 with longest_dissolve
    sue "(Ab kaafi behtar lag raha hai...)"
    pause 1
    sue "Zzzzzzzz."
    pause 1
    simon "Zzz..."
    pause 1
    play sound power_off volume 0.8
    pause 0.5
    simon "Huh?"
    show ep2 fri_sexy_lightsout with longest_dissolve
label ep2_08_sue_sexy_replay:
    simon "(Light chali gayi kya?)"
    simon "(Ya mall wale bijli bacha rahe hain kuch aisa scene hai?)"
    show ep2 fri_sexy_simon_acoff with d
    simon "(Chalo, kam se kam is chakkar mein AC toh band hua.)"
    simon "(Aur thand bhi dheere-dheere kam ho rahi hai.)"
    show ep2 fri_sexy_simon_suesleep with d
    simon "(Isse Sue bhi aaram se so payegi.)"
    show ep2 fri_sexy_simon_whatthe with d
    simon "(Ye kya chal raha hai...?!)"
    simon "(Lagta hai ye samajh hi nahi paayi ki main kya keh raha tha.)"
    show ep2 fri_sexy_simon_sheshot with d
    simon "(Ye mujhpe itna gussa karti hai ki maine kabhi dhyan hi nahi diya ye kitni hot hai.)"
    show ep2 fri_sexy_simon_dangerous with d
    simon "(Iske itna paas rehna kaafi dangerous ho sakta hai...)"
    show ep2 fri_sexy_simon_sweetperson with d
    simon "(Main jaanta hu ki is tough girl wale roop ke peeche ek sweet aur affectionate ladki chhupi hai.)"
    simon "(Jab ye chahe toh kaafi achhi ban sakti hai.)"
    simon "(Wo waqt bhi yaad hai jab isne mujhe 1 cup coffee pilai thi.)"
    show ep2 fri_sexy_simon_benice with d
    simon "(Sahi hai. Jab iska mood ho toh ye bhi achhi ban sakti hai.)"
    play music dont_mess_with_me volume 0.15
    show ep2 fri_sexy_simon_forgiving with None
    simon "(Iska face hamesha gusse wala rehta hai, par ye forgive bhi kar sakti hai.)"
    simon "(Hai na?)"
    show ep2 fri_sexy_sue_whatthefuck with d
    sue "YEH TUMNE KYA KIYA?!"
    show ep2 fri_sexy_simon_forgiving with d
    simon "Ruko, bas-"
    show ep2 fri_sexy_simon_forgiving2 with d
    sue "Bas kya?"
    sue "Mera haath wahan kisne rakha tha?"
    sue "Main so rahi thi aur tum mera fayda uthane ki koshish kar rahe the, pervert?"
    show ep2 fri_sexy_sue_sodark with medium_dissolve
    sue "Aur yahan itna andhera kyun hai?"
    show ep2 fri_sexy_simon_awoman with d
    simon "Ruko, kya?!"
    simon "Main bhi so raha tha."
    simon "Tumne neend mein mera lund apne haath mein pakda hua tha, aur mujhe hard kar rahi thi."
    simon "Aur fir bhi ye meri galti hai?"
    show ep2 fri_sexy_sue_blameme with d
    simon "Aur light bhi abhi gayi hai!"
    simon "Iska ilzaam bhi mujh par lagaogi kya?"
    show ep2 fri_sexy_sue_ididnt with d
    sue "Maine nahi pakda tha tumhara-"
    show ep2 fri_sexy_sue_theresmore with d
    simon "Aur suno...!"
    simon "Maine Susan ke ghar par tumhare liye apni jaan risk mein dali thi."
    simon "Itna attitude dikhane ke baad bhi main tumhare sath hamesha achha raha hu."
    show ep2 fri_sexy_simon_becauseyou with d
    simon "Aur tum mujhse ek thank you bhi nahi bol sakti!"
    simon "Tum bas mujhe pareshan karti ho, chillati ho, aur ulte-seedhe naam bulati ho. Kis liye?!"
    show ep2 fri_sexy_sue_finally with d:
        yalign 0.0
    sue "Finally..."
    show ep2 fri_sexy_sue_realized with d
    sue "Mujhe abhi ek baat samajh aayi hai..."
    show ep2 fri_sexy_sue_realized:
        yalign 0.0
        ease 6.0 yalign 1.0
    sue "...Jab zaroorat ho toh tum mard ki tarah baat karna jaante ho."
    sue "Mujhe lagta hai iske liye tumhe koi reward toh milna chahiye..."
    show ep2 fri_sexy_sue_rewarding with medium_dissolve
    sue "Shayad main tumhare liye kuch chota-mota kar sakti hu..."
    menu:
        "I want to see where this goes"(True):
            $ ep2_sue_stop = False
            $ player_choice("ep2_sue_stop:false")
            show ep2 fri_sexy_sue_rules with d
            sue "Lekin pehle, kuch rules clear kar lete hain..."
            show ep2 fri_sexy_simon_whatrules with d
            simon "(Rules?)"
            play sound body_thud volume 0.7
            show ep2 fri_sexy_simon_agh with hpunch
            simon "Agh!"
            show ep2 fri_sexy_sue_prettysimple2 with medium_dissolve
            sue "Main isko aasan rakhti hu..."
            show ep2 fri_sexy_sue_prettysimple with d
            sue "...Tumhe bas do rules follow karne hain."
            show ep2 fri_sexy_sue_ruleone with d
            sue "Tum dekh sakte ho..."
            show ep2 fri_sexy_sue_canttouch with d
            sue "...Lekin touch nahi kar sakte!"
            show ep2 fri_sexy_simon_stripclub with d
            simon "Ye rule toh strip clubs mein hota hai."
            show ep2 fri_sexy_simon_silence with d
            sue "Hota hai."
            show ep2 fri_sexy_sue_ruletwo with d
            sue "Lekin yahin par doosra rule aata hai."
            show ep2 fri_sexy_sue_ruletwo2 with d
            simon "Doosra rule kya hai...?"
            show ep2 fri_sexy_sue_icantouchyou with d
            sue "Main jitna chahun utna touch kar sakti hu."
            show ep2 fri_sexy_sue_generous with medium_dissolve
            sue "Aur jab mood bane, toh main kaafi dildaar ho sakti hu."
            simon "(Iske boobs kitne bade hain!)"
            simon "(Phir bhi, touch karne mein kitne firm hain.)"
            sue "Hmmm... Mujhe abhi se neeche kuch badhta hua feel ho raha hai."
            show ep2 fri_sexy_sue_rubass with d
            sue "Kya tumhe achha lagta hai jab main apni gaand tumhare lund par ghisti hu, [name]?"
            simon "Bahut zyada!"
            show ep2 fri_sexy_sue_howmuch with d
            sue "Aur kitna zyada...?"
            simon "Mujhe ye sach mein bohot pasand hai!"
            simon "Lekin agar beech mein itne saare kapde nahi hote, toh ye aur bhi zyada mazedaar hota."
            show ep2 fri_sexy_sue_manyideas with d
            sue "Aaj toh tumhare paas kuch zyada hi ideas aa rahe hain...?"
            show ep2 fri_sexy_sue_gettinghot with medium_dissolve
            sue "Par main maanti hu, yahan garmi kaafi badh rahi hai..."
            show ep2 fri_sexy_sue_littleshow with d
            sue "Shayad main thank you bolne ke liye thoda sa show dikha sakti hu."
            show ep2 fri_sexy_sue_littleshow2 with d
            simon "Wow... Achanak se tumhari help karna mujhe poora worth it lag raha hai."
            show ep2 fri_sexy_sue_likeit with d
            sue "Jo tum dekh rahe ho, kya woh tumhe pasand aa raha hai?"
            show ep2 fri_sexy_simon_doi with d
            simon "(Aisa kabhi nahi laga kya?)"
            simon "(Jab se tumhe pehli baar dekha tha, tab se main isi ka wait kar raha tha!)"
            show ep2 fri_sexy_simon_canti with d
            simon "Kya main thoda sa touch nahi kar sakta?"
            show ep2 fri_sexy_sue_canttalk with d
            sue "Aur koi baat nahi."
            show ep2 fri_sexy_sue_enjoytheshow with d
            sue "Bas show enjoy karo."
            sue "(Main samajh sakti hu ki ye poori tarah enjoy kar raha hai.)"
            show ep2 fri_sexy_simon_teasingme with d
            simon "Kya tum mujhe bas tease hi karti rahogi?"
            sue "Aaram se... Itni jaldi kya hai?"
            show ep2 fri_sexy_sue_alotmore with d
            sue "Abhi toh bahut kuch aana baaki hai."
            show ep2 fri_sexy_simon_betterthings with d
            simon "Tumhara matlab...?"
            show ep2 fri_sexy_sue_whatyoulike with d
            sue "Shayad tumhe yehi sab pasand hai?"
            show ep2 fri_sexy_simon_manytastes with d
            simon "Meri pasand kaafi alag-alag cheezon mein hai."
            show ep2 fri_sexy_sue_manytalents with d
            sue "Aur mere paas bhi kaafi saare talents hain."
            show ep2 fri_sexy_sue_letssee with d
            sue "Chalo dekhte hain tumne yahan neeche kya chhipa rakha hai."
            simon "Mujhe tumhara style pasand aaya."
            show ep2 fri_sexy_sue_damn2 with d
            stop music fadeout 6
            sue "DAMN!"
            sue "Ye toh jitna socha tha, usse kaafi bada hai!"
            show ep2 fri_sexy_sue_damn with d
            simon "Kya ye tumhe pasand aaya?"
            play music body_on_fire fadein 0.5 volume 0.15
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_simon_gottalent_var1_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_simon_gottalent_var1_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_simon_gottalent with medium_dissolve
            sue "(Kya mujhe pasand aaya...?)"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_simon_gottalent_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_simon_gottalent_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_simon_gottalent_var1 with d
            sue "(Ekdum perfect hai!)"
            pause
            stop foley
            stop voicefx
            show ep2 fri_sexy_simon_takeyes with medium_dissolve
            simon "Main isko haan hi samjhunga."
            sue "(Iska lund kitna garam hai!)"
            sue "(Ab toh mujhe bilkul thand nahi lag sakti.)"
            sue "(Yeh toh taste mein bhi achha hai!)"
            show ep2 fri_sexy_simon_gottalent with d
            simon "Ahhhh... Tumhara isme kafi haath hai, matlab expert ho."
            simon "(Ab tak ka sabse best blowjob mila hai mujhe!)"
            simon "(Aur ye toh bas shuruwat hai...)"
            show ep2 fri_sexy_simon_halfin with d
            sue "(Main yakeen nahi kar paa rahi ki ye sirf aadha andar gaya hai!)"
            simon "(Kya ye poora apne andar le paayegi?)"
            show ep2 fri_sexy_simon_almostthere with d
            sue "(Bas abhi paas hi hain!)"
            show ep2 fri_sexy_simon_shedidit with d
            simon "(Isne kar dikhaya!)"
            sue "(Maine kar diya!)"
            show ep2 fri_sexy_sue_argh with d
            sue "Aah!"
            simon "Wow, wo amazing tha."
            show ep2 fri_sexy_sue_icantake with d
            sue "Dekhte hain main ise kitna andar tak le sakti hu."
            show ep2 fri_sexy_sue_sucks with d
            simon "Ahhhh..."
            show ep2 fri_sexy_sue_yourhelp with d
            sue "Agle part ke liye mujhe tumhari help chahiye hogi."
            sue "Toh ab main tumhe mujhe touch karne doongii."
            show ep2 fri_sexy_simon_finally with d
            simon "Finally!"
            show ep2 fri_sexy_sue_onehand with d
            sue "Nahi!"
            sue "Sirf ek haath."
            show ep2 fri_sexy_sue_here with medium_dissolve
            sue "Yahan."
            simon "Oh, mujhe lagta hai main samajh gaya."
            show ep2 fri_sexy_simon_startslow with d
            simon "Aaram se shuru karte hain..."
            show ep2 fri_sexy_simon_thatsit with d
            simon "Bilkul waise hi..."
            show ep2 fri_sexy_simon_startslow with d
            simon "...Aur phir andar..."
            show ep2 fri_sexy_simon_thatsit with d
            simon "...Tum ready ho?"
            sue "Mmph."
            simon "Chalo ye karte hain."
            show ep2 fri_sexy_simon_youcantake with d
            simon "(Dekhte hain ye tumhe kitna andar tak le ja sakti hai.)"
            show ep2 fri_sexy_simon_herself2 with d
            simon "AAHHHH..."
            simon "(Isne ye sab khud kiya!)"
            show ep2 fri_sexy_simon_herself with d
            simon "(Yeh mazak nahi kar rahi thi jab isne kaha tha ki ye multi-talented hai!)"
            show ep2 fri_sexy_sue_thisbig with d
            sue "Aah!"
            sue "Itne bade lund ke sath thoda tough hota hai, par mujhe challenge pasand hai."
            show ep2 fri_sexy_simon_testlimits with medium_dissolve
            simon "Maine socha tha abhi aur bhi bohot kuch aane wala hai."
            show ep2 fri_sexy_sue_iwill with d
            sue "Aur aane bhi wala hai."
            sue "Warm-up khatam. Ab asli game shuru karte hain."
            show ep2 fri_sexy_sue_dontdisappoint with d
            sue "Mujhe ummeed hai ki tum disappoint nahi karoge."
            show ep2 fri_sexy_sue_seriousgame with d
            sue "Kyunki ab hum koi game nahi khel rahe. Mamla serious ho gaya hai."
            simon "(Agar ye sach mein abhi shuru hi kar rahi hai toh main toh gaya...)"
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_simon_soflexible_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_simon_soflexible_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_simon_soflexible with medium_dissolve
            simon "Damn! Mujhe pata nahi tha tum itni athletic ho!"
            sue "Maine kaha tha na ki ab serious ho rahe hain."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_simon_soflexible_var2_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_simon_soflexible_var2_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_simon_soflexible_var2 with d
            simon "(Holy fucking shit!)"
            simon "(Kya ye sach mein mera lund abhi bhi aise muh mein le sakti hai?!)"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_simon_soflexible_var3_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_simon_soflexible_var3_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_simon_soflexible_var3 with d
            simon "(Mujhe lagta hai isko aam taur par 69 kehte hain!)"
            pause
            stop foley
            stop voicefx
            show ep2 fri_sexy_simon_thatcase with d
            simon "(Well, agar aisi baat hai toh...)"
            show ep2 fri_sexy_simon_goingforit with d
            simon "Main andar ja raha hu."
            show ep2 fri_sexy_sue_youcant with d
            sue "Hey. Maine mana kiya tha touch karne ko -"
            show ep2 fri_sexy_sue_ahh with d
            sue "Aaaannggg..."
            sue "Fuck..."
            sue "...Main us rule ka ek exception banane ja rahi hu."
            sue "Aaaaahhhnnggg..."
            show ep2 fri_sexy_sue_seduced with d
            simon "Fuck! Tumhara taste bahut sexy hai..."
            sue "(Ahhh... [name], agar mujhe pata hota ki tum isme itne ache ho, toh main tumhe bohot pehle hi seduce kar leti!)"
            show ep2 fri_sexy_sue_thatsit with d
            sue "Ahhhhh... Bas wahin par!"
            show ep2 fri_sexy_sue_anidea with d
            sue "(Isse mujhe ek idea aaya hai...)"
            show ep2 fri_sexy_simon_fucksue with d
            simon "Oh, fuck..."
            simon "Sue..."
            sue "Shart laga lo ki tumne yeh expect nahi kiya hoga."
            simon "Sach mein ek surprise tha."
            show ep2 fri_sexy_simon_welcomeone with d
            simon "Par ekdum shandar tha."
            show ep2 fri_sexy_sue_fuckmytits with d
            sue "Kas kar pakdo, aur main tumhe ek aisa mast maza dungi jo tum kabhi nahi bhuloge, [name]!"
            simon "Fuck, Sue, tum mujhe paagal kar rahi ho!"
            show ep2 fri_sexy_sue_driveyoucrazy with d
            sue "Oh, aisi baat hai kya?"
            sue "Kya main tumhe paagal kar rahi hu?"
            sue "Main chahti hu ki tum mere liye bilkul paagal ho jao."
            sue "Main chahti hu ki tum mere control mein raho."
            $ ep2_sue_sex = True
            $ points_sue += 1
            menu:
                "Aaram se, Sue.":
                    $ ep2_sue_takeiteasy= True
                    $ player_choice("ep2_sue_takeiteasy:true")
                    show ep2 fri_sexy_a_simon_notmything with d
                    simon "Yeh mera koi khas fetish nahi hai, par main saare options khule rakh raha hu."
                    show ep2 fri_sexy_a_sue_lasttalent with d
                    sue "Mujhe lagta hai ab waqt aa gaya hai ki main tumhe apna final talent dikhau."
                    show ep2 fri_sexy_a_simon_impressed with d
                    simon "Mujhe lagta hai tum isse bhi mujhe impress kar dogi."
                    show ep2 fri_sexy_a_sue_pre with d
                    sue "Ahhhh!"
                    show ep2 fri_sexy_a_sue_sits with d
                    sue "Aao na. Apna yeh bada sa lund mere andar daalo!"
                    show ep2 fri_sexy_a_simon_expecting with d
                    simon "(Oh, damn. Yeh toh meri ummeed se kahin zyada mast feel ho raha hai!)"
                    show ep2 fri_sexy_a_sue_impressedyet with d
                    sue "Abhi bhi impress nahi hue kya?"
                    simon "(Impress? Tum toh poori jaan laga rahi ho, Sue!)"
                    show ep2 fri_sexy_a_simon_lastlong with d
                    simon "(Agar ye aise hi karti rahi, toh main zyada der tik nahi paunga.)"
                    show ep2 fri_sexy_a_sue_matter with d
                    sue "Kya hua? Tumhe zyada lag raha hai kya?"
                    show ep2 fri_sexy_a_simon_somethingelse with d
                    simon "Main toh kuch aur try karne ka soch raha tha."
                    show ep2 fri_sexy_a_sue_newideas with medium_dissolve
                    sue "Main naye ideas ke liye ready hu."
                    simon "Lagta hai tumne mere dil ki baat padh li."
                    show ep2 fri_sexy_a_sue_youreyes with d
                    sue "Tumhari ankhon mein saaf dikh raha hai."
                    $ ep2_sue_dominated = False
                    $ points_sue += 1
                "How about you in the palm of my hand?"(True):
                    $ ep2_sue_takeiteasy= False
                    $ player_choice("ep2_sue_takeiteasy:false")
                    show ep2 fri_sexy_b_sue_oh with None
                    sue "Oh..."
                    simon "Main control apne haath mein rakhna chahta hu."
                    sue "Toh phir tum kya chahte ho ki main kya karu?"
                    show ep2 fri_sexy_b_simon_nothing with medium_dissolve
                    simon "Tumhe kuch nahi karna."
                    simon "Ab rules set karne ki baari meri hai."
                    sue "(Ahhh... Main yahi toh chahti thi.)"
                    show ep2 fri_sexy_b_simon_icantouch with d
                    simon "Aur ab main jahan chaahu wahan touch kar sakta hu."
                    sue "Oh, fuck... Mujhe use karo, [name]!"
                    show ep2 fri_sexy_b_sue_illserve with d
                    sue "Main puri tarah tumhari hu."
                    show ep2 fri_sexy_b_simon_onetalent with d
                    simon "Tumhara ek aur talent explore karna baaki hai."
                    show ep2 fri_sexy_a_sue_youreyes with d
                    sue "Tum ye dekhna chahte ho na ki main apna ye lund meri pussy mein waise hi fit kar sakti hu jaise muh mein kiya tha, huh?"
                    $ ep2_sue_dominated = True
                    $ points_sue += 2
            show ep2 fri_sexy_c_sue_tight with d
            sue "Aaaahhh!"
            simon "(Ye kitni tight hai!)"
            simon "(Aur ye pehle se hi poori tarah geeli hai.)"
            show ep2 fri_sexy_c_sue_takemore with d
            sue "Is position mein tum mujhe aur andar tak feel ho rahe ho."
            sue "Isko pura andar daal do!"
            simon "Ye kaisa lag raha hai...?"
            show ep2 fri_sexy_c_simon_allin with d
            sue "Aaaahhhhh..."
            sue "Ye ekdum perfect hai..."
            show ep2 fri_sexy_c_simon_likethis with d
            simon "Tumhe aise maza aa raha hai?"
            sue "Mmmph... Bahut maza aa raha hai!"
            sue "Mujhe chod do, [name]!"
            sue "Haan... Apne is mote lund se meri geeli pussy mein bhardo, [name]..."
            show ep2 fri_sexy_c_sue_makemecum with d
            sue "Mujhe orgasm tak pahuncha do, [name]!"
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_c_simon_metoo_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_c_simon_metoo_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_c_simon_metoo with medium_dissolve
            sue "Aur zor se! Aur zor se!"
            sue "Holy shit!"
            simon "Oh... Fuck..."
            simon "Agar tum aise hi baat karti rahogi, toh tum mera bhi nikalwa dogi."
            sue "Kardo phir!"
            sue "Mere andar cum karo!"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep2_anim_fri_sexy_c_sue_cuminside_voicefx fadein 0.5 fadeout 0.5
                play foley ep2_anim_fri_sexy_c_sue_cuminside_foley fadein 0.5 fadeout 0.5
            show ep2 anim_fri_sexy_c_sue_cuminside with medium_dissolve
            sue "Apne cum se mere andar poora paint kar do!"
            sue "Main bas..."
            pause
            stop foley
            stop voicefx
            show ep2 fri_sexy_c_sue_ah with hpunch
            pause 0.5
            show ep2 fri_sexy_c_sue_ah with hpunch
            pause 0.5
            show ep2 fri_sexy_c_sue_ah with hpunch
            pause 0.5
            sue "Aaaaaahhhh..."
            show ep2 fri_sexy_c_sue_milk with d
            sue "Mmmmm... Tumhara ye maal meri pussy se tapak raha hai."
            $ renpy.end_replay()
            stop music fadeout 10
            show ep2 fri_sexy_c_sue_impressed with medium_dissolve
            sue "Main impress hu..."
            show ep2 fri_sexy_c_simon_emotions with fast_fade
            simon "(Wow!... Sue sach mein jaanti hai ki romance mein aag kaise lagani hai...)"
            show ep2 fri_sexy_c_simon_sue with fast_fade
            simon "(Kya ab hamare beech kuch badlega?)"
            simon "(Pata nahi...)"
            show ep2 fri_sexy_c_sue_fuckface with d
            sue "Sun, chutiye!"
            sue "Main tumse baat kar rahi hu!"
            show ep2 fri_sexy_c_simon_nothing with d
            simon "(Nahi. Mujhe nahi lagta kuch badalne wala hai.)"
            show ep2 fri_sexy_c_sue_late with d
            sue "Bahut raat ho rahi hai."
            sue "Wese time kya hua hai?"
            jump ep2_09_ending
        "Use rukne ke liye kaho" if not _in_replay:
            $ ep2_sue_stop = True
            $ player_choice("ep2_sue_stop:true")
            stop music fadeout 4
            show ep2 fri_sexy_simon_stop with d
            simon "Ruko."
            simon "Agar tum sach mein mere kiye ka badla lena chahti ho, toh ab tumhari baari hai thodi research karne ki."
            play music in_bloom volume 0.20
            show ep2 fri_sexy_sue_nobody with d
            sue "Mujhe is tarah se koi na nahi bolta."
            sue "Par theek hai, main bhi saath dungi."
            sue "Mujhe exact kya research karni hai?"
            show ep2 fri_sexy_simon_myfather with d
            simon "Tum meri help kar sakti ho mere dad ke baare mein aur pata lagane mein."
            simon "Woh aur Susan ek dusre ko jante the."
            simon "Shayad tum usse kuch pata laga sakti ho."
            show ep2 fri_sexy_sue_youask with d
            sue "Tum khud usse kyun nahi puchhte?"
            show ep2 fri_sexy_simon_explaining with d
            simon "Tumne dekha hi tha, jab maine usse us photo ke baare mein pucha toh uska kya reaction tha."
            simon "Aur waise bhi, tum ache se janti ho ki tumhari mausi mere samne itni khul kar baat nahi karti."
            simon "Par shayad woh tumhe kuch bata sake."
            show ep2 fri_sexy_sue_talks with d
            sue "Tum kya chahte ho ki main kya pata lagaun?"
            show ep2 fri_sexy_simon_myfather with d
            simon "Jab main bohot chhota tha tab mere dad gayab ho gaye the."
            simon "Unka aur Susan ka kuch alag hi connection tha."
            simon "Main yehi janna chahta hu ki usme kya kya tha."
            show ep2 fri_sexy_sue_surprised with d
            sue "Tumhe kya lagta hai, dad aur Susan... kya matlab, unka kuch...?"
            show ep2 fri_sexy_simon_no with d
            simon "Nahi! Woh sirf ek business deal thi!"
            simon "Bas utna hi!"
            show ep2 fri_sexy_simon_myfather with d
            simon "Toh bolo, tum meri help karogi ya nahi?"
            show ep2 fri_sexy_sue_thinking with d
            sue "Auntie ka agle hafte ek investor event hai."
            sue "Usse mujhe unse business ke baare mein baat karne ka reason mil jayega."
            show ep2 fri_sexy_sue_talks with d
            sue "Shayad woh mujhe purane business partners ke baare mein kuch bata sake."
            show ep2 fri_sexy_simon_myfather with d
            simon "Plan bura nahi lag raha."
            show ep2 fri_sexy_sue_talks with d
            sue "Par main yehi ummeed karti hu ki iska matlab tum mujhe bhi bataoge jo tumhe pata chalega."
            show ep2 fri_sexy_sue_nope with d
            simon "Nahi!"
            simon "Ye maine abhi tak jo bhi kiya hai, uske badle mein hai."
            simon "Aage kya karna hai, uske baare mein hum baad mein baat karenge."
            show ep2 fri_sexy_sue_surprised with d
            sue "(Wow... ye toh sach mein poori tarah charge le raha hai.)"
            sue "(Kaun soch sakta tha ki ye aisa bhi kar sakta hai?)"
            show ep2 fri_sexy_sue_talks with d
            sue "Done."
            stop music fadeout 4
            show ep2 fri_sexy_sue_notsleepy with d
            sue "Waise, ab mujhe bilkul neend nahi aa rahi."
            sue "Time kya hua hai?"
            $ ep2_sue_sex = False
            jump ep2_09_ending