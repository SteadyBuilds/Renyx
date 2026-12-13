label ep1_11_meet_emily:
    show ep1 mon_simonhome_neighbor_alyssamemory with d
    alyssa "Tumhare koi neighbours nahi hain kya?" (what_italic=True)
    show ep1 mon_simonhome_afternoon_gettingready with d
    simon "Lagta hai mujhe pehle wohi try karna chahiye."
    show ep1 mon_simonhome_neighbor_quiet with d
    simon "Dekhte hain..."
    stop music fadeout 4
    simon "Yahan kitni shanti hai."
    show ep1 mon_simonhome_neighbor_light with d
    simon "Neeche ek light on hai."
    show ep1 mon_simonhome_neighbor_door with wipeleft
    menu:
        "Gate pe knock karo":
            play sound knock_knock volume 0.7
            show ep1 mon_simonhome_neighbor_knock with d
            "*Knock knock...*"
        "Take a closer look"(True):
            show ep1 mon_simonhome_neighbor_sound with d
            play music hairdryer volume 0.5
            simon "Andar se kuch aawaz aa rahi hai."
            simon "Shaayad hair dryer hoga?"
            simon "Door pe ek sign bhi hai jispe \"Emily\" likha hai."
            play sound knock_knock
            show ep1 mon_simonhome_neighbor_knock with d
            stop music fadeout 2
            "*Darwaza khatkhataata hai.*"
            simon "Ummm, hello? Emily?"
    n "Aati hu."
    play sound opening_door_1
    play music circle volume 0.1
    show ep1 mon_simonhome_neighbor_emily_hi with d
    n "Hi."
    show ep1 mon_simonhome_neighbor_imsimon with d
    simon "Hi. Main [name] hu. Main tumhara naya neighbor hu."
    show ep1 mon_simonhome_neighbor_emily_noise with d
    n "Sorry. Main kuch zyaada hi shor macha rahi thi kya?"
    show ep1 mon_simonhome_neighbor_emily_noise_s with d
    simon "Nahi, bilkul nahi."
    show ep1 mon_simonhome_neighbor_emily_know with d
    n "Mujhe pata hi nahi tha ki mera koi naya neighbor aaya hai. Sorry."
    show ep1 mon_simonhome_neighbor_emily_noise_s with d
    simon "Koi baat nahi. Main abhi hi shift hua hu."
    simon "Actually main isliye hi aaya tha."
    show ep1 mon_simonhome_neighbor_towel with d
    simon "Main bas nahane hi wala tha..."
    simon "...Lekin tab mujhe yaad aaya ki main towel rakhna bhool gaya!"
    show ep1 mon_simonhome_neighbor_emily_canthelp with d
    n "Oh."
    n "Sorry, par main ismein tumhari koi help nahi kar sakti."
    show ep1 mon_simonhome_neighbor_emily_see with d
    n "Jaise ki tum dekh hi sakte ho..."
    show ep1 mon_simonhome_neighbor_emily_damn with d
    simon "Oh..."
    show ep1 mon_simonhome_neighbor_emily_something with d
    n "Kya tumne towel ki jagah kuch aur use karne ka socha?"
    simon "Well... Nahi."
    show ep1 mon_simonhome_neighbor_emily_improvise with d
    n "Improvise. Adapt. Overcome."
    show ep1 mon_simonhome_neighbor_remember with d
    simon "Main ye baat yaad rakhunga."
    simon "Phir bhi thanks."
    simon "...Aur pareshan karne ke liye sorry."
    show ep1 mon_simonhome_neighbor_emily_np with d
    n "Koi problem nahi hai."
    n "Good luck!"
    show ep1 mon_simonhome_neighbor_emily_door with d
    simon "(Usne darwaza poora band nahi kiya hai.)"
    show ep1 mon_simonhome_neighbor_emily_oh with d
    simon "(Umm...)"
    menu:
        "Peek"(True):
            $ player_choice('ep1_peek_emily:true')
            show ep1 mon_simonhome_neighbor_emily_mirror1 with d
            pause
            show ep1 anim_emily_02_var1 with d
            pause
            show ep1 mon_simonhome_neighbor_emily_mirror2 with d
            pause
            show ep1 mon_simonhome_neighbor_emily_mirror3 with d
            pause
            show ep1 mon_simonhome_neighbor_emily_mirror4 with d
            pause
        "Wahan se niklo":
            $ player_choice('ep1_peek_emily:false')
            pass
    show ep1 mon_simonhome_afternoon_goingout with wipeleft
    stop music fadeout 2
    simon "(Main jaake Lily se milta hu.)"
    simon "(Uska ghar bas yahin gali mein hai.)"
    jump ep1_12_lilyhome