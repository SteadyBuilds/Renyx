label ep5_20_beerpong:
play music the_comeback fadein 3 volume 0.4
show ep5 beerpong_001 with wipeleft
dylan "Ab tum ek chote se anjaan freshman jaise nahi lag rahe ho."
show ep5 beerpong_002 with d
dylan "Chalo. Beer pong shuru hone wala hoga, aur main tumhari aisi-taisi karne ke liye ready hu!"
simon "Woh toh waqt batayega!"
show ep5 beerpong_003 with d
simon "Par ruko. Humare partners kaun hone wale hain?"
show ep5 beerpong_004 with d
dylan "Huh?"
show ep5 beerpong_005 with d
simon "Partners? Kya isme do-do ki teams nahi hoti?"
show ep5 beerpong_006 with d
dylan "Main pehle Chloe se mila tha. Woh mere sath khel sakti hai."
dylan "Ab yeh tum par hai ki tum apna partner dhundo."
dylan "Julia kesi rahegi?"
show ep5 beerpong_007 with vpunch
simon "Julia?!"
simon "Sahi hai! Main use pool ke paas akele chhod aaya tha!"
show ep5 beerpong_008 with d
simon "Hey! Tum kahan ho?"
simon "Mujhe ek professional table tennis partner chahiye."
show ep5 beerpong_009 with d
julia "Main pool ke paas hu."
simon "Mere sath khelne aaogi?" (what_italic=True)
julia "Kya mujhe nasha karane ki koshish kar rahe ho, Twinkle Toes? Main abhi 19 ki hu."
show ep5 beerpong_003 with d
simon "(Sahi hai. Risk lena theek nahi hoga...)"
simon "Julia mana kar rahi hai."
show ep5 beerpong_002 with d
dylan "Toh fir main Chloe ko bolunga ki woh kisi aur friend ko le aaye."
show ep5 beerpong_010 with d
dylan "Competition shuru hone wala hai! Hume ek judge chahiye!" (what_bold=True)
show ep5 beerpong_011 with d
sue "Main banungi ref."
show ep5 beerpong_012 with d
simon "Sue, tum yahan kya kar rahi ho?"
if chose("ep4_susanhome_suespy1") or chose("ep4_susanhome_suespy2"):
    show ep5 beerpong_013 with d
    sue "Main tumse baat nahi kar rahi, idiot."
    show ep5 beerpong_014 with d
    simon "Sue, tum abhi bhi mujhse gussa ho kya?"
    simon "Kya hum is baare mein aage nahi badh sakte?"
    show ep5 beerpong_013 with d
    sue "Well, main bhi is university mein tumhare sath fassi hui hu."
    sue "Toh phir dekhte hain."
    sue "Pata nahi? Shayad tum jeet gaye toh tumhari situation thodi improve ho jaye."
else:
    show ep5 beerpong_015 with d
    sue "Yaad hai maine kya kaha tha ki main abhi bhi soch rahi hu kaunsa college join karu?"
    sue "Last mein, maine Minerva Bay mein hi rehne ka decide kiya."
$ debug_other_path()
show ep5 beerpong_016 with d
simon "Achha laga tum yahin ruk rahi ho."
simon "Hum dono ko ek-dusri ke sath abhi aur bhi bahut time spend karne ko milega."
show ep5 beerpong_017 with d
sue "Yakeen maano, main toh bilkul nahi chahti aisa ho."
sue "Actually, agar tum mujhe hallways mein dikho bhi, toh better hai aise act karna jaise tum mujhe jaante tak nahi."
sue "Mujhe sabse kam jis cheez ki zarurat hai woh hai ek sad sa puppy dog mere peeche peeche ghoome."
if chose("ep2_sue_stop"):
    show ep5 beerpong_018 with d
    simon "Theek hai. Agar tum chahti ho toh hum chupke se milte rahenge."
show ep5 beerpong_015 with d
sue "Bas khud pe thoda control rakho."
show ep5 beerpong_018_1 with d
simon "Toh phir, tum yahan aayi hi kyun ho?"
show ep5 beerpong_019 with d
sue "Party hai. Sab log yahin hain."
sue "Tumhare bewakoof dost bhi yahin hain."
show ep5 beerpong_020 with d
chloe "Hum aa gaye!"
show ep5 beerpong_021 with d
alyssa "Hey, [name]!"
alyssa "Mujhe yakeen hi nahi ho raha hum teeno finally kuch sath mein kar pa rahe hain!"
show ep5 beerpong_022 with d
sue "Ab match shuru hoga!"
sue "Main beer pour karti hu."
if not chose("ep2_sue_stop") and chose("ep3_sat_chloesex_remove_clothes") and chose("ep4_alyssasex_take_the_step"):
    show ep5 beerpong_023 with d
    simon "(Yeh kya bakwas hai...)"
    simon "(Yeh sab yahan hain... ek hi time pe!)"
    show ep5 beerpong_024 with d
    dylan "Bro, kya chal raha hai?"
    dylan "Tumne kisi bhoot ko dekh liya kya?"
    show ep5 beerpong_025 with d
    simon "In sab ko ek-dusri ke baare mein kaise pata hai?"
    show ep5 beerpong_024 with d
    dylan "Pata nahi, yaar. Party hai. Poora shehar yahan aaya hua hai."
    show ep5 beerpong_026 with d
    dylan "Relax kar. Aisa thodi hai ki tumne sabke sath kuch kiya hai."
    simon "Us baare mein...</s"
    show ep5 beerpong_027 with d
    dylan "Kya tumne sach mein sabke sath kiya hai?!"
    simon "Thoda dheere bol, Dylan!"
    dylan "Bhai, mujhe bhi apne secrets sikha de."
else:
    show ep5 beerpong_028 with d
    simon "(Ye sab yahan hain... ek sath!)"
    show ep5 beerpong_029 with d
    dylan "Bhai, kya chal raha hai?"
    dylan "Kya tumne abhi koi bhoot dekh liya?"
    show ep5 beerpong_025 with d
    simon "Ye sab ek dusre ko kaise jante hain?"
    show ep5 beerpong_029 with d
    dylan "Pata nahi, yaar. Party hai. Poora shehar yahan hai."
$ debug_other_path()
show ep5 beerpong_030 with d
sue "Hum game khelenge ya poori raat aise hi khade hokar idhar-udhar ki baatein karte rahenge?"
show ep5 beerpong_031 with d
dylan "Hmm..."
show ep5 beerpong_032 with d
alyssa "Toh phir partners ban jayein?"
simon "Chalo unko hara dete hain!"
show ep5 beerpong_033 with d
sue "Game shuru karte hain!"
play music anything_you_want fadein 2 volume 0.37
show ep5 beerpong_034 with vpunch
pause 1.0
show ep5 beerpong_035 with d
chloe "Kya chal raha hai, Dylan?"
chloe "Tum theek ho na?"
dylan "[name] ko lagta hai wahi king hai." (what_bold=True)
dylan "Chalo iski band bajate hain." (what_bold=True)
show ep5 beerpong_036 with d
chloe "Tumhari team mein ekdum sahi insaan hai."
chloe "Table tennis ka pura khel math ka hai."
chloe "Is mamle mein mujhe koi nahi hara sakta."
show ep5 beerpong_037 with d
pause 1.0
show ep5 beerpong_038 with d
pause 1.0
show ep5 beerpong_039 with d
pause 1.0
show ep5 beerpong_040 with d
pause 1.0
show ep5 beerpong_041 with d
pause 1.0
show ep5 beerpong_042 with d
simon "Mujhe laga tha tum drink nahi karti ho."
alyssa "Main thoda bohot kar leti hu, bas party ki wajah se."
play sound ball_bouncing_1
show ep5 beerpong_043 with d
alyssa "Oh no!"
show ep5 beerpong_044 with d
simon "Tension mat lo, hum wapas cover kar lenge."
show ep5 beerpong_045 with d
dylan "Sab log yehi kehte hain, right?" (what_bold=True)
dylan "Game mein bad luck, toh love mein good luck." (what_bold=True)
show ep5 beerpong_046 with d
chloe "Mujhe lagta hai tumne ulta bol diya."
dylan "Tum kis side par ho?" (what_bold=True)
show ep5 beerpong_047 with d
chloe "Jeetne waali side par!"
show ep5 beerpong_038 with d
pause
show ep5 beerpong_048 with d
pause 0.75
show ep5 beerpong_048_1 with d
pause 0.75
show ep5 beerpong_048_2 with d
pause 0.75
show ep5 beerpong_048_3 with d
pause 1.0
show ep5 beerpong_049 with d
simon "Aur main yeh soch raha tha ki tumhe khelna hi nahi aata, Dylan!"
simon "Tum sach mein acting karne mein expert ho."
show ep5 beerpong_050 with d
dylan "Sirf main hi nahi kar raha yahan sabhi acting." (what_bold=True)
show ep5 beerpong_051 with d
simon "Bro, tum kis baare mein baat kar rahe ho?"
show ep5 beerpong_052 with d
dylan "Mujhe idea hi nahi tha ki tum itne popular ho." (what_bold=True)
dylan "Jaisa scene lag raha hai, tumhe dekh kar lagta nahi ki tumhe set hone ke liye meri help chahiye thi." (what_bold=True)
play sound ball_bouncing_2 volume 0.7
show ep5 beerpong_053 with d
chloe "Dylan! Agar tumne aisi harkat ki toh woh humein pakad lenge!"
stop sound fadeout 2
show ep5 beerpong_054 with d
chloe "Tum dono ke beech chal kya raha hai?"
show ep5 beerpong_055 with d
dylan "Kuch nahi, Chloe..." (what_bold=True)
show ep5 beerpong_056 with d
alyssa "Tumhare aur Dylan ke beech kya chal raha hai?"
show ep5 beerpong_057 with d
simon "Mujhe nahi pata."
simon "Chalo ab game par focus karte hain. Hum haar rahe hain."
show ep5 beerpong_058 with d
pause 1.0
show ep5 beerpong_059 with d
pause 1.0
show ep5 beerpong_060 with d
dylan "Tumhare aur [name] ke beech kaisa chal raha hai?" (what_bold=True)
play sound ball_bouncing_3 volume 0.7
show ep5 beerpong_061 with d
chloe "Dekho tumne kya karwa diya, Dylan!"
dylan "Isme meri kya galti hai?" (what_bold=True)
stop sound fadeout 2
show ep5 beerpong_062 with d
pause 1.0
show ep5 beerpong_040_1 with d
pause 1.0
show ep5 beerpong_063 with d
alyssa "Score barabar ho gaya hai."
simon "Dylan ko is baar miss karna padega."
show ep5 beerpong_064 with d
dylan "Main miss nahi karunga. Kar hi nahi sakta." (what_bold=True)
chloe "Apne nerves calm rakho, Dylan. Tum ye kar sakte ho!"
play sound ball_bouncing_4 volume 0.7
show ep5 beerpong_065 with d
dylan "Shit! Ab hum haarne wale hain!" (what_bold=True)
stop sound fadeout 2
show ep5 beerpong_066 with d
chloe "Par [name] fir bhi miss kar sakta hai."
show ep5 beerpong_067 with d
simon "(Mujhe Dylan ko ye wala jeetne dena chahiye...)"
simon "(Use itna saara attention milke khushi hoti.)"
simon "(Par main bhi jeetna chahta hu.)"
menu:
    "Miss on purpose"(True):
        $ save("ep5_beerpong_miss_the_ball_on_purpose")
        $ points_dylan += 1
        play sound ball_bouncing_1 volume 0.7
        show ep5 beerpong_068 with d
        alyssa "Oh no!"
        show ep5 beerpong_069 with d
        dylan "Please miss mat karna." (what_bold=True)
        show ep5 beerpong_070 with d
        chloe "Bas mujhe dhyan lagane do."
        show ep5 beerpong_071 with vpunch
        pause 1.0
        show ep5 beerpong_072 with d
        sue "Winners hain: Dylan aur Chloe!"
        sue "Losers ke liye punishment kya hai?"
        dylan "Dono ke liye special drinks!" (what_bold=True)
        show ep5 beerpong_073 with d
        simon "Tumhe isse koi problem toh nahi?"
        alyssa "Main... umm..."
        alyssa "Kya hum koi aur punishment kar sakte hain?"
        show ep5 beerpong_074 with vpunch
        dylan "Punishment matlab punishment hoti hai!" (what_bold=True)
        chloe "Dylan, use akela chhod do!"
        show ep5 beerpong_075 with d
        alyssa "Sorry, guys. Mujhe lagta hai mujhe jana chahiye..."
        show ep5 beerpong_076 with d
        sue "Agar woh nahi chahti, toh [name] ko dono drinks peene padenge."
        show ep5 beerpong_077 with d
        pause 0.75
        show ep5 beerpong_078 with d
        dylan "Bas zyada mat peena, theek hai?" (what_bold=True)
        dylan "Pichli baar zyada accha nahi raha tha." (what_bold=True)
        show ep5 beerpong_079 with d
        simon "Dekho kaun bol raha hai."
        show ep5 beerpong_080 with d
        pause 1.0
    "Jeetne ki koshish karo":
        $ save("ep5_beerpong_hit_the_ball")
        show ep5 beerpong_081 with vpunch
        alyssa "Hum jeet gaye! Great job, [name]!"
        show ep5 beerpong_082 with d
        pause 1.0
        show ep5 beerpong_083 with d
        sue "Winners hain: [name] aur Alyssa."
        sue "Losers ke liye kya punishment hai?"
        show ep5 beerpong_084 with d
        simon "Unhe... umm..."
        simon "Woh, uh..."
        show ep5 beerpong_083 with d
        sue "Jab tum log decide nahi kar pa rahe, toh punishment main fix karungi!"
        show ep5 beerpong_085 with vpunch
        sue "Unhe kiss karna padega!"
        sue "... Ya phir unhe do shots lene padenge."
        show ep5 beerpong_086 with d
        dylan "Tum kya karna chahti ho, Chloe?" (what_bold=True)
        chloe "Sorry, Dylan."
        show ep5 beerpong_087 with d
        pause 1.0
        show ep5 beerpong_082 with d
        pause 1.0
        show ep5 beerpong_088 with d
        pause 1.0
$ debug_other_path()
stop music fadeout 3
jump ep5_21_maddylan