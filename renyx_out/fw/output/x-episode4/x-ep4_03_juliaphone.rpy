label ep4_03_juliaphone:
    show ep4 juliaphone_001 with d
    simon "(College life ki shuruaat bhi kamaal thi.)"
    simon "(Par main abhi bhi beghar hone ki kagaar par hu.)"
    show ep4 juliaphone_002 with d
    simon "(Maine aakhiri baar khana kab khaya tha?)"
    simon "(Maine abhi tak apne fridge mein groceries nahi bhari hain.)"
    simon "(Shayad bahar lunch karne se mera mood thoda theek ho jaye.)"
    show ep4 juliaphone_003 with d
    stop music fadeout 5
    simon "(Kisi dost ke sath lunch karna accha rahega.)"
    simon "(Hmm... dekhte hain.)"
    simon "(Main kal hi Alyssa se mila tha. Use pareshan nahi karta.)"
    simon "(Wahi same halat Chloe aur Dylan ki hai.)"
    show ep4 juliaphone_005 with d
    simon "(Sochne ki baat hai, Julia se baat kiye hue bhi kaafi din ho gaye hain.)"
    if choice_made('ep2_julia_kiss'):
        play sound cell_phone_ring volume 0.5
        show ep4 juliaphone_006 with d
        simon "(Aur pichli baar sab kuch jitna achha raha tha, us hisab se main usse dobara zaroor milna chahta hu.)"
        stop sound fadeout 1
        show ep4 juliaphone_007 with d
        play music whole_hearted fadein 3 volume 0.5
        julia "Arre Twinkle Toes!"
        julia "Tumne aakhirkar call kar hi liya!"
        julia "To tum wahi type ke ladke ho jo phone karke follow up lete hain."
        show ep4 juliaphone_008 with d
        julia "Halanki... tumhe kuch din lag gaye!"
        show ep4 juliaphone_009 with d
        simon "Tum toh mujhe jaanti hi ho. Ekdam perfect gentleman." (what_italic=True)
        show ep4 juliaphone_007 with d
        julia "Oh, haan. Bilkul."
        show ep4 juliaphone_010 with d
        julia "*Giggle.*"
        show ep4 juliaphone_011 with d
        julia "Toh bolo, kya chal raha hai?"
        show ep4 juliaphone_012 with d
        simon "Main bas yahin soch raha tha... pichli baar jab hum mile the, uske baad se hume baat karne ka mauka hi nahi mila." (what_italic=True)
        show ep4 juliaphone_013 with d
        julia "*Whispers.* Main bhi uske baare mein kitni baar soch rahi thi."
        show ep4 juliaphone_014 with d
        julia "Main chahti hu ki hum dobara mile."
        show ep4 juliaphone_015 with d
        simon "Tumne toh mere dil ki baat keh di!" (what_italic=True)
        simon "Aaj lunch ka kya plan hai?" (what_italic=True)
        show ep4 juliaphone_016 with d
        julia "Lunch date? Sunne mein toh bahut mazedaar lag raha hai!"
        show ep4 juliaphone_017 with d
        simon "Wese, ye koi proper date nahi hai... main bas kuch khane ke liye bahar jana chahta tha."
        show ep4 juliaphone_018 with d
        julia "Theek hai, Twinkle Toes!"
        julia "Mujhe address bhej do, main wahan milungi!"
        show ep4 juliaphone_019 with d
        julia "Vaise, sab theek toh hai na?"
        julia "Tumhari awaaz thodi alag lag rahi hai."
        stop music fadeout 3.0
        show ep4 juliaphone_020 with d
        simon "Arre, aisi koi baat nahi hai. Jaldi milte hain, Julia."
        julia "Bye!" (what_italic=True)
    else:
        play sound cell_phone_ring volume 0.5
        show ep4 juliaphone_021 with d
        simon "(Mujhe lag raha hai pichli baar cheezein theek se khatam nahi hui thi.)"
        stop sound fadeout 1
        show ep4 juliaphone_022 with d
        play music whole_hearted fadein 3 volume 0.35
        julia "Oh! Hey, tum."
        show ep4 juliaphone_023 with d
        simon "Hey, Julia. Kaisi ho tum?" (what_italic=True)
        show ep4 juliaphone_024 with d
        julia "Theek hu. Tum batao?"
        show ep4 juliaphone_025 with d
        simon "Pichli baar jab hum mile the, toh kuch ajeeb sa ho gaya tha."
        simon "Toh main soch raha tha ki kya tum aaj mere sath lunch pe chalogi taaki hum is baare mein baat kar sakein."
        show ep4 juliaphone_026 with d
        julia "Oh... mujhe laga tha tum ab mujhe dekhna bhi nahi chahte..."
        julia "Chalo, chodo us baat ko."
        show ep4 juliaphone_027 with d
        julia "Main zaroor chalungi. Tumhare dimaag mein koi jagah hai?"
        show ep4 juliaphone_028 with d
        simon "Main tumhe text kar dunga." (what_italic=True)
        show ep4 juliaphone_029 with d
        julia "Par tumne mere sawaal ka jawab nahi diya. Kaisi tabiyat hai tumhari?"
        show ep4 juliaphone_030 with d
        simon "Main theek hu. Jab milenge tab saari details bata dunga."
        stop music fadeout 3.0
        simon "Wahin milte hain."
        julia "Milte hain!" (what_italic=True)
    $ debug_other_path()
    jump ep4_04_julialunch