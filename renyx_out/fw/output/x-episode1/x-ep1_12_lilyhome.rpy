label ep1_12_lilyhome:
    show ep1 mon_lilyhome_house with long_fade
    simon "Whoa! Iska ghar toh sach mein bohot bada hai!"
    show ep1 mon_lilyhome_simonthinks with d
    simon "Hopeful hu ki iska husband ghar par na ho."
    simon "Jaisa Lily pehle bol rahi thi, us hisaab se uska mood shayad thik nahi hoga."
    show ep1 mon_lilyhome_lightson with d
    simon "Lights on hain, matlab ye abhi tak jaag rahi hai."
    show ep1 mon_lilyhome_doorbell with d
    play sound intercom_ring
    pause
    play sound phone_receive_unhook
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "Kaun hai?"
    show ep1 mon_lilyhome_intercomm_simon with d
    if chose('callsher_lily'):
        simon "Hey Lily. Main hu, [name]."
    else:
        simon "Hello, Mrs. Alderson. Main hu, [name]."
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "[name]? Sab theek toh hai na?"
    show ep1 mon_lilyhome_intercomm_simon with d
    simon "Main andar aa sakta hu kya?"
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "Tumhe pata bhi hai ki kitna time ho gaya hai?"
    simon "..."
    lily "Khair, tumhe aise thand mein bahar toh nahi chhor sakti."
    play sound gate_open volume 0.8
    show ep1 mon_lilyhome_entrance_opengate with d
    lily "Andar aa jao."
    show ep1 mon_lilyhome_entrance_entering with d
    pause
    play sound opening_door_1 volume 0.8
    show ep1 mon_lilyhome_entrance_lily_opensdoor with fade
    play music stunned_man volume 0.25
    lily "Toh? Tumhare room mein koi problem hai kya?"
    show ep1 mon_lilyhome_entrance_lily_silent with d
    simon "Nahi, aisi koi baat nahi hai. Main bas bhool gaya tha ki mere paas towel nahi hai."
    simon "Aur main soch raha tha ki kya main aapse ek towel udhaar le sakta hu."
    menu:
        "Joke"(True):
            simon "Aapko wapas mil jayega. Aisa thodi hai ki aapko pata nahi main kahan rehta hu."
            $ points_lily += 1
        "Zyada mazaak mat karo":
            pass
    show ep1 mon_lilyhome_ent_simontowel with d
    simon "Main dho kar ise kal subah pakka wapas de dunga."
    show ep1 mon_lilyhome_ent_nope with d
    lily "Main apna koi achha sa towel utha kar aise hi nahi jane de sakti."
    show ep1 mon_lilyhome_entrance_lily_thinks with d
    lily "Par maine Susan se promise kiya tha ki main tumhara dhyan rakhungi, toh..."
    show ep1 mon_lilyhome_entrance_lily_deepbreath with d
    lily "Tum mera bathroom use kar sakte ho."
    show ep1 mon_lilyhome_entrance_lily_borrow with d
    lily "Agar tumhe zaroorat ho toh tum mere husband ke kuch kapde bhi pehn sakte ho, mujhe koi problem nahi hai."
    show ep1 mon_lilyhome_entrance_simonask with d
    if chose('lily_husband'):
        simon "Aapko sach mein koi problem nahi hai na?"
        simon "Main khud ko rok nahi paaya, par thodi der pehle aap unke baare mein baat karte waqt khush nahi lag rahi thin."
        show ep1 mon_lilyhome_entrance_lily_deepbreath with d
        lily "Tension mat lo. Woh ghar par bhi nahi hai."
        simon "Vaise uske liye sorry. Main thoda zyada questions puch leta hu."
        show ep1 mon_lilyhome_entrance_lily_borrow with d
        lily "Koi baat nahi."
        lily "Susan ne pehle hi bol diya tha ki tum aise hi hoge."
        simon "Kya tum dono friends ho?"
        lily "Woh mere husband ke sath kaam karti thi."
        lily "Par chalo baatein bahut ho gayi."
        $ connections_mraldersonsusan = True
        $ player_choice("connections_mraldersonsusan:true")
    else:
        $ player_choice("connections_mraldersonsusan:false")
        simon "Kya unhe isse koi problem nahi hogi?"
        show ep1 mon_lilyhome_entrance_lily_scoffs with d
        lily "Kise padi hai? Woh ghar par nahi hain."
        lily "Mere liye toh tum rakh sakte ho."
        show ep1 mon_lilyhome_entrance_simonask with d
        simon "..."
        show ep1 mon_lilyhome_entrance_lily_wontknow with d
        lily "Zyaada mat socho. Unhe pata bhi nahi chalega."
        if chose('callsher_lily'):
            simon "Thanks. Main yeh baat samajhta hu, Lily."
        else:
            simon "Thanks. Main yeh baat samajhta hu, Mrs. Alderson."
            lily "Lily kaho."
    show ep1 mon_lilyhome_enter with d
    lily "Aao. Bathroom upar hai. Main tumhare liye kuch kapde le kar aati hu."
    show ep1 mon_lilyhome_enter2 with d
    stop music fadeout 4
    lily "Tumhe wahan sab kuch mil jayega."
    lily "Tab tak main apni stretching khatam karti hu."
    jump ep1_12b_lily_bath