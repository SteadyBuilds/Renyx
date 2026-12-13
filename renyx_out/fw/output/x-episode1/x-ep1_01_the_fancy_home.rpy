label ep1_01_the_fancy_home:
    stop music fadeout 3
    scene black with Fade(2,1,1)
    show ep1 mon_fancyhome_pool with longer_dissolve
    $ quick_menu = True
    p "Kya hi behtareen din hai!"
    play music play_with_fire_original
    show ep1 mon_fancyhome_pool_girl with long_dissolve
    p "Duniya ki koi tension hi nahi hai."
    show ep1 mon_fancyhome_simon_girls with long_dissolve
    p "Bas main aur meri girls apne is shandar ghar mein ek pyaari subah enjoy kar rahi hain."
    play sound swimming_1
    show ep1 mon_fancyhome_girls_up with vpunch
    pause 0.5
    play sound_2 girls_laughing volume 0.7
    show ep1 mon_fancyhome_girls_laugh with long_dissolve
    "*Giggles.*"
    p "Yehi toh sapno wali zindagi hai..."
    stop sound fadeout 1
    show ep1 mon_fancyhome_distant with long_dissolve
    p "Haan..."
    p "Par ab uthne ka time ho gaya hai!"
    jump ep1_02_meet_lily