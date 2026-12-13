label ep5_15_lilycall:
    show ep5 lilycall_001 with d
    simon "(Lagta hai thoda walk karne se mera dimag thoda clear ho jayega.)"
    simon "(Main bas aaj thoda relax karna chahta hu. Sara drama kal ke liye chhod do.)"
    play music eternity fadein 6 volume 0.5
    play sound phone_vibrate2 volume 0.1 
    show ep5 lilycall_002 with d
    simon "(Ya fir shayad drama ke paas khud hi chal ke aane ka tarika hota hai.)"
    stop sound
    show ep5 lilycall_003 with d
    simon "Hi, Lily."
    show ep5 lilycall_004 with d
    lily "Hum thodi baat kar sakte hain?" (what_italic=True)
    show ep5 lilycall_003 with d
    simon "Lagta hai karni hi padegi."
    simon "Par tum tension mat lo, main apartment chhod chuka hu."
    show ep5 lilycall_004 with d
    simon "(Use ye batane ki zaroorat nahi hai ki mere paas jaane ke liye koi jagah nahi hai.)"
    lily "Tum yahan aa sakte ho kya?" (what_italic=True)
    show ep5 lilycall_005 with d
    simon "Kya ye ek accha idea hoga?"
    show ep5 lilycall_006 with d
    lily "Tension mat lo." (what_italic=True)
    lily "Woh yahan nahi hai." (what_italic=True)
    show ep5 lilycall_007 with d
    lily "Sam ek gunda hai." (what_italic=True)
    lily "Woh bas bolta hai, kuch karta nahi hai." (what_italic=True)
    if choice_made("ep4_lunch2_i_fucked_your_wife"):
        show ep5 lilycall_008 with d
        simon "Par aapka kya?"
        simon "Kya aap sach mein mujhe dekhna chahti hain?"
        show ep5 lilycall_007 with d
        lily "Mujhe nahi pata." (what_italic=True)
        lily "Par hume baat karni zaroori hai." (what_italic=True)
        lily "Main yahin tumhara wait karungi." (what_italic=True)
        play sound phone_call_end volume 0.4 
        show ep5 lilycall_009 with d
        simon "(Shit.)"
    else:
        show ep5 lilycall_007 with d
        lily "Main yahin tumhara wait karungi." (what_italic=True)
        play sound phone_call_end 
        show ep5 lilycall_010 with d
        simon "(Maine uske andar ka asli roop acche se dekha hai, Lily.)"
    $ debug_other_paths()
    jump ep5_16_lilyhome