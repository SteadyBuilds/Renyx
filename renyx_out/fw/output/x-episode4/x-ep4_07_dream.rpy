label ep4_07_dream:
    play music dreamland fadein 3 volume 0.4
    show ep4 dream_001 with long_fade
    simon "(Mujhe Susan se milne jaana padega.)"
    simon "(Usne kaha tha ki use mujhse kuch baat karni hai.)"
    simon "(Ruko. Main yahan kaise pahunch gaya?)"
    show ep4 dream_002 with d
    simon "(Oh, main sapna dekh raha hu.)"
    simon "(Kya mujhe Emily dobara dikhegi?)"
    if not choice_made('red_drink'):
        play sound coming_angel volume 0.25
        show ep4 dream_002_1 with d
        simon "..."
        pause 0.5
        show ep4 dream_003_1 with d
        pause 0.5
        show ep4 dream_003 with d
        angela "Emily? Yeh Emily kaun hai?"
        show ep4 dream_004 with d
        simon "Oh! Hi, Angela."
        show ep4 dream_005 with d
        simon "Ruko, Angela?! Tum mere sapne mein kya kar rahi ho?"
        show ep4 dream_006 with d
        angela "Tum hi toh mujhe yahan bulaaye thi."
        show ep4 dream_007 with d
        simon "Kaise?"
        show ep4 dream_006_1 with d
        angela "Jab tumne woh blue drink choose ki thi..."
        angela "Woh tumhara mind hi keh raha tha ki tumhe main chahiye."
        show ep4 dream_008 with d
        simon "Sahi hai..."
        show ep4 dream_009 with d
        angela "Matlab, main tumhari soch ka roop hu, aur yeh wahi aakar hai jo maine liya hai."
        show ep4 dream_009_1 with d
        simon "Mujhe yeh roop pasand hai."
        show ep4 dream_010 with d
        simon "Agar hum sapne mein hain, toh iska matlab main kuch bhi..."
        show ep4 dream_011 with d
        simon "...jo chaahun kar sakta hu?"
        show ep4 dream_012 with d
        angela "Haan! Toh aaj hum tumhare darr ka saamna karne waale hain!"
        angela "Tumhari boss tumhara wait kar rahi hai."
        show ep4 dream_008_1 with d
        simon "Tum serious ho kya?"
        show ep4 dream_006 with d
        angela "Bilkul! Aakhirkaar, tumhari andar ki aawaz hi tumhe rasta dikha rahi hai."
        show ep4 dream_013 with d
        angela "Jao ab!"
    else:
        play sound booom
        show ep4 dream_014 with vpunch
        devilla "Aur yeh b*tch Emily kaun hai?" (what_bold=True)
        show ep4 dream_015 with d
        simon "Huh? Devilla?"
        simon "Tum yahan kya kar rahi ho?"
        show ep4 dream_016 with d
        devilla "Apne aas-paas dekho, boy." (what_bold=True)
        devilla "Tum mar gaye aur seedhe hell mein aa gaye." (what_bold=True)
        show ep4 dream_017 with d
        simon "Kya?!"
        show ep4 dream_018 with d
        simon "Hmm... Hell itna bhi bura nahi lag raha."
        show ep4 dream_019 with d
        simon "Par maine aisa kya kiya tha jo yahan pahunch gaya?"
        show ep4 dream_020 with d
        devilla "Tumne woh laal drink pi thi. Yaad hai?" (what_bold=True)
        show ep4 dream_021 with d
        devilla "Ab, gayab! Tumhari antraatma tumhe seedhe hell mein le aayi." (what_bold=True)
        show ep4 dream_022 with d
        simon "Sahi hai. Of course."
        simon "Ab agar tumhe koi problem na ho, toh main is sapne se jaldi se uth raha hu."
        show ep4 dream_023 with d
        devilla "Ruko. Tum hell mein ho." (what_bold=True)
        devilla "Tumhe yahan taqleef jhelni padegi." (what_bold=True)
        show ep4 dream_024 with d
        devilla "Jao apne boss se baat karo." (what_bold=True)
    show ep4 dream_025 with Dissolve(1)
    simon "Shit. Chalo yeh sab bhi khatam karte hain fir."
    show ep4 dream_026 with d
    simon "Hello, Susan. Main..."
    show ep4 dream_027 with d
    susan "Hi, Charlie! Bada dukh hua ki tum aaj nahi aa paye."
    show ep4 dream_028 with d
    simon "(Charlie?)"
    show ep4 dream_029 with d
    susan "Par main chahti hu tum kal yahan aao, jaise hi main usse baat karke free hoti hu."
    show ep4 dream_030 with d
    simon "(Kya yeh... mere dad ke baare mein baat kar rahi hai?)"
    show ep4 dream_031 with d
    susan "[name]?"
    show ep4 dream_032 with d
    simon "Oh. Hey."
    show ep4 dream_033 with d
    susan "Tum nange kyun ho?"
    show ep4 dream_034 with vpunch
    simon "Kya?!"
    play sound evil_laugh volume 0.5
    show ep4 dream_035 with hpunch
    pause 2
    play sound impact
    stop music
    show ep4 dream_036 with vpunch
    simon "Kya?!"
    show ep4 dream_037 with d
    simon "Ah! Bas ek sapna tha."
    jump ep4_08_susanphone