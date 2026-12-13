label ep1_16b_dylan_partners:
    show ep1 tue_campusoffice_simonthanks with long_fade
    simon "Thanks, yaar!"
    show ep1 tue_campusoffice_dylansecret with d
    play music out_of_nowhere volume 0.1
    dylan "Waise, tumne kisi ko hamare secret ke baare mein nahi bataya na?"
    show ep1 tue_campusoffice_simonour with d
    simon "HAMARA secret?"
    dylan "Haan bhai. Tumhe pata hi hai kaunsa."
    show ep1 tue_campusoffice_simonyour with d
    simon "Mujhe TUMHARA secret pata hai."
    show ep1 tue_campusoffice_dylanpartners with d
    dylan "Hum dono partners in crime hain, dude."
    simon "Lagta toh yehi hai..."
    dylan "Tension mat lo. Agar kabhi pakde gaye, toh Chloe hume bacha legi."
    show ep1 tue_campusoffice_simonchloe with d
    simon "Chloe? Mujhe laga use kuch pata nahi hai."
    show ep1 tue_campusoffice_dylanshedoesnt with d
    dylan "Nahi pata."
    dylan "Par woh sabse smart ladki hai jisse tum kabhi miloge."
    dylan "Usne mujhe pehle bhi kai baar mushkil se bachaya hai."
    show ep1 tue_campusoffice_simonareyou with d
    simon "Toh kya tum dono...?"
    show ep1 tue_campusoffice_dylanno with d
    dylan "Pagal hai kya! Woh mera type nahi hai, yaar."
    show ep1 tue_campusoffice_dylaninterested with d
    dylan "Kyun? Tumhe interest hai kya?"
    dylan "Main usse tumhare baare mein baat kar sakta hu agar tum chaho toh."
    menu:
        "Accept"(True):
            show ep1 tue_campusoffice_simonthink with d
            simon "Matlab... Haan, theek hai."
            $ let_dylan_help = True
            $ player_choice("let_dylan_help:true")
        "Mat lo":
            show ep1 tue_campusoffice_simonthink with d
            simon "Rehne de, behtar hai."
            $ let_dylan_help = False
            $ player_choice("let_dylan_help:false")
    show ep1 tue_campusoffice_dylanletsgo with d
    stop music fadeout 4
    dylan "Chloe ki yaad aayi, woh shayad abhi book club mein hogi. Chalte hain wahan!"
    jump ep1_17_college_library