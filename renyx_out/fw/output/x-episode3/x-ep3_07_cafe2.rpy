label ep3_07_cafe2:
    show ep3 sat_cafe2_001_2 with None
    stop music
    alyssa "Uh..."
    show ep3 sat_cafe2_001 with d
    chloe "Wese, main bookstore par milungi."
    chloe "Baad mein aake mujhe dhundhna."
    show ep3 sat_cafe2_002 with d
    chloe "Milte hain! Coffee bahut achhi thi."
    show ep3 sat_cafe2_003 with d
    play music camino_solo volume 0.3
    alyssa "Hey, [name], main chupke se sunne ki koshish nahi kar rahi thi."
    alyssa "Par tumhari baatcheet kuch zyada hi serious lag rahi thi."
    show ep3 sat_cafe2_004 with d
    alyssa "Tum dono theek ho na?"
    show ep3 sat_cafe2_005 with d
    simon "Bas ghar ka kuch personal mamla tha."
    show ep3 sat_cafe2_004 with d
    alyssa "Main samajh sakti hu, aisi cheezein hoti hain."
    show ep3 sat_cafe2_006 with d
    alyssa "Kuch help chahiye ho toh batao?"
    show ep3 sat_cafe2_005 with d
    simon "Nahi, aisi koi baat nahi hai."
    simon "Waise bhi, tumhare paas pehle se hi bahut kaam hai."
    show ep3 sat_cafe2_007 with d
    simon "Yaad aaya, Tyler kaisa hai abhi?"
    show ep3 sat_cafe2_008 with d
    alyssa "Oh, wo jaldi recover ho raha hai!"
    show ep3 sat_cafe2_009 with d
    alyssa "Buri baat ye hai ki wo agle hafte tak poori tarah fit nahi ho payega."
    show ep3 sat_cafe2_010 with d
    alyssa "Uska role zyada bada nahi tha aur choreography bhi simple hai. Par hume stage par har ek member chahiye."
    alyssa "Bas wahi ek tricky move me fas gaya tha."
    show ep3 sat_cafe2_011 with d
    simon "Kaunsa move tha wo?"
    show ep3 sat_cafe2_012 with d
    stop music fadeout 10
    alyssa "Tumhe bas mujhe fir se nachate hue dekhna hai, hai na? Haha."
    show ep3 sat_cafe2_013 with d
    simon "Wese, tum dancer toh kamaal ki ho."
    show ep3 sat_cafe2_014 with d
    alyssa "Haha! Achha theek hai. Kuch is tarah ka step tha wo..."
    play music a_touch_of_you volume 0.3
    show ep3 sat_cafe2_015 with wipeleft
    alyssa "One..."
    show ep3 sat_cafe2_016 with wiperight
    alyssa "Two..."
    show ep3 sat_cafe2_017 with wipeup
    alyssa "Three..."
    show ep3 sat_cafe2_018 with d
    alyssa "Huh...?"
    show ep3 sat_cafe2_019 with d
    alyssa "Tumhe kaise pata chala ki iske baad yehi aane wala tha?"
    show ep3 sat_cafe2_020 with d
    simon "Ye Dance Dance Supreme ke steps mein se ek hai. Mujhe inmein se zyada tar yaad hain."
    show ep3 sat_cafe2_021 with d
    alyssa "Ye toh bahut badiya hai!"
    show ep3 sat_cafe2_022 with d
    simon "Badiya? Wo kaise...?"
    show ep3 sat_cafe2_023 with d
    simon "Tum nahi chahogi ki main dance mein Tyler ki jagah lun, hai na?"
    show ep3 sat_cafe2_024 with d
    alyssa "Tumhara form abhi perfect nahi hai..."
    show ep3 sat_cafe2_025 with d
    alyssa "Par thodi training ke baad, tum itne ache ho sakte ho ki agle hafte humare sath stage par perform kar sako."
    show ep3 sat_cafe2_026 with d
    simon "Perform?"
    show ep3 sat_cafe2_027 with d
    alyssa "Haan! Hum is beech sath mein practice kar sakte hain!"
    alyssa "Mujhe yakeen hai tum ye kar loge."
    show ep3 sat_cafe2_028 with d
    alyssa "Pl-please?"
    menu:
        "Agree to help"(True):
            $ ep3_07_cafe2_agree_to_help = True
            $ player_choice("ep3_07_cafe2_agree_to_help:true")
            $ points_alyssa += 1
            show ep3 sat_cafe2_029 with d
            simon "Pata hai? Tumhara plan itna crazy hai ki shayad kaam kar jaye."
            simon "Main taiyar hu."
            show ep3 sat_cafe2_030 with d
            alyssa "Sach mein?!"
            show ep3 sat_cafe2_031 with d
            alyssa "Thank you! Tum mere bachane wale ho!"
            show ep3 sat_cafe2_032 with d
            simon "(Wo ek hi time pe kitni khush aur rahat mein lag rahi hai.)"
            simon "(Ye performance iske liye pakka bahut badi baat hogi.)"
            if choice_made('ep2_alyssa_kiss'):
                menu:
                    "Hug her tighter"(True):
                        $ ep3_07_cafe2_hug_her_tighter = True
                        $ player_choice("ep3_07_cafe2_hug_her_tighter:true")
                        show ep3 sat_cafe2_033 with d
                        simon "Sab theek ho jayega. Tum mujh par bharosa rakh sakti ho."
                        show ep3 sat_cafe2_034 with d
                        alyssa "Thank you! Yeh mere liye bahut maayne rakhta hai."
                        alyssa "Main ise kabhi nahi bhulungi."
                    "Isi par baat khatam karte hain.":
                        $ ep3_07_cafe2_leave_it_like_that = True
                        $ player_choice("ep3_07_cafe2_leave_it_like_that:true")
                        simon "Main jisse ho sakega help karunga."
        "Help nahi karunga.":
            $ ep3_07_cafe2_dont_help = True
            $ player_choice("ep3_07_cafe2_dont_help:true")
            show ep3 sat_cafe2_035 with d
            simon "Pata nahi... Public mein dance karna kuch zyada hi bada step lag raha hai."
            show ep3 sat_cafe2_036 with d
            alyssa "Haan, samajh rahi hu. Maine socha bhi nahi tha ki tum haan bologe."
            show ep3 sat_cafe2_037 with d
            alyssa "Par koi baat nahi! Mujhe yakeen hai hum kuch na kuch figure out kar lenge."
    show ep3 sat_cafe2_038 with d
    alyssa "Yeh event hamare liye bahut important hai, bas tumhe pata hona chahiye."
    alyssa "Yeh dance class ko bachane ka hamare paas ek hi mauka ho sakta hai. Isliye maine tumse help maangi thi."
    show ep3 sat_cafe2_039 with d
    simon "Kitna important?"
    show ep3 sat_cafe2_040 with d
    alyssa "Ah, abhi us baare mein chodo!"
    show ep3 sat_cafe2_041 with d
    stop music fadeout 3
    alyssa "Waise bhi, mujhe lagta hai wahan koi tumhara wait kar raha hai..."
    show ep3 sat_cafe2_042 with d
    alyssa "... Ya fir woh koi ajeeb sa banda hai jo thodi der se tumhe ghoor raha hai..."
    show ep3 sat_cafe2_043 with d
    play music april_fools_day volume 0.3
    simon "Woh dono ho sakta hai."
    show ep3 sat_cafe2_044 with d
    dylan "Meri pyari dost." (what_bold=True)
    show ep3 sat_cafe2_045 with d
    dylan "Meri rani." (what_bold=True)
    show ep3 sat_cafe2_046 with d
    alyssa "Wow, tumhara dost kitna bada gentleman hai..."
    show ep3 sat_cafe2_047 with d
    simon "(Kamaal hai, itne din ghar se door reh kar bhi ye ekdum fresh kaise lagta hai.)"
    show ep3 sat_cafe2_048 with d
    simon "Uh, Dylan, tum abhi tak ghar gaye ho ya nahi?"
    show ep3 sat_cafe2_049 with d
    dylan "Main jaane hi wala tha, par tabhi yaad aaya ki wahan ek beer mera wait kar raha hai..." (what_bold=True)
    show ep3 sat_cafe2_050 with d
    alyssa "Bhalu?"
    show ep3 sat_cafe2_051 with d
    simon "Uhh... Iska woh matlab nahi tha."
    simon "Kuch misunderstanding ho gayi hogi. Shayad isne galat word bol diya."
    simon "Haha. Shayad yeh beer kehna chahta hoga."
    show ep3 sat_cafe2_052 with d
    simon "Isse yaad aaya, ab hamein chalna chahiye. Hai na, Dylan?"
    show ep3 sat_cafe2_053 with d
    dylan "Haan, par woh bea -" (what_bold=True)
    show ep3 sat_cafe2_054 with d
    simon "(Chalo yahan se, Dylan!)"
    show ep3 sat_cafe2_055 with d
    stop music fadeout 3
    simon "Wow, ise woh beer peene ki kitni jaldi hai! Chalo, Dylan. Nikalte hain!"
    show ep3 sat_cafe2_056 with d
    alyssa "Baad mein milte hain, [name]! Tumse milkar acha laga, [name] ke Russian dost!"
    jump ep3_08_bookstore