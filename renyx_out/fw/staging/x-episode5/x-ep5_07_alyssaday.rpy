label ep5_07_alyssaday:
    play music within_these_walls fadein 5 volume 0.3
    show ep5 alyssaday_001 with d
    alyssa "Good morning, lazybones!"
    show ep5 alyssaday_002 with d
    simon "Oh. Good morning, Alyssa."
    show ep5 alyssaday_003 with d
    alyssa "Tumne kal raat mujhe thoda dara diya tha."
    alyssa "Tumhari neend achhi hui na?"
    show ep5 alyssaday_004 with d
    simon "Maine ek ajeeb sa sapna dekha."
    show ep5 alyssaday_005 with d
    alyssa "Toh isiliye tum kal raat sote waqt karwat badal rahe the."
    show ep5 alyssaday_006 with d
    simon "Sorry agar meri wajah se tumhari neend khul gayi ho."
    show ep5 alyssaday_007 with d
    alyssa "Koi baat nahi!"
    show ep5 alyssaday_008 with d
    alyssa "Sorry tumhe mat pe sone ke liye bolna pada."
    alyssa "Waise ek baar aadat ho jaye toh itna bura bhi nahi lagta."
    show ep5 alyssaday_009 with d
    simon "Toh matlab tumhe aadat hai?"
    show ep5 alyssaday_010 with d
    alyssa "Haan, bilkul."
    show ep5 alyssaday_011 with d
    simon "Toh matlab yeh pehli baar nahi hai jab tum yahan soyin ho?"
    show ep5 alyssaday_012 with d
    alyssa "Nope."
    show ep5 alyssaday_013 with d
    alyssa "Socho ek ghar mein kai saare teenage doston ke sath rehna kitna annoying hota hoga."
    show ep5 alyssaday_014 with d
    alyssa "Isiliye main kabhi-kabhi yahan aa kar so jaati hu."
    alyssa "Well, ek toh yeh aur thodi akele practice karne ke liye."
    show ep5 alyssaday_015 with d
    simon "Sahi hai. Jaise charity event wale dance performance ke liye."
    show ep5 alyssaday_016 with d
    alyssa "Yup..."
    show ep5 alyssaday_017 with d
    alyssa "Jab tum kal yahan aaye the toh tumhara mood kafi off tha, uska isse koi lena-dena hai na?"
    show ep5 alyssaday_018 with d
    simon "Yeah."
    simon "Mujhe pata chala ki woh charity event mere father ki yaad mein rakhi gayi hai - ek tarah se."
    show ep5 alyssaday_019 with d
    alyssa "Sach mein?"
    alyssa "Mujhe kaise nahi pata yeh baat?"
    show ep5 alyssaday_020 with d
    simon "Baat thodi uljhi hui hai."
    simon "Ispe unka naam ka kuch bhi official nahi hai."
    show ep5 alyssaday_021 with d
    simon "Mujhe ye bhi pata chala ki main pehle bhi us event mein gaya tha."
    simon "Shayad mere dad ko dhoondh raha hounga."
    show ep5 alyssaday_022 with d
    alyssa "Sach mein? Kab ki baat hai ye?"
    show ep5 alyssaday_023 with d
    simon "Kuch saal pehle."
    play sound bag_zips_open
    show ep5 alyssaday_024 with d
    simon "Yaad nahi exactly kab, par mujhe ye photo mili."
    show ep5 alyssaday_025 with d
    simon "Zara dekho."
    show ep5 alyssaday_026 with d
    alyssa "Oh, ye toh wahi pagal ladki hai!"
    show ep5 alyssaday_027 with d
    alyssa "Toh uss waqt tum uske saath the."
    show ep5 alyssaday_028 with d
    simon "Ruko. Tum Emily ko jaanti ho?"
    show ep5 alyssaday_029 with d
    alyssa "Main ye toh nahi kahungi ki main use jaanti hu."
    alyssa "Par main ek baar us party mein gayi thi, apne group ko wahan dance perform karane ki koshish karne."
    show ep5 alyssaday_030 with d
    alyssa "Unhone us saal kisi aur group ko select kar liya tha, par main wahan itni der ruki ki us ladki ko aas-paas bhaagte hue dekh sakun."
    show ep5 alyssaday_031 with d
    alyssa "Usme energy toh bohot thi, isme koi shak nahi."
    show ep5 alyssaday_032 with d
    simon "(Tumne kya kiya tha, Emily?)"
    show ep5 alyssaday_033 with d
    alyssa "Aur tum us party mein apne father ko dhoondhne ka soch rahe ho?"
    show ep5 alyssaday_034 with d
    simon "Ya toh unhe ya fir unke kisi kareebi ko."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep5 alyssaday_035 with d
        alyssa "Kitni acchi baat hai ki humaare saath tumhaari entry pehle se pakki hai!"
        show ep5 alyssaday_036 with d
        alyssa "Performance ke baad, agar tum chaho toh main bhi unhe dhoondhne mein tumhaari help kar sakti hu."
        show ep5 alyssaday_037 with d
        simon "Thank you, Alyssa."
        show ep5 alyssaday_038 with d
        simon "Tumhe lagta hai wo wahan honge?"
        show ep5 alyssaday_039 with d
        alyssa "Mujhe pata nahi..."
        show ep5 alyssaday_040 with d
        alyssa "Par mujhe poora yakeen hai ki us jagah ki koi na koi cheez tumhein purani yaadein yaad dila degi!"
    else:
        show ep5 alyssaday_041 with d
        alyssa "Aur tumhe pehle se pata hai na ki tum andar kaise jaoge?"
        alyssa "Wahan ka guest list kaafi exclusive hota hoga."
        show ep5 alyssaday_042 with d
        alyssa "Tumhare father koi bohot important insaan hone chahiye..."
        show ep5 alyssaday_043 with d
        simon "Mujhe abhi nahi pata ki main andar kaise jaunga... Par main koi na koi rasta nikal lunga."
        show ep5 alyssaday_044 with d
        alyssa "Mujhe pura bharosa hai tum par!"
    $ debug_other_path()
    show ep5 alyssaday_045 with d
    simon "Aur jane ki baat hai, toh mujhe class ke liye nikalna hoga."
    show ep5 alyssaday_045_1 with d
    simon "Tumhe koi problem toh nahi agar main jaldi se kapde change kar lu?"
    show ep5 alyssaday_045_1 with d
    pause
    show ep5 alyssaday_046 with d
    alyssa "Oh, tum abhi ja rahe ho kya?"
    show ep5 alyssaday_047 with d
    simon "Haan... Meri aankh thodi late khuli."
    show ep5 alyssaday_048 with d
    alyssa "Thodi nahi, kaafi late... Haha."
    show ep5 alyssaday_049 with d
    stop music fadeout 5
    alyssa "Chalo phir baad mein milte hain, [name]!"
    show ep5 alyssaday_050 with d
    simon "Bye!"
    jump ep5_08_universitydylan