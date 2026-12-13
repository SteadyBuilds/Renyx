label ep1_01_the_fancy_home:
    stop music fadeout 3
    scene black with Fade(2,1,1)
    show ep1 mon_fancyhome_pool with longer_dissolve
    $ quick_menu = True
    p "What a beautiful day!"
    play music play_with_fire_original
    show ep1 mon_fancyhome_pool_girl with long_dissolve
    p "Not a single care in the world."
    show ep1 mon_fancyhome_simon_girls with long_dissolve
    p "Just me and my girls sharing a delightful morning at my mansion."
    play sound swimming_1
    show ep1 mon_fancyhome_girls_up with vpunch
    pause 0.5
    play sound_2 girls_laughing volume 0.7
    show ep1 mon_fancyhome_girls_laugh with long_dissolve
    "*Giggles.*"
    p "This is the dream life..."
    stop sound fadeout 1
    show ep1 mon_fancyhome_distant with long_dissolve
    p "Yep..."
    p "But now it's time to wake up!"
    jump ep1_02_meet_lily