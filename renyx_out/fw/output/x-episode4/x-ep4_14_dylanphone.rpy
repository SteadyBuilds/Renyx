label ep4_14_dylanphone:
    show ep4 dylanphone_001 with d
    simon "(Last mein ye kaafi serious ho gayi thi.)"
    show ep4 dylanphone_002 with d
    simon "(Hopeful hu ki wahan sab theek chal raha ho.)"
    show ep4 dylanphone_003 with d
    simon "(Khair, mujhe lagta hai ab kapde badal lene chahiye.)"
    show ep4 dylanphone_004 with d
    simon "(Main time par aram se ready ho jaunga.)"
    play sound shower fadein 2
    show ep4 dylanphone_005 with wipeleft
    simon "(Shayad mujhe jaldi campus chalna chahiye aur hostel ke baare mein pata karna chahiye.)"
    stop sound fadeout 1
    play sound_2 dress_shirt
    show ep4 dylanphone_006 with wipeleft
    simon "(Mujhe jitni jaldi ho sake rehne ke liye koi jagah dhundni padegi.)"
    stop music fadeout 2
    play sound cell_phone_vibrate volume 0.5
    show ep4 dylanphone_007 with d
    simon "(Shayad main check kar sakta hu...)"
    show ep4 dylanphone_008 with d
    simon "Huh?"
    stop sound fadeout 2
    show ep4 dylanphone_009 with d
    simon "Hey, Dylan."
    show ep4 dylanphone_013 with d
    dylan "Bro! Pichle 24 ghante se kahan gayab the tum?" (what_italic=True)
    dylan "Kya ho gaya tha?" (what_italic=True)
    show ep4 dylanphone_011 with d
    simon "Well... kaafi kuch, sach mein."
    show ep4 dylanphone_012 with d
    simon "Campus pahunch kar batata hu tumhe."
    show ep4 dylanphone_010 with d
    dylan "Nahi bhai. Abhi ke abhi batao mujhe." (what_italic=True)
    show ep4 dylanphone_013 with d
    dylan "Neeche aao jaldi."
    show ep4 dylanphone_014 with d
    simon "Matlab kya hai tumhara?"
    show ep4 dylanphone_015 with d
    simon "Tum kahin...?"
    show ep4 dylanphone_016 with d
    simon "Dylan, please bol do ki woh tum nahi ho."
    play music outside_st_petersburg fadein 3 volume 0.3
    show ep4 dylanphone_017 with None
    dylan "Aur kaun ho sakta hai?"
    show ep4 dylanphone_018 with d
    simon "Oho, Dylan." (what_italic=True)
    show ep4 dylanphone_019 with d
    dylan "Jaldi karo!"
    dylan "Ya phir style mein travel nahi karna tumhe?"
    menu:
        "I want style"(True):
            $ ep4_dylanphone_i_want_style = True
            $ player_choice("ep4_dylanphone_i_want_style:true")
            $ points_dylan += 1
            show ep4 dylanphone_020 with d
            simon "Okay, mana liya tumne mujhe."
            simon "Agar ye karna hi hai, toh phir style mein chalte hain."
            show ep4 dylanphone_021 with d
            dylan "Ye hui na baat!" (what_italic=True)
            show ep4 dylanphone_028_1 with d
            dylan "Bro!"
        "Main normal rehna chahta hu.":
            $ ep4_dylanphone_i_want_normalcy = True
            $ player_choice("ep4_dylanphone_i_want_normalcy:true")
            show ep4 dylanphone_022 with d
            simon "Yaar, mujhe bas chup-chaap class jaana hai."
            simon "Kuch bhi zyada show-off nahi."
            show ep4 dylanphone_023 with d
            dylan "Bro, kabhi-kabhi tum mera dil dukhate ho." (what_italic=True)
            show ep4 dylanphone_024 with d
            simon "Oye, Dylan..."
            show ep4 dylanphone_025 with d
            dylan "Chalo, theek hai." (what_italic=True)
            dylan "Hum tumhare tarike se karenge." (what_italic=True)
            dylan "Main kam bheed wale parking lot se aaunga." (what_italic=True)
            dylan "Ekdum normal insaan ki tarah." (what_italic=True)
            show ep4 dylanphone_026 with d
            simon "Normal insaan ki tarah? Matlab kis tarah se?"
            show ep4 dylanphone_027 with d
            dylan "Lagta hai tumhe kabhi pata nahi chalega." (what_italic=True)
            show ep4 dylanphone_028 with d
            dylan "Bro!"
    show ep4 dylanphone_029 with d
    simon "Bas ek aur baat..."
    show ep4 dylanphone_030 with d
    simon "Tum ye kya pehankar aaye ho?"
    show ep4 dylanphone_031 with d
    simon "Aur ye alag-alag gaadiyan kahan se le aate ho tum?"
    show ep4 dylanphone_032 with d
    dylan "Technically, tumne abhi do baatein poochhi hain."
    show ep4 dylanphone_033 with d
    dylan "Par matlab, warna logon ko kaise pata chalega ki main Russian hu?"
    show ep4 dylanphone_034 with d
    simon "Par tum Russian ho nahi..."
    show ep4 dylanphone_035 with d
    simon "Chhodo, jaane do."
    if choice_made('ep4_dylanphone_i_want_style'):
        show ep4 dylanphone_036 with d
        dylan "Oh, main toh bhool hi gaya tha."
        show ep4 dylanphone_037 with d
        dylan "Mere paas tumhare liye bhi ek cheez hai."
        show ep4 dylanphone_038 with d
        simon "Ruko. Mujhe Russian banne ka koi shauk nahi hai."
        show ep4 dylanphone_039 with d
        dylan "Koi baat nahi, yaar."
        dylan "Tum mere dost ho na."
        dylan "Toh matlab ye poori tarah se galat nahi hai."
        show ep4 dylanphone_040 with d
        simon "Aisa thodi hota hai -"
        show ep4 dylanphone_041 with d
        simon "Rehne de. Bas mujhe hat de."
        show ep4 dylanphone_042 with d
        dylan "Wahin toh, bro!"
        play sound jeep_start_idle volume 0.5 
        show ep4 dylanphone_043 with d
        dylan "Chal na!"
        show ep4 dylanphone_044 with vpunch
        simon "Whoa!"
        show ep4 dylanphone_045 with d
        dylan "Apni topi sambhal ke rakh, bhai!"
        show ep4 dylanphone_046 with d
        simon "Haan, bas udne hi wali thi!"
        stop sound fadeout 2
        show ep4 dylanphone_047 with d
        dylan "Sab theek hai ab."
        dylan "Main sambhal leta hu."
        stop music fadeout 2
    else:
        play sound jeep_start_away volume 0.5
        show ep4 dylanphone_048 with d
        dylan "Chal na!"
        show ep4 dylanphone_049 with vpunch
        simon "Arey yaar, phir se?!"
        stop sound fadeout 2
        show ep4 dylanphone_050 with d
        dylan "Tumhe toh ab tak aadat ho jaani chahiye thi, bro!"
        stop music fadeout 2
    $ debug_other_path()
    pause
    jump ep4_15_dylancar