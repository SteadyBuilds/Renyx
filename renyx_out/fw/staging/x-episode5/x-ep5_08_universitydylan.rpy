label ep5_08_universitydylan:
    stop music fadeout 5
    if choice_made('ep4_livingsituation_dylan'):
        play music from_luna_to_mars fadein 5 volume 0.35
        show ep5 universitydylan_001 with wipeleft
        simon "Woah..."
        show ep5 universitydylan_002 with d
        simon "Aaj koi nayi gaadi nahi laaye?"
        show ep5 universitydylan_003 with d
        dylan "Bilkul nahi."
        dylan "Main aaj drive karke wapas nahi ja sakta."
        show ep5 universitydylan_004 with d
        simon "Aur woh kyun?"
        show ep5 universitydylan_005 with d
        dylan "Bro... Aaj college ka pehla asli din hai."
        show ep5 universitydylan_006 with d
        dylan "Matlab ye ki aaj hum jamke peene wale hain!"
        show ep5 universitydylan_007 with d
        simon "Fir padhai karne aur future ki fikar karne wali baatein kahan gayin?"
        show ep5 universitydylan_008 with d
        dylan "Kisne kaha ki kisi haseen ladki ki baahon mein koi gyan nahi milta?"
        show ep5 universitydylan_009 with d
        dylan "Especially jab tum dono ne pi rakhi ho."
        show ep5 universitydylan_010 with d
        dylan "Maine dekha hai peene ke baad tumhara kya haal hota hai."
        dylan "Tumhare andar ka asli [name] bahar aa jata hai."
        show ep5 universitydylan_011 with d
        simon "Aur tum..."
        simon "...Matlab, tum arrest ho jaate ho."
        if choice_made('ep3_04_challenge_won'):
            show ep5 universitydylan_012 with d
            dylan "Achha hai mere paas tum ho jo mujhe bachane aa jate ho."
            show ep5 universitydylan_013 with d
            dylan "Station ka Raja!"
            show ep5 universitydylan_014 with d
            dylan "Test ka Conqueror!"
            show ep5 universitydylan_015 with d
            dylan "Aur sabse important..."
            show ep5 universitydylan_016 with d
            dylan "Mera bro!"
            show ep5 universitydylan_017 with d
            simon "Bro..."
            play sound bus_stop_arrival_short volume 0.4
            show ep5 universitydylan_018 with d
            dylan "Bro!"
            show ep5 universitydylan_019 with d
            simon "Chal bhai."
            simon "Kuch naya history banane ka time aa gaya hai."
            stop sound fadeout 1
            show ep5 universitydylan_038 with fade
            dylan "Toh..."
        else:
            show ep5 universitydylan_020 with d
            dylan "Mujhe uske liye apni pocket se Devilla aur Angela ko chhudane ke liye paise dene pade."
            dylan "Unhone mujhe bhi \"The Test\" try nahi karne diya."
            dylan "Par main chahta hu ki wo mujhe kabhi na kabhi wo test dene dein."
            show ep5 universitydylan_021 with d
            dylan "Kuch logo ki tarah main fail nahi hounga!"
            show ep5 universitydylan_022 with d
            simon "Agar tum wo sab dekh lete jo maine dekha, toh tum bhi bohot jaldi fail ho jaate."
            show ep5 universitydylan_023 with d
            dylan "Hah! Mujhe nahi lagta!"
            show ep5 universitydylan_024 with d
            dylan "..."
            show ep5 universitydylan_025 with d
            dylan "Kya sach mein wo itna mushkil tha?"
            show ep5 universitydylan_026 with d
            simon "Main tumhe nahi bata sakta."
            simon "Sirf kuch khaas logo ko hi pata hai."
            show ep5 universitydylan_027 with d
            dylan "Bro..."
            show ep5 universitydylan_019_1 with d
            simon "Chalo ab. Time ho gaya hai."
            show ep5 universitydylan_038 with fade
            dylan "Toh..."
        $ debug_other_path()
    else:
        show ep5 universitydylan_028 with long_fade
        simon "(Wow, aaj yahan sach mein bohot saare log hain.)"
        show ep5 universitydylan_029 with d
        simon "(Shayad semester ki shuruat hai, isliye hoga...)"
        show ep5 universitydylan_030 with d
        simon "(Ruko zara...)"
        simon "(Kya wo...?)"
        play music from_luna_to_mars volume 0.2
        show ep5 universitydylan_031 with d
        simon "Dylan?"
        show ep5 universitydylan_032 with d
        dylan "Bro!"
        show ep5 universitydylan_033 with d
        simon "Tum bus se ja rahe ho?"
        simon "Kya ho gaya?"
        show ep5 universitydylan_034 with d
        dylan "College ka pehla din hai yaar."
        dylan "Main toh aaj bina piye ghar nahi jaane wala!"
        show ep5 universitydylan_035 with d
        simon "Sahi hai..."
        show ep5 universitydylan_036 with d
        dylan "Aur tum bhi mere sath chal rahe ho."
        show ep5 universitydylan_037 with d
        simon "Main?"
        show ep5 universitydylan_043 with d
        dylan "Haan."
        dylan "Class ke baad obviously."
        dylan "Tumhe apni padhai pe bhi focus karna chahiye."
    $ debug_other_path()
    show ep5 universitydylan_038 with d
    dylan "Aaj tumhari kaun-kaun si classes hain?"
    show ep5 universitydylan_039 with d
    simon "Hmm... mujhe lagta hai pehli hai..."
    show ep5 universitydylan_040 with d
    simon "Introduction to Economics."
    show ep5 universitydylan_041 with d
    dylan "Oh, cool. Hum dono ki same class hai!"
    show ep5 universitydylan_042 with d
    simon "Tum bhi ECON 101 le rahe ho?"
    play sound bus_brakes volume 0.4
    show ep5 universitydylan_043 with d
    dylan "Haan."
    dylan "Main pichle saal ismein fail ho gaya tha."
    show ep5 universitydylan_044 with d
    simon "Tum ek basic course mein kaise fail ho sakte ho?"
    jump ep5_09_universityclass