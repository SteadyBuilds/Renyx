label ep1_21_wakeup_sue:
    stop music fadeout 2
    play sound morning_birds fadein 1
    show ep1 wed_simonhome_morning with longest_dissolve
    pause
    show ep1 wed_simonhome_voice with long_fade
    play sound knock_knock
    pause 0.5
    sue_secret "[name]..."
    simon "Huh?"
    sue_secret "[name]..."
    show ep1 wed_simonhome_simonlooks with Dissolve(1.5)
    simon "(Koi mera naam le raha hai...)"
    simon "(... Susan jaisi awaaz lag rahi hai.)"
    sue_secret "Utth ja, idiot!" (what_bold=True)
    simon "(Ye kya bakwas hai?!)"
    show ep1 wed_simonhome_simonup with d
    menu:
        "Who is it?"(True):
            sue "Main Sue hu."
            sue "Dressing kar le. Chalne ka time ho gaya hai!"
        "Chup kar!":
            sue_secret "..."
            sue_secret "Bas door khol."
    play sound opening_door_1
    show ep1 wed_simonhome_sue with d
    play music morning_rise volume 0.25
    simon "Sue?!"
    simon "(Yeh bolti bhi hai!)"
    simon "(Aur iski awaaz bilkul Susan jaisi hai!)"
    simon "(... Ajeeb baat hai.)"
    show ep1 wed_simonhome_sue_auntie with d
    sue "Chal, Susan aunty ke paas tumhare liye ek kaam hai."
    menu:
        "Aunty bolne pe iski taang kheecho":
            simon "(Auntie, hain? Theek hai. Haha.)"
        "Ignore it"(True):
            $ points_sue += 1
    show ep1 wed_simonhome_sue_silent with d
    simon "Kya isne mujhe pehle se batane ke liye nahi bola tha?"
    show ep1 wed_simonhome_sue_speaks with d
    sue "Yeh samajh le ki mera yahan aana hi tumhara pehle se batana hai."
    simon "(Kitni bitch hai!)"
    show ep1 wed_simonhome_sue_trip with d
    sue "Apna saaman le le. Hum ek chote se trip pe ja rahe hain."
    simon "Trip? Par mujhe raat tak waapas aana hoga."
    show ep1 wed_simonhome_sue_angry with d
    sue "Tumhe kya lagta hai mere paas aur koi kaam nahi hai?"
    sue "Puri umeed hai hum tab tak waapas aa jayenge."
    show ep1 wed_simonhome_sue_silent with d
    simon "Theek hai phir..."
    show ep1 wed_simonhome_whereto with d
    simon "Hum kahan ja rahe hain?"
    sue "Beach House."
    show ep1 wed_simonhome_bhouse with d
    simon "Ek beach house?"
    show ep1 wed_simonhome_sue_beachhouse with d
    sue "Koi aam beach house nahi. The Beach House."
    sue "Yeh Susan Aunty ka hai."
    sue "Unhe wahan se kuch mangwana hai."
    show ep1 wed_simonhome_needyou with d
    simon "Matlab, unhe tumse kuch mangwana hai."
    show ep1 wed_simonhome_youcoming with d
    sue "Tum abhi hamare liye hi kaam karte ho, zyada smart banne ki zaroorat nahi."
    sue "Toh tum mere sath chal rahe ho."
    show ep1 wed_simonhome_gotit with d
    simon "Theek hai. Samajh gaya."
    simon "Problem yeh hai... ki main abhi utha hu."
    show ep1 wed_simonhome_sue_leaving with d
    sue "Haan, haan. Tumhare liye raste mein coffee le lenge."
    sue "Main niche wait kar rahi hu."
    stop music fadeout 4
    sue "Zyaada time mat lagana."
    jump ep1_22_chloe_call