label ep1_11_meet_emily:
    show ep1 mon_simonhome_neighbor_alyssamemory with d
    alyssa "Don't you have any neighbors?" (what_italic=True)
    show ep1 mon_simonhome_afternoon_gettingready with d
    simon "I guess I could try that first."
    show ep1 mon_simonhome_neighbor_quiet with d
    simon "Let's see..."
    stop music fadeout 4
    simon "It's so quiet here."
    show ep1 mon_simonhome_neighbor_light with d
    simon "There's a light on downstairs."
    show ep1 mon_simonhome_neighbor_door with wipeleft
    menu:
        "Knock on the door":
            play sound knock_knock volume 0.7
            show ep1 mon_simonhome_neighbor_knock with d
            "*Knocks on the door.*"
        "Take a closer look"(True):
            show ep1 mon_simonhome_neighbor_sound with d
            play music hairdryer volume 0.5
            simon "There's a sound coming from in there."
            simon "Maybe a hairdryer?"
            simon "There's also a sign on the door that says \"Emily.\""
            play sound knock_knock
            show ep1 mon_simonhome_neighbor_knock with d
            stop music fadeout 2
            "*Knocks on the door.*"
            simon "Ummm, hello? Emily?"
    n "Coming."
    play sound opening_door_1
    play music circle volume 0.1
    show ep1 mon_simonhome_neighbor_emily_hi with d
    n "Hi there."
    show ep1 mon_simonhome_neighbor_imsimon with d
    simon "Hi. I'm [name]. I'm your new neighbor."
    show ep1 mon_simonhome_neighbor_emily_noise with d
    n "Sorry. Was I making too much noise?"
    show ep1 mon_simonhome_neighbor_emily_noise_s with d
    simon "No, not at all."
    show ep1 mon_simonhome_neighbor_emily_know with d
    n "I didn't even know I had a new neighbor. Sorry."
    show ep1 mon_simonhome_neighbor_emily_noise_s with d
    simon "It's totally fine. I just moved in."
    simon "That's actually why I dropped by."
    show ep1 mon_simonhome_neighbor_towel with d
    simon "I was just about to take a shower..."
    simon "... But then I realized I forgot to pack a towel!"
    show ep1 mon_simonhome_neighbor_emily_canthelp with d
    n "Oh."
    n "Sorry, but I can't really help you with that."
    show ep1 mon_simonhome_neighbor_emily_see with d
    n "As you can see..."
    show ep1 mon_simonhome_neighbor_emily_damn with d
    simon "Oh..."
    show ep1 mon_simonhome_neighbor_emily_something with d
    n "Have you tried using something else as a towel?"
    simon "Well... No."
    show ep1 mon_simonhome_neighbor_emily_improvise with d
    n "Improvise. Adapt. Overcome."
    show ep1 mon_simonhome_neighbor_remember with d
    simon "I'll keep those words in mind."
    simon "Thanks anyway."
    simon "... And sorry for disturbing you."
    show ep1 mon_simonhome_neighbor_emily_np with d
    n "Not a problem."
    n "Good luck!"
    show ep1 mon_simonhome_neighbor_emily_door with d
    simon "(She didn't close the door all the way.)"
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
        "Leave":
            $ player_choice('ep1_peek_emily:false')
            pass
    show ep1 mon_simonhome_afternoon_goingout with wipeleft
    stop music fadeout 2
    simon "(I'll just go see Lily.)"
    simon "(Her house is right down the street.)"
    jump ep1_12_lilyhome