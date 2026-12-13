label ep1_28_lily_sink:
    show ep1 wed_simonhome_aft_phone_hello with d
    play sound analog_beep volume 0.5
    simon "Hey, Lily."
    show ep1 wed_lilyhome_phone_simon with d
    lily "[name]."
    lily "Main soch rahi thi ki agar tum zyada busy nahi ho toh thodi der baad aa sakte ho."
    show ep1 wed_lilyhome_phone_silent with d
    simon "Oh, ye sink ke baare mein hai kya?"
    show ep1 wed_lilyhome_phone_sink with d
    play music stunned_man volume 0.35
    lily "Haan... Haan... Wohi sink."
    lily "Toh, tum kya kehte ho?"
    show ep1 wed_lilyhome_phone_silent with d
    simon "Theek hai, main thodi der mein aa jaunga."
    show ep1 wed_lilyhome_phone_time with d
    lily "Bahut zyada late mat karna."
    simon "Theek hai. Phir milte hain."
    show ep1 wed_lilyhome_outside with long_fade
    simon "(Lagta hai iska husband abhi tak wapas nahi aaya hai.)"
    show ep1 wed_lilyhome_simonbuzz with d
    play sound intercom_ring
    "*Ring.*"
    show ep1 wed_lilyhome_buzzer with d
    play sound phone_receive_unhook
    "*Click.*"
    simon "Umm, Lily?"
    lily "Kaun hai?"
    simon "Main hu, [name]."
    lily "Oh, right. Woh sink."
    play sound gate_open
    show ep1 wed_lilyhome_gate_open with d
    lily "Andar aa jao."
    show ep1 wed_lilyhome_lily_atdoor with fade
    lily "Hey."
    menu:
        "Everything all right?"(True):
            show ep1 wed_lilyhome_lily_imfree with d
            lily "Main abhi free hu, ya tum bhool gaye the?"
            lily "Mujhe peene ke liye koi reason nahi chahiye."
        "Din kharaab tha kya?":
            show ep1 wed_lilyhome_lily_something with d
            lily "Kuch waisa hi."
    show ep1 wed_lilyhome_lily_points with d
    lily "Well, kitchen ka rasta toh pata hi hai tumhe."
    simon "Is sink mein exactly problem kya hai?"
    show ep1 wed_lilyhome_lily_sink_clogged with d
    lily "Shayad jam ho gaya hai."
    simon "Okay. Phir toh zyada mushkil nahi hoga theek karna."
    lily "Toh apna kaam shuru karo. Main apna glass refill karke aati hu."
    lily "Tumhare liye bhi thoda daal du kya?"
    menu:
        "Yes, thanks"(True):
            show ep1 wed_lilyhome_simon_sure with d
            simon "Sure."
            show ep1 wed_lilyhome_lily_old with d
            lily "Tumhe drink karne ki age ho chuki hai na?"
            simon "Haan, main 21 ka hu."
            lily "Achha."
            show ep1 wed_lilyhome_lily_morewine with d
            lily "Main abhi wine lekar aati hu."
            $ wine_lily = True
        "No, thank you":
            show ep1 wed_lilyhome_simon_no with d
            simon "Nahi, thank you."
            show ep1 wed_lilyhome_lily_beer with d
            lily "Tumhe beer zyada pasand hai kya?"
            simon "Kuchh waisa hi samajh lo."
            show ep1 wed_lilyhome_lily_beback with d
            lily "Toh fir saari wine mere liye."
            lily "Abhi aayi."
            $ wine_lily = False
    simon "Tab tak main yeh theek kar deta hu."
    show ep1 wed_lilyhome_simon_fixing with d
    pause
    if chose('wine_lily'):
        show ep1 wed_lilyhome_lily_yourwine with wipedown
        lily "Yeh lo tumhara glass."
    else:
        show ep1 wed_lilyhome_lily_back with wipedown
        lily "Main aa gayi."
    show ep1 wed_lilyhome_lily_done with d
    lily "Hua ki nahi?"
    simon "Bas hone wala hai."
    show ep1 wed_lilyhome_lily_difficult with d
    lily "Thoda mushkil lag raha hai."
    show ep1 wed_lilyhome_lily_close with d
    lily "Kya tum pehle bhi ye sab aksar karte the?"
    menu:
        "Check her out for a moment"(True):
            show ep1 wed_lilyhome_lily_checkher with d
            pause
            if chose('wine_lily'):
                show ep1 wed_lilyhome_lily_yourglass with d
                lily "Tumhara glass wahan rakha hai."
            else:
                show ep1 wed_lilyhome_lily_yousure with d
                lily "Pakke se glass nahi chahiye?"
        "Abhi nahi":
            pass
    show ep1 wed_lilyhome_sink_clogged with d
    simon "Humare yahan ka sink bhi aksar jam ho jata tha."
    if chose('wine_lily'):
        menu:
            "Drink wine"(True):
                show ep1 wed_lilyhome_simon_drink with d
                pause
                $ drank_wine = True
            "Abhi rehne do":
                $ drank_wine = False
                pass
    show ep1 wed_lilyhome_simon_done with d
    simon "Lo. Ho gaya."
    show ep1 wed_lilyhome_lily_wait with d
    simon "Bas thoda wait karna padega jab tak -"
    show ep1 wed_lilyhome_lily_cantwait with d
    lily "Isse try karne ka wait nahi ho raha!"
    simon "Ruko! Tumhe nahi karna chaahiye -"
    play sound pipe_burst_sink volume 0.8
    stop music
    show ep1 wed_lilyhome_lily_splash with vpunch
    "*Splash.*"
    stop sound fadeout 1
    show ep1 wed_lilyhome_lily_tits with d
    play music so_good_instrumental volume 0.35
    simon "(Wow... Kitni sexy hain.)"
    show ep1 wed_lilyhome_simon_hard with d
    lily "(Baap re. Yeh toh ekdum se hard ho gaya. Pata nahi kyun -)"
    show ep1 wed_lilyhome_lily_notices with d
    lily "Huh?"
    show ep1 wed_lilyhome_lily_turnaround with d
    lily "Main tumhare liye ek towel la deti hu."
    show ep1 wed_lilyhome_lily_thinking with d
    lily "(Kya yeh sab sirf mere boobs ki wajah se hua?)"
    lily "(Jo bhi ho, mujhe kapde change karne padenge.)"
    stop music fadeout 4
    show ep1 wed_lilyhome_simon_thinking with fade
    simon "(Lagta hai usne mera khada hua lund dekh liya.)"
    simon "(Shayad use bura nahi laga hoga kyunki usne wine pee rakhi hai.)"
    show ep1 wed_lilyhome_simon_takinglong with wipedown
    simon "(Yeh itna time kyun le rahi hai?)"
    show ep1 wed_lilyhome_simon_lily with wipedown
    simon "Lily?"
    simon "(Kuch problem toh nahi ho gayi?)"
    show ep1 wed_lilyhome_lily_answer with fade
    play music confrontation volume 0.30
    lily "Jaldi uthao. Phone pick karo..."
    female_voice_at_phone "Hello?"
    show ep1 wed_lilyhome_lily_who with d
    lily "Kaun hai yeh?"
    play sound phone_call_end
    show ep1 wed_lilyhome_lily_hungup with d
    lily "Us bitch ne mera phone kaat diya."
    lily "Main ise dubara try karti hu."
    show ep1 wed_lilyhome_husband_hi with d
    mr_alderson "Sorry, Lily! Woh meri secretary thi."
    show ep1 wed_lilyhome_lily_phone_angry with d
    lily "(Secretary. Haan zaroor.)"
    mr_alderson "Main abhi bhi office mein hu, kuch kaam nipta raha hu."
    show ep1 wed_lilyhome_lily_phone_talking with d
    lily "Aisa kya?"
    show ep1 wed_lilyhome_lily_phone_angry with d
    mr_alderson "Haan aisa hi hai. Waise, mujhe yahan thoda aur lamba rukna pad sakta hai."
    show ep1 wed_lilyhome_lily_phone_talking with d
    lily "Kitna aur lamba?"
    show ep1 wed_lilyhome_lily_phone_angry with d
    mr_alderson "Kam se kam 1 hafta aur."
    show ep1 wed_lilyhome_lily_phone_think with d
    lily "Theek hai. Par mujhe lagta hai tumhe apne kaam dobara soch lene chaahiye."
    lily "Agle hafte tak, shayad main yahan nahi rahungi."
    show ep1 wed_lilyhome_lily_hangsup with d
    mr_alderson "Lily, ruko. Hum log hamesha -"
    stop music fadeout 2
    show ep1 wed_lilyhome_lily_wine with d
    "Gulp."
    show ep1 wed_lilyhome_lily_simon_spooked with vpunch
    lily "[name]! Tumne toh mujhe dara hi diya!"
    show ep1 wed_lilyhome_simon_sorry with d
    simon "Sorry, main disturb nahi karna chahta tha. Bas baat ye hai ki tumhe thoda time lag raha tha..."
    show ep1 wed_lilyhome_lily_onthephone with d
    lily "Main phone pe thi..."
    show ep1 wed_lilyhome_simon_isee with d
    simon "Accha."
    simon "Waise, main zyada bheega nahi hu, toh towel ki koi zarurat nahi hai."
    show ep1 wed_lilyhome_lily_silly with d
    lily "Pagal mat bano."
    play music rain_heavy fadein 7 volume 0.25
    lily "Agar aise hi ghar jaoge toh sardi lag jayegi."
    show ep1 wed_lilyhome_lily_rain with d
    lily "Upar se, baarish bhi shuru ho rahi hai."
    show ep1 wed_lilyhome_simon_walking with d
    lily "Dekho, tum towel use kar sakte ho, aur..."
    show ep1 wed_lilyhome_lily_hearme with d
    lily "[name]? Meri baat sun rahe ho?"
    show ep1 wed_lilyhome_simon_yeahsorry with d
    simon "Uh? Haan, sorry."
    play sound thunder volume 0.7
    show ep1 wed_lilyhome_thunder with thunder
    pause 1
    show ep1 wed_lilyhome_lily_ohright with d
    lily "Oh... Sahi hai..."
    lily "(Susan ne mujhe iske accident ke baare mein bataya tha.)"
    show ep1 wed_lilyhome_lily_stay with d
    lily "Tumhe pata hai kya? Tum aaj raat yahin kyun nahi ruk jaate?"
    show ep1 wed_lilyhome_simon_really with d
    simon "Kya ye theek rahega?"
    show ep1 wed_lilyhome_lily_stay with d
    lily "Matlab, yahan andar nahi of course. Tum guest room mein ruk sakte ho."
    show ep1 wed_lilyhome_lily_soak with d
    lily "Lekin tum in kapdo mein toh nahi sone wale."
    lily "Agar is haalat mein soye toh saare bedsheets geele kar doge."
    show ep1 wed_lilyhome_lily_clothes with d
    lily "Ye lo. Aisa bhi nahi hai ki mere husband ko abhi inki koi zarurat padne wali hai."
    lily "Tumhe pata hi hai kya karna hai."
    stop music fadeout 2
    jump ep1_28b_lily_sexy