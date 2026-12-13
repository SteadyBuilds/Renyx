label ep1_23_roadtrip_sue:
    show ep1 wed_simonhome_sue_princess with long_fade
    sue "Finally make it down, princess?"
    simon "My god, it's so early!"
    sue "Get in."
    show ep1 wed_simonhome_sue_coffee with d
    sue "Here. I went ahead and got you a coffee."
    menu:
        "Thanks"(True):
            simon "Thanks, Sue."
            sue "Don't worry about it."
            $ points_sue += 1
        "Say nothing":
            pass
    sue "... Just don't spill it."
    play sound car_start volume 0.2
    show ep1 wed_suecar_sue_so with wiperight
    play music reckless volume 0.15
    sue "So..."
    sue "Auntie and your mother are friends, right?"
    show ep1 wed_suecar_simon_mom with d
    simon "Yeah, I just don't know how they met."
    simon "My mother didn't say much, but they must be on friendly enough terms for your aunt to give me a job."
    show ep1 wed_suecar_sue_susan with d
    sue "Nobody knows much about Auntie Susan."
    show ep1 wed_suecar_simon_speaks with d
    simon "Not even you?"
    show ep1 wed_suecar_sue_speaks with d
    sue "Not even me, and it drives me crazy."
    show ep1 wed_suecar_simon_speaks with d
    simon "I thought the two of you were close."
    show ep1 wed_suecar_sue_speaks with d
    sue "We are."
    sue "... I guess."
    show ep1 wed_suecar_simon_what with d
    simon "What is it you want to know then?"
    show ep1 wed_suecar_sue_herdeal with d
    sue "I want to know what her deal is."
    sue "She's hiding something. I can tell."
    show ep1 wed_suecar_simon_speaks with d
    simon "Can't you just ask her?"
    show ep1 wed_suecar_sue_freak with d
    sue "And say what? Hey, auntie, I think you're a freak. What are you hiding?"
    show ep1 wed_suecar_simon_alternative with d
    simon "Okay. So is there an alternative?"
    sue "Auntie isn't exactly an open book."
    show ep1 wed_suecar_sue_driving with d
    menu:
        "Tell her about the magazine"(True):
            show ep1 wed_suecar_simon_speaks with d
            simon "I saw her on the cover of a business magazine."
            show ep1 wed_suecar_sue_speaks with d
            sue "Auntie Susan?"
            show ep1 wed_suecar_simon_speaks with d
            simon "Yeah. It was an old magazine I found at the library on campus."
            show ep1 wed_suecar_sue_speaks with d
            sue "And what did it say about her?"
            show ep1 wed_suecar_simon_speaks with d
            simon "To be honest, not much."
            simon "But my friend said the magazine was a big deal among the rich and powerful in this town."
            $ ep1_told_sue_magazine = True
            $ player_choice("ep1_told_sue_magazine:true")
            $ points_sue += 1
        "Don't tell her":
            $ player_choice("ep1_told_sue_magazine:false")
    show ep1 wed_suecar_sue_speaks with d
    sue "All I know is that she built her business from the ground up."
    sue "All by herself."
    show ep1 wed_suecar_simon_speaks with d
    stop music fadeout 2
    simon "Is she on your father's side or your mother's?"
    show ep1 wed_suecar_sue_speaks with d
    sue "Neither."
    play music iguana_americana fadein 2 volume 0.2
    sue "She married my father's brother, Uncle Charlie."
    sue "He passed away a year ago."
    sue "It was a car crash."
    show ep1 wed_suecar_sue_sad with d
    sue "We were real close."
    sue "I used to hang out at their place a lot when I was younger."
    show ep1 wed_suecar_sue_sad2 with d
    sue "I guess that's why she still keeps me around."
    show ep1 wed_suecar_sue_sad3 with d
    sue "We both remind each other of him."
    show ep1 wed_suecar_simon_looksatsue with d
    simon "(Whoa. She seems like a totally different person all of a sudden!)"
    show ep1 wed_suecar_sue_sentimental with d
    sue "What are you looking at?!"
    sue "I just told you what you wanted to know. Don't get all sentimental on me."
    show ep1 wed_suecar_sue_reason with d
    sue "Also, I'm telling you all this for a reason."
    simon "Oh. Why's that?"
    show ep1 wed_suecar_sue_keepaneye with d
    sue "I want you to keep an eye on her."
    simon "And look for what exactly?"
    show ep1 wed_suecar_sue_strange with d
    sue "I don't know. Anything strange."
    show ep1 wed_suecar_sue_keepaneye with d
    sue "Just don't do anything dumb."
    stop music fadeout 2
    sue "If she finds out, you're a dead man."
    jump ep1_24_bhfr