label ep1_10_home_afterstore:
    show ep1 mon_simonhome_afternoon with long_fade
    simon "(Kya din tha!)"
    show ep1 mon_simonhome_afternoon_thinking with fade
    play music calm volume 0.5
    simon "(Arcade mein Julia se milke achha laga.)"
    show ep1 mon_simonhome_afternoon_julia with medium_fade
    menu:
        "She sure is fun"(True):
            $ points_julia += 2
        "Hot hai woh.":
            $ points_julia += 1
        "Woh thodi zyada hi aggressive hai.":
            pass
    show ep1 mon_simonhome_afternoon_chloe with medium_fade
    simon "(Aur library wali Chloe...)"
    menu:
        "She seems smart"(True):
            $ points_chloe += 2
        "Hot hai woh.":
            $ points_chloe += 1
        "Thodi zyada nerdy hai.":
            pass
    show ep1 mon_simonhome_afternoon_alyssa with medium_fade
    simon "(Aur of course, coffee shop wali Alyssa...)"
    menu:
        "She's so kind"(True):
            $ points_alyssa += 2
        "Hot hai woh.":
            $ points_alyssa += 1
        "Lagta hai kuch zyada hi busy rehti hai.":
            pass
    show ep1 mon_simonhome_afternoon_susan with medium_fade
    simon "(Susan thodi zyada serious lagti hai, par...)"
    menu:
        "There's something interesting about her"(True):
            $ points_susan += 2
        "Hot hai woh.":
            $ points_susan += 1
        "Nahi, woh kuch zyada hi serious hai.":
            pass
    show ep1 mon_simonhome_afternoon_sue with medium_fade
    simon "(Aur Sue, well...)"
    menu:
        "She's a total mystery"(True):
            $ points_sue += 2
        "Hot hai woh.":
            $ points_sue += 1
        "Mujhe usse darr lagta hai.":
            pass
    show ep1 mon_simonhome_afternoon_tired with medium_fade
    stop music fadeout 3
    simon "(Abhi dopahar bhi nahi hui hai, par main abhi se kafi thak gaya hu.)"
    show ep1 mon_simonhome_afternoon_resting with d
    simon "(Mujhe thoda aaram kar lena chahiye.)"
    show ep1 mon_simonhome_afternoon_resting2 with long_fade
    play music sweet_crop volume 0.5
    pause
    show ep1 mon_simonhome_afternoon_wakesup with d
    simon "(Lagta hai main sach mein thak gaya tha.)"
    simon "(Yaar, yahan kitni garmi hai...)"
    simon "(Mujhe nahana padega.)"
    show ep1 mon_simonhome_afternoon_shower with d
    simon "Oh, shit."
    simon "(Maine towel lena bhul gaya.)"
    show ep1 mon_simonhome_afternoon_forgot with d
    simon "Shit."
    show ep1 mon_simonhome_afternoon_dry with d
    simon "Damn."
    show ep1 mon_simonhome_afternoon_dry2 with d
    simon "Phir se nahi."
    show ep1 mon_simonhome_afternoon_checksphone with d
    simon "(Lily ne bola tha ki mall se wapas aane ke baad agar kuch bhi chahiye ho toh use text kar dena.)"
    show ep1 mon_simonhome_afternoon_gettingready with d
    simon "(Shayad woh meri help kar sake.)"
    jump ep1_11_meet_emily