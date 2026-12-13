label ep1_17_college_library:
    show ep1 tue_library_lib with long_fade
    dylan "Library mein swagat hai."
    dylan "Aur..."
    dylan "Oh! Woh rahi."
    show ep1 tue_library_dylan_hichloe with d
    play music horizon volume 0.25
    chloe "Hey, Dylan!"
    show ep1 tue_library_chloe_hidylan with d
    dylan "Hello, Chloe!" (what_bold=True)
    show ep1 tue_library_chloe_hisimon with d
    chloe "And - oh, [name]! Tumhe dekh kar main kitni khush hui!"
    show ep1 tue_library_chloe_question1 with d
    chloe "Kya tum hamare club ke liye aaye ho?"
    if chose('join_bookclub'):
        menu:
            "Yep, that's right"(True):
                show ep1 tue_library_simon_looksnice with d
                simon "Haan. Yeh jagah achhi lag rahi hai."
            "Waise nahi":
                show ep1 tue_library_simon_dylanfoundme with d
                simon "Dylan mujhe idhar-udhar ghumte hue mil gaya tha aur yahan le aaya."
        if chose('let_dylan_help'):
            show ep1 tue_library_dylan_helpsimon with d
            dylan "Mujhe poora yakeen hai ki ye yahan tumhe hi dekhne aaya hai, Chloe."
            show ep1 tue_library_chloe_ohcute with d
            chloe "Oh? Kitna cute hai na."
            $ points_chloe += 1
    else:
        show ep1 tue_library_simon_lookatdylan with d
        simon "Pata hai kya? Haan, mujhe lagta hai mujhe bhi tum sabko join kar lena chahiye."
        show ep1 tue_library_chloe_great with d
        chloe "Bohot achhi baat hai!"
    show ep1 tue_library_chloe_tour1 with d
    chloe "Chalo! Main tumhe pura ghoomne le chalti hu."
    show ep1 tue_library_chloe_tour2 with d
    chloe "Humari meetings zyadaatar yahin hoti hain."
    chloe "Jaise ki tum dekh sakte ho, yahan zyada log nahi hote."
    show ep1 tue_library_chloe_tour3 with d
    chloe "Yeh jagah aisi purani books se bhari hai jisme kisi ko koi interest nahi hota."
    menu:
        "Not even you?"(True):
            $ points_chloe += 1
            show ep1 tue_library_chloe_mything with d
            chloe "Yeh waise meri type ki books nahi hain."
            chloe "Lekin, inmein kuch interesting stories bhi hain."
            show ep1 tue_library_chloe_maycare with d
            chloe "Toh, shayad mujhe parwah hai?"
        "Yeh kis baare mein hain?":
            pass
    show ep1 tue_library_chloe_skimming with d
    chloe "Maine kuch books ko upar-upar se padhne ki koshish ki thi."
    show ep1 tue_library_chloe_grabsbook with d
    chloe "Unmein se ek ne mera dhyan khinch liya. Yeh is town ke baare mein hai."
    chloe "Zyadaatar toh bas kuch purani history ki books hain."
    show ep1 tue_library_simon_mybook with d
    stop music fadeout 4
    simon "Waise, tumne kaha tha ki mere liye kuch light reading hai."
    show ep1 tue_library_chloe_goget with d
    chloe "Oh, haan! Ruko, main abhi la kar deti hu tumhare liye."
    show ep1 tue_library_simon_lookold with long_fade
    simon "Ye books sach mein kaafi purani lag rahi hain."
    show ep1 tue_library_simon_wait with d
    play music sprawling volume 0.25
    simon "Ruko, ye kya hai?"
    show ep1 tue_library_simon_magazine with d
    simon "Ye meri boss hain."
    dylan "Mmm... Woh ekdum milf hai, yaar!"
    simon "Yeh kisi magazine ke cover pe kya kar rahi hain?"
    show ep1 tue_library_simon_businessmag with d
    simon "Lagta hai inke business ke baare mein hoga."
    simon "Main main article check karke dekhta hu."
    show ep1 tue_library_chloe_foundit with d
    chloe "Mil gayi!"
    show ep1 tue_library_chloe_huh with d
    chloe "Huh?"
    show ep1 tue_library_chloe_imback with d
    chloe "Hey, main tumhari book lekar aa gayi!"
    chloe "Tumhe yahan kuch interesting mila kya?"
    show ep1 tue_library_simon_myboss with d
    simon "Haan. Meri boss is purani magazine ke cover pe hai."
    simon "Par is article mein unke baare mein zyada kuch nahi likha."
    show ep1 tue_library_simon_garbage with d
    chloe "Oh, ye magazine ekdum kachra hai."
    chloe "Ye is shehar ke ameer aur taqatwar logon ke apne ego satisfy karne ka tarika hai bas."
    show ep1 tue_library_chloe_yourboss with d
    chloe "Lagta hai tumhari boss bhi unhin mein se ek hain."
    show ep1 tue_library_simon_dontknowmuch with d
    stop music fadeout 4
    simon "Mujhe unke baare mein zyada nahi pata, bas itna ki woh meri mom ki friend hain."
    simon "Woh apne guzarre hue waqt ke baare mein zyada baat nahi karti. Kam se kam mujhe toh aisa hi laga."
    show ep1 tue_library_dylan_jobforchloe with d
    play music coffee volume 0.25
    dylan "Ye toh Chloe ke karne ka kaam hai." (what_bold=True)
    show ep1 tue_library_chloe_dylan with d
    chloe "Dylan!"
    show ep1 tue_library_dylan_chloepi with d
    dylan "Kya? Tum toh ek professional jaasoos jaisi ho." (what_bold=True)
    dylan "Agar hum apne desh mein hote, toh ye pakka KGB hoti." (what_bold=True)
    dylan "Chloe kisi ke bhi baare mein kuch bhi pata laga sakti hai." (what_bold=True)
    show ep1 tue_library_simon_doubts with d
    simon "(Sach mein? Kisi ke bhi baare mein, Dylan?!)"
    show ep1 tue_library_chloe_humble with d
    chloe "Sach kahun toh, ye utna mushkil bhi nahi hai."
    chloe "Log internet pe apne baare mein kuch zyada hi share kar dete hain."
    show ep1 tue_library_chloe_looking with d
    chloe "Tum kisi ke baare mein pata laga rahe ho kya?"
    show ep1 tue_library_simon_mydad with d
    simon "Tumhe pata hai, main kar raha hu."
    simon "Jab main 6 saal ka tha, tab mere dad gayab ho gaye the."
    simon "Main pata lagana chahta hu ki unke sath kya hua tha."
    simon "Mujhe lagta hai wo kuch galat logon ke chakkar mein pad gaye the."
    show ep1 tue_library_chloe_tricky with d
    chloe "Yeh thoda zyada tricky hone wala hai."
    chloe "Main library ke Wi-Fi se ye sab search nahi kar sakti. Tum mujhe text pe bata do jo bhi tumhe pata hai, aur main dekhti hu ki kya nikal sakti hu."
    show ep1 tue_library_simon_donthave with d
    simon "Mera matlab hai, tumhe ye sab karne ki zaroorat nahi hai."
    show ep1 tue_library_chloe_exciting with d
    chloe "Mazak kar rahe ho? Ye kitna interesting lag raha hai!"
    show ep1 tue_library_dylan_shecan with d
    dylan "Maine kaha tha na! Yehi hai wo girl jo help kar sakti hai." (what_bold=True)
    dylan "Mujhe shart laga lo, agar tum chaho toh ye tumhari boss ke baare mein bhi kuch raaz nikal sakti hai!" (what_bold=True)
    simon "Meri boss aur meri landlady aapas mein kafi achhi tarah jaanti hain ek-dusre ko."
    simon "Ye thoda ajeeb hai na?"
    if chose('connections_mraldersonsusan'):
        simon "Pata chala hai ki meri landlady ke husband pehle meri boss, Susan ke sath kaam karte the."
        show ep1 tue_library_chloe_exciting with d
        chloe "Case aur bhi interesting hota ja raha hai."
    show ep1 tue_library_dylan_shecan with d
    dylan "Toh kya tum chahte ho ki Chloe uske baare mein pata lagaye?" (what_bold=True)
    menu:
        "Do it"(True):
            show ep1 tue_library_simon_letsdoit with d
            simon "Theek hai. Chalo karwate hain!"
            $ points_chloe += 1
            $ ep1_chloe_susan = True
        "Mat karne do":
            show ep1 tue_library_simon_notnow with d
            simon "Abhi nahi."
            $ ep1_chloe_susan = False
    show ep1 tue_library_simon_gowork with d
    simon "Aur Susan ki baat chal rahi hai, toh mujhe kaam pe nikalna padega."
    show ep1 tue_library_chloe_textyou with d
    chloe "Jo bhi milega, main tumhe text kar dungi."
    dylan "Main tumhe baahar tak chhod deta hu." (what_bold=True)
    stop music fadeout 3
    show ep1 tue_library_simon_how with d
    simon "Kaise? Aakhir ise tumhare baare mein sachai kaise nahi pata?"
    show ep1 tue_library_dylan_secret with d
    dylan "Abe yaar, chal na. Mere paas sirf ek thodi na secret hai!"
    show ep1 tue_library_simon_how with d
    simon "Sahi hai. Well, ab mujhe chalna chahiye."
    simon "Aaj ke liye thanks, Dylan. Tumne sach mein bacha liya."
    show ep1 tue_library_dylan_secret with d
    dylan "Koi chakkar nahi, bro."
    jump ep1_18_tue_susan