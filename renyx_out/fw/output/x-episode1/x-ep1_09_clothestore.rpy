default susan_question1 = False
default susan_question2 = False
default susan_question3 = False
label ep1_09_clothestore:
    hide screen cellphone
    hide screen FR2_Mall
    show ep1 mon_mall_simon_walking with fade
    simon "(Socha nahi tha ki aaj ka din itna zyadatar busy aur lambaa nikalega...)"
    simon "(Par ab lagta hai ki Susan ke store jaakar usse baat karne ka time aa gaya hai.)"
    show ep1 mon_mall_simon_walking2 with d
    simon "(Yahan zyadatar ladkiyon ke kapde hi bikte hain.)"
    simon "(Pata nahi ye mere liye kis tarah ka kaam soch kar baithi hai.)"
    play sound door_shop_bell
    show ep1 mon_clothestore_empty with fade
    simon "(Susan kahin nazar nahi aa rahi.)"
    show ep1 mon_clothestore_lookaround with d
    simon "(Lagta hai thoda idhar-udhar dekhna padega.)"
    show ep1 mon_clothestore_sees_sue with d
    stop music fadeout 2
    simon "(Ruko. Ye wahi ladki hai na jo pehle mili thi?)"
    simon "(Ye yahan kya kar rahi hai?)"
    show ep1 mon_clothestore_sue_sees_you with d
    simon "(Shit! Isne mujhe dekh liya!)"
    menu:
        "Say hello"(True):
            simon "Umm... Hello?"
            $ ep1_said_hi_sue = True
            $ player_choice("ep1_said_hi_sue:true")
        "Kuch mat kaho":
            $ player_choice("ep1_said_hi_sue:false")
    show ep1 mon_clothestore_sue_looksaway with d
    play sound door_shop_bell_leftear volume 0.5
    ep1_clothestore_girl "..."
    play music lessons_learned fadein 2 volume 0.25
    show ep1 anim_susan_pan with d
    pause 14
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Chalo bhi, Sue. Is ladke ke sath thoda acche se pesh aao."
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "(Ye Susan hai. Photo dekh kar pehchan gaya main.)"
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Hi, tum hi [name] ho na? Main Susan hu, aur ye Sue hai."
    show ep1 mon_clothestore_susan_angry with d
    simon "(Wow, kya Sue iski beti -)"
    show ep1 mon_clothestore_susan_angry_talks with d
    susan "Aur nahi, ye meri beti NAHI hai!"
    show ep1 mon_clothestore_susan_angry with d
    simon "(Shit! Maine ye zorr se bol diya kya?!)"
    show ep1 mon_clothestore_susan_pointsatsue with d
    susan "Sue meri bhanji hai."
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "M-Main [name] hu."
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Haan, mujhe pata hai."
    show ep1 mon_fanservice_susan1 with d
    susan "Aur tum jaldi aa gaye ho."
    simon "Mujhe apne room ke liye thoda saaman lena tha, isliye socha ki kaam shuru karne se pehle aapse milta chalun."
    susan "Achha."
    susan "Sahi kiya."
    susan "Kam se kam isse lagta hai ki tum kaam ko seriously le rahe ho."
    susan "Bahut achhe!"
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "(Dhyan se, Susan. Agar aise hi chalti rahi toh apne baare mein kuch zyada hi bata dogi.)"
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Mujhe samjhana padega ki is job mein kya kya karna hoga."
    show ep1 mon_fanservice_susan3 with d
    susan "Pehle toh ye ki tum mere liye kaam karoge."
    susan "Is store ke liye nahi."
    simon "Samajh gaya."
    susan "Maine Lily se pehle hi sab kuch baat kar li hai, toh tumhe rent ki tension lene ki koi zaroorat nahi hai."
    simon "(Ye dost hain ya kya scene hai?)"
    show ep1 mon_fanservice_susan2 with d
    susan "Aur haan, tumhare liye koi fix schedule nahi hoga."
    show ep1 mon_fanservice_susan4 with d
    susan "Tumhe bas mere kuch deliveries complete karne ke liye free rehna hoga, theek hai?"
    susan "Sabse important baat ye hai: mujhe in deliveries ke liye koi aisa banda chahiye jispe main bharosa kar saku."
    susan "Aur tumhari mom ne kaha tha ki tumhe yahan settle hone mein thodi help chahiye hogi."
    susan "Toh mujhe lagta hai tum is job ke liye bilkul perfect ho."
    show ep1 mon_clothestore_susan_b_question with d
    susan "Koi question hai?"
    label ep1_09_clothestore_questions:
        show ep1 mon_clothestore_susan_b with d
        menu:
            "When do I start?"(True) if not chose_skip_debug('susan_question1'):
                simon "Toh main kab se shuru karu?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "Tension mat lo. Jab bhi mujhe zaroorat hogi, main tumhe text kar dungi."
                show ep1 mon_clothestore_susan_b_talks2 with d
                susan "Waise, koi aisi emergency wali baat nahi hogi. Bas kabhi-kabhi apna phone check kar liya karna."
                $ susan_question1 = True
                jump ep1_09_clothestore_questions
            "So, this job is paying for my rent?"(True) if not chose_skip_debug('susan_question2'):
                simon "Toh aapke liye kaam karne se mera rent nikal jayega? Yahi na?"
                show ep1 mon_clothestore_susan_b_talks2 with d
                susan "Haan. Tumhe rent ki tension nahi leni padegi. Plus, delivery ke hisab se main tumhe thoda bonus bhi de sakti hu."
                $ susan_question2 = True
                jump ep1_09_clothestore_questions
            "How do you know my mother?"(True) if not chose_skip_debug('susan_question3'):
                simon "Aap aur meri mom ek-dusre ko kaise janti hain?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "Hum wahan dost the jahan tum pehle rehte the."
                susan "Phir ek din, main yahan shift ho gayi."
                show ep1 mon_clothestore_susan_b with d
                simon "Toh ab tum dono dost nahi ho kya?"
                show ep1 mon_clothestore_susan_b_complicated with d
                susan "Baat thodi lambi aur uljhi hui hai..."
                show ep1 mon_clothestore_susan_b with d
                simon "Mere father ke baare mein kya? Kya tum unhe bhi jaanti thi?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "Milee toh hum the, par ye nahi keh sakti ki main unhe achhi tarah jaanti thi."
                show ep1 mon_clothestore_susan_b with d
                simon "(Wahi toh, hum dono ka same haal hai...)"
                show ep1 mon_clothestore_susan_b_surprised with d
                simon "Is picture mein tum hi ho na?"
                show ep1 mon_clothestore_susan_b_photo_talks with d
                susan "Ye tumhe kahan se mili?"
                show ep1 mon_clothestore_susan_b_photo with d
                simon "Ye mujhe meri mom ne di thi taaki main tumhe pehchan sakun."
                simon "Unhone bataya tha ki tum social media par nahi ho, isliye tumhari koi photo dhoondna bahut mushkil tha."
                show ep1 mon_clothestore_susan_b_photo_talks with d
                susan "Acha."
                susan "Ye bahut purani photo hai."
                show ep1 mon_clothestore_susan_b_photo with d
                simon "Us photo ke doosre hisse mein kaun tha? Kya woh meri Mom thi?"
                show ep1 mon_clothestore_susan_b_photo_asks with d
                susan "Kya tumne unse ye sawal nahi poochha?"
                show ep1 mon_clothestore_susan_b_photo with d
                simon "Maine nahi poochha tha."
                show ep1 mon_clothestore_susan_b_photo_asks with d
                susan "Mujhe lagta hai yehi behtar hoga ki tum ye baat unhi se suno."
                $ susan_question3 = True
                jump ep1_09_clothestore_questions
            "Aur koi sawal nahi":
                simon "Samajh gaya."
    show ep1 mon_clothestore_susan_b_sueworks with d
    susan "Aur haan, aakhri baat, Sue bhi mere liye hi kaam karti hai."
    show ep1 mon_clothestore_susan_b_suelooks with d
    sue "..."
    susan "Toh agar kabhi zaroorat padi, toh tum dono ko sath mein kaam karna pad sakta hai."
    show ep1 mon_clothestore_susan_b with d
    simon "Samajh gaya. Chalo, ab mujhe chalna chahiye."
    simon "Tum dono se milkar achha laga."
    show ep1 mon_clothestore_susan_b_talks with d
    susan "Same here."
    stop music fadeout 4
    show ep1 mon_clothestore_simonleaves with d
    pause
    jump ep1_10_home_afterstore