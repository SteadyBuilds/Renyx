label ep1_07_cafe:
    hide screen cellphone
    stop music fadeout 4
    play music punch_1_2_original volume 0.15
    play sound door_shop_bell volume 0.75
    show ep1 mon_cafe_alyssa_dance1 with fade
    a "Ek..."
    show ep1 mon_cafe_alyssa_dance2 with dissolve
    a "Do..."
    show ep1 mon_cafe_alyssa_dance3 with dissolve
    a "Teen..."
    show ep1 mon_cafe_alyssa_dance4 with dissolve
    a "Chaaron..."
    stop music
    show ep1 mon_cafe_alyssa_dance5 with vpunch
    a "!!!" (what_bold=True)
    show ep1 mon_cafe_alyssa_shy with dissolve
    a "Please batao tumne kuch nahi dekha."
    menu:
        "See what?"(True):
            stop music fadeout 2
            prot "Kya nahi dekha?"
            prot "Maine toh kisi ko dance karte hue ya kuch aur karte hue nahi dekha."
            show ep1 mon_cafe_alyssa_shy_good with dissolve
            a "Achha hai, warna kitna awkward ho jata!"
            $ points_alyssa += 1
            $ alyssa_cafe_dance_joke = True
        "Tumhara matlab us dance routine se hai?":
            stop music fadeout 2
            prot "Tumhare moves kaafi achhe hain!"
            a "Uhh... Thanks, lagta hai..."
            show ep1 mon_cafe_alyssa_shy_bad with dissolve
            a "Well, ye sach mein embarrassing hai..."
            $ alyssa_cafe_dance_joke = False
    show ep1 mon_cafe_alyssa_greet with dissolve
    play music cafe_de_philosophie volume 0.12
    a "Anyway! MoonBucks Café mein tumhara swagat hai!"
    alyssa "Mera naam Alyssa hai, aur aaj main tumhari barista rahungi."
    alyssa "Toh bolo, tumhare liye kya laau?"
    show ep1 mon_cafe_alyssa_wait with dissolve
    prot "Actually, main is town mein naya hu, toh socha ek acchi si coffee peene aa jaun..."
    show ep1 mon_cafe_alyssa_menu with dissolve
    alyssa "Oh! Toh kya tum hamara menu dekhna chahte ho?"
    prot "Sahi rahega."
    show ep1 mon_cafe_alyssa_walk with dissolve
    alyssa "Main abhi aayi."
    show ep1 mon_cafe_simon_menu with dissolve
    prot "Umm... Mujhe samajh nahi aa raha inmein se kiska kya matlab hai..."
    show ep1 mon_cafe_simon_menu_affogato with dissolve
    prot "Mera matlab, ye affogato aakhir hota kya hai?"
    show ep1 mon_cafe_alyssa_explain with dissolve
    alyssa "Ye vanilla ice cream ke upar espresso ka ek shot daal kar banta hai."
    show ep1 mon_cafe_simon_menu_affogato with dissolve
    prot "Ice cream? Sach mein?"
    show ep1 mon_cafe_alyssa_explain_wonder with dissolve
    alyssa "Hmm... Shayad ye tumhare taste ka nahi hai."
    show ep1 mon_cafe_alyssa_explain_idea with dissolve
    alyssa "Kya hum Americano se start karein taaki tum darein nahi, huh?"
    menu:
        "Americano it is then"(True):
            show ep1 mon_cafe_simon_menu_talks with dissolve
            prot "Sahi hai. Phir ek Americano hi sahi."
            show ep1 mon_cafe_alyssa_menu_happy with dissolve
            alyssa "Great! Main abhi tumhara order lekar aati hu."
            show ep1 mon_cafe_alyssa_makes_coffee with dissolve
            play sound pouring_a_cup_of_tea volume 0.4
            alyssa "Waise log apna Americano pack kara ke hi lete hain, par agar tum rukna chaho toh baith sakte ho."
            show ep1 mon_cafe_alyssa_back_americano with dissolve
            stop sound fadeout 0.2
            alyssa "Ye lo tumhara."
            $ ep1_cafe_americano = True
            $ player_choice("ep1_cafe_americano:true")
        "Main theek hu, thanks.":
            show ep1 mon_cafe_simon_menu_talks with dissolve
            prot "Mujhe abhi nahi chahiye, par thank you."
            prot "Mujhe coffee ke baare mein kuch nahi pata. Mujhe shayad aana hi nahi chahiye tha."
            show ep1 mon_cafe_alyssa_menu_happy with dissolve
            alyssa "Arre, ab aa hi gaye ho toh baith sakte ho."
            $ ep1_cafe_americano = False
            $ player_choice("ep1_cafe_americano:false")
    show ep1 mon_cafe_alyssa_talks with dissolve
    alyssa "Mera boss abhi aaya nahi hai, aur koi table bhi khali nahi hai."
    show ep1 mon_cafe_alyssa_listens with dissolve
    prot "Yahan hamesha aisa hi rehta hai kya?"
    prot "Kaafi khali lag raha hai."
    show ep1 mon_cafe_alyssa_talks with dissolve
    alyssa "Thodi der pehle kuch customers aaye the, jo subah coffee ke sath apna din shuru kar rahe the."
    alyssa "Lunch ke time phir rush ho jayega jab log sandwich ya kuch meetha khane aayenge."
    alyssa "Par waise roz ye ghanta mera bilkul khali rehta hai."
    show ep1 mon_cafe_alyssa_listens with dissolve
    if chose('alyssa_cafe_dance_joke'):
        prot "Toh kya ye wohi time hai jab tum woh sab karti ho jo maine dekha nahi?"
    else:
        prot "Kya tab tum apne dance moves ki practice karti ho?"
    show ep1 mon_cafe_alyssa_moves with dissolve
    alyssa "Jab kuch khaas gaane bajte hain na, toh meri body apne aap move karne lagti hai!"
    alyssa "Aur haan, jab koi nahi hota toh mujhe apne naachne ke moves practice karna pasand hai."
    menu:
        "Sorry for ruining your moment"(True):
            prot "Disturb karne ke liye sorry!"
            show ep1 mon_cafe_alyssa_happy with dissolve
            alyssa "Nah, sab theek hai! Aisa thodi hai ki mujhe stage ka koi darr hai ya kuch."
            alyssa "Tumne bas mujhe thoda unprepared pakad liya."
            alyssa "Aur waise bhi ye public place hai. Sorry bolne ki koi zaroorat nahi hai."
            $ points_alyssa += 1
        "Mujhe accha laga ki mujhe ek jhalak dekhne ko mili.":
            prot "Achha laga ki mujhe ek jhalak dekhne ko mil gayi."
            show ep1 mon_cafe_alyssa_happy with dissolve
            alyssa "Public mein dance karne ka yahi nateeja milta hai."
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "Ab jab tumhe meri shauq ke baare mein pata chal hi gaya hai, toh yehi fair hoga ki tum bhi apne baare mein kuch batao."
    alyssa "Tumne kaha tha na ki tumne abhi shift kiya hai yahan?"
    show ep1 mon_fanservice_alyssa1 with dissolve
    prot "Haan, main college ke liye aaya hu."
    alyssa "Oh, aur college kaisa chal raha hai?"
    prot "Classes toh agle hafte se shuru hongi, isliye abhi kuch keh nahi sakta."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Ruko. Tum kehte ho ki tum naye ho yahan, par kitne naye ho exactly?"
    show ep1 mon_cafe_simon_answer with dissolve
    prot "Main kal hi aaya hu. Mera saara samaan bhi set nahi hua hai."
    prot "Waise kehne ko toh bas ek bag kapde hain mere paas."
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "Aur ye gadha towel laana hi bhool gaya."
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Guess karo is Mr. Idiot ne naye ghar aate hi sabse pehle kya kiya?"
    show ep1 mon_cafe_alyssa_happy_shower with dissolve
    alyssa "Usne shower liya."
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "Maine shower liya."
    show ep1 mon_cafe_alyssa_happy_laughs with dissolve
    alyssa "Hahaha. Badi silly mistake hai."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Ruko, toh phir tumne apne aap ko kaise sukhaya?"
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Well..."
    show ep1 mon_simonhome_int_drying with fade
    prot "Main second floor pe rehta hu, aur mere room mein ek window hai."
    prot "Sach batau toh is shehar mein hawa sach mein bahut tez chalti hai!"
    show ep1 mon_cafe_alyssa_happy_laughs with fade
    alyssa "Oho!"
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "Kya tumhare paas padosi nahi hain?"
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "Hian, par mujhe nahi lagta kisi ne mujhe dekha hoga. Maine saari lights off kar rakhi thi."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Kya tumhe kisi padosi se ek extra towel maangne ka khayaal nahi aaya?"
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Well..."
    show ep1 mon_cafe_simon_ontable_dumbidea with dissolve
    prot "Shayad meri landlady meri help kar sakti thi."
    prot "Par mujhe nahi lagta woh help karne ke liye taiyar hoti agar main uske darwaze par naked pahonch jata."
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "Mujhe bhi nahi lagta."
    show ep1 mon_cafe_simon_ontable_wait with dissolve
    prot "Ruko, ab tumhe mere baare mein utni embarrassing cheezein pata hain jitni mujhe tumhare baare mein nahi pata!"
    show ep1 mon_cafe_alyssa_happy_tease with dissolve
    alyssa "Yehi saza milti hai jab koi kisi ladki ke private moment mein achanak ghus aaye!"
    show ep1 mon_cafe_simon_ontable_yousaidit with dissolve
    prot "Tumne hi abhi bola ki ye public place hai..."
    show ep1 mon_cafe_alyssa_happy_tease2 with dissolve
    alyssa "Relax karo. Main bas mazaak kar rahi hu!"
    show ep1 mon_cafe_alyssa_happy_out with dissolve
    alyssa "Main public mein dance karne ki aadi hu."
    show ep1 mon_cafe_alyssa_legs with dissolve:
        yalign 0.0
    alyssa "Bas yahan nahi, of course."
    show ep1 mon_cafe_alyssa_legs:
        subpixel True
        yalign 0.0
        linear 3.0 yalign 1.0
    menu:
        "Comment on her great shape"(True):
            prot "Tumhare legs sach mein kaafi achhe hain uske liye."
            show ep1 mon_cafe_alyssa_legs:
                subpixel True
                yalign 1.0
                linear 3.0 yalign 0.0
            prot "Tum bilkul professional dancer lagti ho."
            show ep1 mon_cafe_alyssa_happy_out with dissolve
            alyssa "Woh isliye kyunki main hu!"
            alyssa "Matlab, ek dum professional toh nahi, par maine logon ke saamne dance kiya hai."
            $ ep1_compliment_alyssa = True
        "Kuch mat kaho.":
            pass
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Main ek dance team ka hissa hu."
    alyssa "Hum log kabhi-kabhi performances bhi karte hain."
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Sunne mein mazeedaar lag raha hai."
    show ep1 mon_cafe_alyssa_invitation with dissolve
    alyssa "Tumhe pata hai? Tumhe kisi din aana chahiye!"
    alyssa "Hum har Thursday raat ko dance classes rakhte hain."
    alyssa "Agar tumhe pasand ho toh main tumhe poora town bhi ghumaa sakti hu."
    alyssa "Usi din meri classes bhi hoti hain, agar tum aana chaho toh."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Shayad mujhe isse shuru karna chahiye tha, par kya tumhe dance karna pasand hai?"
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Uh... Nahi, utna khaas nahi."
    prot "Haan par Dance Dance Supreme mein meri game achhi hai."
    show ep1 mon_fanservice_alyssa2 with dissolve
    alyssa "Yeh kya hai?"
    prot "Oh, bas ek video game hai."
    alyssa "Dance karne ke baare mein?"
    prot "Haan. Tumhe bhi zaroor try karna chahiye!"
    show ep1 mon_cafe_alyssa_deal with dissolve
    alyssa "Main kar sakti hu..."
    alyssa "Agar tum mere studio mein kam se kam ek dance class ke liye haan keh do toh."
    menu:
        "Deal"(True):
            show ep1 mon_cafe_alyssa_deal_happy with dissolve
            prot "Done."
            alyssa "Okay. Phir Thursday night milte hain!"
            $ ep1_joindance = True
            $ player_choice("ep1_joindance:true")
        "Main sochunga is baare mein":
            show ep1 mon_cafe_alyssa_deal_think with dissolve
            prot "Mujhe sochna padega is baare mein."
            prot "Par kya pata."
            show ep1 mon_cafe_alyssa_invitation_question with dissolve
            alyssa "Decision lo toh mujhe batana."
            alyssa "Tumhe pata hai mujhe kahan dhoondhna hai!"
            $ ep1_joindance = False
            $ player_choice("ep1_joindance:false")
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    stop music fadeout 2
    prot "Sahi hai. Ab nikalna padega."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Maine tumhara naam nahi poocha!"
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Oh, sorry! [name] hai."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Tumse milkar achha laga, [name]."
    play music fly_that_kite volume 0.2
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Mujhe bhi milke achha laga."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Baad mein milte hain."
    play sound door_shop_bell
    $ went_cafe = True
    jump ep1_05_mall_fr