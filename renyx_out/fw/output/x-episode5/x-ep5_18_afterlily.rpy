label ep5_18_afterlily:
play music sprawling fadein 5 volume 0.45
show ep5 afterlily_001 with wipeleft
simon "(Kitna time barbaad ho gaya yaar.)"
simon "(Chalo kam se kam apartment ki key toh wapas kar di maine.)"
simon "(Ab is jhanjhat se azaad hu.)"
show ep5 afterlily_002 with d
simon "(Par Emily ki key abhi bhi mere paas hai.)"
simon "(Woh thodi pagal hai... par agar sach mein use mere past ke baare mein pata hai...)"
simon "(Shayad uske apartment mein mere purane dinon ke kuch clues mil jayein.)"
show ep5 afterlily_003 with wipeup
simon "(Best idea toh nahi hai, par ek baar try karne mein kya jata hai.)"
show ep5 afterlily_004 with wipedown
play sound lock2 volume 0.7
simon "(Bas yahi umeed hai ki woh wahan na ho.)"
simon "(Waise is baar main use surprise dunga.)"
simon "(Ye change achha rahega.)"
play sound opening_door_1 volume 0.7
show ep5 afterlily_005 with d
simon "(Lagta hai aaj nahi hai woh.)"
simon "(Toh Emily, yahan aur k-kya chhupa rakha hai tumne?)"
play sound door volume 0.7
show ep5 afterlily_006 with d
simon "(Hmmmm...)"
simon "(Mere liye ek aur gift hai kya yeh?)"
show ep5 afterlily_007 with d
simon "(Ek towel, thode kapde... aur ek note.)"
show ep5 afterlily_008 with d
simon "(\"Party mein maze karna.\")"
simon "(Kaunsi party? Kya yeh aaj raat wali party ki baat kar rahi hai?)"
simon "(Ya us charity ball ke baare mein?)"
show ep5 afterlily_009 with d
simon "(Um... Woh toh ek masked party hai. Uske liye thodi na degi ye kapde mujhe.)"
simon "(Mujhe lagta hai...)"
show ep5 afterlily_010 with d
simon "(Par use kaise pata hoga aaj raat ki party ke baare mein?)"
simon "(Aaahh... Kitni mysterious ho tum, Emily.)"
stop music fadeout 10
show ep5 afterlily_011 with d
simon "(Par sath hi sath...)"
simon "(Main yahan aaram se naha kar apne kapde change kar sakta hu, kisi ko pareshan kiye bina.)"
simon "(Baat aayi toh...) dekhte hain."
if chose("ep4_livingsituation_julia"):
    show ep5 afterlily_012 with d
    simon "Hey, Julia!"
    show ep5 afterlily_013 with d
    julia "Hello, tum!" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Main puchna chahta tha ki kya main apna saaman thodi der aur tumhare yahan chhod sakta hu?"
    show ep5 afterlily_013 with d
    julia "Bilkul! Maine sab kuch achhe se chhupa diya hai taaki meri mom ko pata na chale." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Par kal ki party ke liye mujhe apna bag chahiye hoga."
    show ep5 afterlily_014 with d
    julia "Agar tum kaho toh main kal tumhe de dungi, Twinkle Toes!" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Thanks."
    simon "Baad mein party mein milte hain."
elif chose("ep4_livingsituation_chloe"):
    show ep5 afterlily_012 with d
    simon "Hey, Chloe!"
    show ep5 afterlily_013 with d
    chloe "Hey!" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Main puchna chahta tha ki kya main apna saaman thodi der aur tumhare yahan chhod sakta hu?"
    show ep5 afterlily_014 with d
    chloe "Bilkul! Koi problem nahi hai." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Par kal ki party ke liye mujhe apna bag chahiye hoga."
    show ep5 afterlily_014 with d
    chloe "Toh phir main kal tumhe la kar de dungi!" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Thanks."
    show ep5 afterlily_013 with d
    chloe "Waise, kya Dylan ne tumhe party ke baare mein bataya?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Haan, maine suna uske baare mein."
    show ep5 afterlily_014 with d
    chloe "Great! Wahan milte hain!" (what_italic=True)
elif chose("ep4_livingsituation_sue"):
    show ep5 afterlily_012 with d
    simon "Hey, Sue."
    show ep5 afterlily_016 with d
    sue "Hey, idiot. Kahan ho tum?" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Tum meri fikar kar rahi thi, hai na?"
    show ep5 afterlily_014 with d
    sue "Main bas isliye fikar kar rahi thi kyunki raat ho rahi hai, aur kisi ko toh mera room saaf karna hi padega na." (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Is baare mein main tumhe baad mein bataunga."
    simon "Maine bas ye batane ke liye call kiya tha ki main thodi der mein ek party mein ja raha hu, toh jaldi wapas nahi aa paunga."
    show ep5 afterlily_013 with d
    sue "Oh... Party, haan?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Dylan ki party hai. Main zyaada late nahi hounga."
    show ep5 afterlily_013 with d
    sue "Theek hai." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Please, mera saaman mat fekna."
    show ep5 afterlily_012 with d
    simon "Mujhe kal ki party ke liye apna bag chahiye."
    show ep5 afterlily_013 with d
    sue "Sochti hu is baare mein." (what_italic=True)
    sue "Agar maine ise phenka nahi, toh shayad kal tumhara bag la sakti hu." (what_italic=True)
    show ep5 afterlily_017 with d
    simon "Thanks."
    sue "Milte hain jaldi, [name]." (what_italic=True)
elif chose("ep4_livingsituation_here"):
    show ep5 afterlily_017 with d
    simon "Hi, Alyssa!"
    show ep5 afterlily_014 with d
    alyssa "Hi, [name]!" (what_italic=True)
    alyssa "College kaisa chal raha hai?" (what_italic=True)
    show ep5 afterlily_015 with d
    simon "Sab badhiya chal raha hai."
    simon "Maine actually yeh batane ke liye call kiya tha ki main thodi der mein ek party mein ja raha hu."
    show ep5 afterlily_012 with d
    simon "Dylan ki party hai, toh pata nahi wapas aane mein kitna time lage."
    show ep5 afterlily_013 with d
    alyssa "Oh, mujhe batane ke liye thanks!" (what_italic=True)
    alyssa "Tension mat lo, main tumhara saaman sambhal lungi." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Mujhe kal ki party ke liye apna bag chahiye hoga."
    show ep5 afterlily_014 with d
    alyssa "Agar tum kaho toh main kal de jaungi." (what_italic=True)
    show ep5 afterlily_018 with d
    simon "Thanks."
    show ep5 afterlily_014 with d
    alyssa "Bas kisi pange mein mat padna, okay?" (what_italic=True)
    show ep5 afterlily_019 with d
    simon "Haha. Try karunga ki na padu."
    show ep5 afterlily_014 with d
    alyssa "Chalo, baad mein milti hu!" (what_italic=True)
    show ep5 afterlily_020 with d
    simon "Milte hain."
else:
    show ep5 afterlily_012 with d
    simon "Hey, bro."
    show ep5 afterlily_013 with d
    dylan "Mere bhai! Kahan hai tum?" (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Bas thoda saaman sort kar raha tha."
    simon "Mujhe puchna tha ki kya main apna saaman thodi der aur tumhare yahan rakh sakta hu kya."
    show ep5 afterlily_014 with d
    dylan "Bilkul, bro! Tum aur tumhara saaman mere ghar pe hamesha ke liye invited hai." (what_italic=True)
    show ep5 afterlily_012 with d
    simon "Par mujhe kal ke party ke liye apna bag chahiye hoga."
    show ep5 afterlily_014 with d
    dylan "Main kal tumhe laake de dunga, bro!" (what_italic=True)
    show ep5 afterlily_018 with d
    simon "Thanks."
    simon "Party mein milte hain baad mein."
$ debug_other_path()
show ep5 afterlily_021 with d
simon "(Yeh toh ho gaya.)"
show ep5 afterlily_022 with d
simon "(Ab tumhari baari hai...)"
simon "(Emily ko sach mein meri pasand pata hai.)"
simon "(Agli baar jab milenge, use kaafi kuch explain karna padega.)"
show ep5 afterlily_023 with wipedown
simon "(Party mein chalne ka time ho gaya hai.)"
jump ep5_19_fratparty