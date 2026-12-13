label ep1_10_home_afterstore:
    show ep1 mon_simonhome_afternoon with long_fade
    simon "(What a day!)"
    show ep1 mon_simonhome_afternoon_thinking with fade
    play music calm volume 0.5
    simon "(It was nice meeting Julia at the arcade.)"
    show ep1 mon_simonhome_afternoon_julia with medium_fade
    menu:
        "She sure is fun"(True):
            $ points_julia += 2
        "She's hot":
            $ points_julia += 1
        "She's a bit too competitive":
            pass
    show ep1 mon_simonhome_afternoon_chloe with medium_fade
    simon "(And Chloe from the library...)"
    menu:
        "She seems smart"(True):
            $ points_chloe += 2
        "She's hot":
            $ points_chloe += 1
        "She's a bit too nerdy":
            pass
    show ep1 mon_simonhome_afternoon_alyssa with medium_fade
    simon "(And of course, Alyssa at the café...)"
    menu:
        "She's so kind"(True):
            $ points_alyssa += 2
        "She's hot":
            $ points_alyssa += 1
        "She seems way too busy":
            pass
    show ep1 mon_simonhome_afternoon_susan with medium_fade
    simon "(Susan seems a bit too serious, but...)"
    menu:
        "There's something interesting about her"(True):
            $ points_susan += 2
        "She's hot":
            $ points_susan += 1
        "No, she's too serious":
            pass
    show ep1 mon_simonhome_afternoon_sue with medium_fade
    simon "(And Sue, well...)"
    menu:
        "She's a total mystery"(True):
            $ points_sue += 2
        "She's hot":
            $ points_sue += 1
        "She scares me":
            pass
    show ep1 mon_simonhome_afternoon_tired with medium_fade
    stop music fadeout 3
    simon "(It's barely after noon, but I'm already pretty tired.)"
    show ep1 mon_simonhome_afternoon_resting with d
    simon "(I should get some rest.)"
    show ep1 mon_simonhome_afternoon_resting2 with long_fade
    play music sweet_crop volume 0.5
    pause
    show ep1 mon_simonhome_afternoon_wakesup with d
    simon "(I guess I really was tired.)"
    simon "(Man, it's hot in here...)"
    simon "(I need a shower.)"
    show ep1 mon_simonhome_afternoon_shower with d
    simon "Oh, shit."
    simon "(I forgot to buy a towel.)"
    show ep1 mon_simonhome_afternoon_forgot with d
    simon "Shit."
    show ep1 mon_simonhome_afternoon_dry with d
    simon "Dammit."
    show ep1 mon_simonhome_afternoon_dry2 with d
    simon "Not again."
    show ep1 mon_simonhome_afternoon_checksphone with d
    simon "(Lily told me to text her when I got back from the mall if I needed anything.)"
    show ep1 mon_simonhome_afternoon_gettingready with d
    simon "(Maybe she can help me out.)"
    jump ep1_11_meet_emily