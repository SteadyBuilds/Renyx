label ep1_23_roadtrip_sue:
    show ep1 wed_simonhome_sue_princess with long_fade
    sue "Aakhirkar aa hi gaye, princess?"
    simon "Yaar, subah-subah kitni jaldi hai!"
    sue "Baitho andar."
    show ep1 wed_simonhome_sue_coffee with d
    sue "Yeh lo. Main tumhare liye coffee le aayi thi."
    menu:
        "Thanks"(True):
            simon "Thanks, Sue."
            sue "Iske paise mat dena."
            $ points_sue += 1
        "*Chup chaap*":
            pass
    sue "... Bas giraana mat."
    play sound car_start volume 0.2
    show ep1 wed_suecar_sue_so with wiperight
    play music reckless volume 0.15
    sue "Toh..."
    sue "Aunty aur tumhari mom friends hain, right?"
    show ep1 wed_suecar_simon_mom with d
    simon "Haan, bas mujhe yeh nahi pata ki dono kaise mili thi."
    simon "Mom ne zyada kuch nahi bataya, par unki dosti itni toh achhi hogi hi ki tumhari aunty ne mujhe job de di."
    show ep1 wed_suecar_sue_susan with d
    sue "Aunty Susan ke baare mein kisi ko kuch nahi pata."
    show ep1 wed_suecar_simon_speaks with d
    simon "Tumhe bhi nahi?"
    show ep1 wed_suecar_sue_speaks with d
    sue "Mujhe bhi nahi, aur yeh baat mujhe pagal kar deti hai."
    show ep1 wed_suecar_simon_speaks with d
    simon "Mujhe laga tum dono kaafi close ho."
    show ep1 wed_suecar_sue_speaks with d
    sue "Hum hain."
    sue "... Shayad."
    show ep1 wed_suecar_simon_what with d
    simon "Toh phir tum kya jaan na chahti ho?"
    show ep1 wed_suecar_sue_herdeal with d
    sue "Main yeh jaan na chahti hu ki uska chakkar kya hai."
    sue "Woh kuch chhupa rahi hai. Mujhe samajh aa raha hai."
    show ep1 wed_suecar_simon_speaks with d
    simon "Tum usse seedhe pooch kyun nahi leti?"
    show ep1 wed_suecar_sue_freak with d
    sue "Aur kya bolu? Ki aunty, mujhe lagta hai aap kuch ajeeb ho, kya chhupa rahi ho?"
    show ep1 wed_suecar_simon_alternative with d
    simon "Achha. Toh koi aur tarika hai kya?"
    sue "Aunty koi khuli kitaab nahi hai."
    show ep1 wed_suecar_sue_driving with d
    menu:
        "Tell her about the magazine"(True):
            show ep1 wed_suecar_simon_speaks with d
            simon "Maine use ek business magazine ke cover pe dekha tha."
            show ep1 wed_suecar_sue_speaks with d
            sue "Susan Auntie?"
            show ep1 wed_suecar_simon_speaks with d
            simon "Haan. Wo ek purani magazine thi jo mujhe college ki library mein mili thi."
            show ep1 wed_suecar_sue_speaks with d
            sue "Aur uske baare mein kya likha tha?"
            show ep1 wed_suecar_simon_speaks with d
            simon "Sach kahun toh, kuch khaas nahi."
            simon "Par mere dost ne kaha tha ki wo magazine is shehar ke ameer aur influential logon mein kaafi famous hai."
            $ ep1_told_sue_magazine = True
            $ player_choice("ep1_told_sue_magazine:true")
            $ points_sue += 1
        "Use mat batana":
            $ player_choice("ep1_told_sue_magazine:false")
    show ep1 wed_suecar_sue_speaks with d
    sue "Mujhe bas itna pata hai ki usne apna business zero se khada kiya hai."
    sue "Khud apne dum par."
    show ep1 wed_suecar_simon_speaks with d
    stop music fadeout 2
    simon "Wo tumhare dad ki taraf se hai ya mom ki taraf se?"
    show ep1 wed_suecar_sue_speaks with d
    sue "Kisi ki taraf se nahi."
    play music iguana_americana fadein 2 volume 0.2
    sue "Usne mere dad ke bhai, Uncle Charlie se shaadi ki thi."
    sue "1 saal pehle wo guzar gaye."
    sue "Ek car crash mein."
    show ep1 wed_suecar_sue_sad with d
    sue "Hum dono kaafi close the."
    sue "Jab main choti thi toh aksar unke ghar hi rehti thi."
    show ep1 wed_suecar_sue_sad2 with d
    sue "Lagta hai isiliye wo abhi tak mujhe apne paas rakhti hai."
    show ep1 wed_suecar_sue_sad3 with d
    sue "Hum dono ko hi uski yaad dilate hain."
    show ep1 wed_suecar_simon_looksatsue with d
    simon "(Whoa. Achanak se ye bilkul alag insaan jaisi lagne lagi hai!)"
    show ep1 wed_suecar_sue_sentimental with d
    sue "Tum kya ghoor rahe ho?!"
    sue "Maine bas wo bataya jo tum jaanna chahte the. Zyada emotional hone ki zaroorat nahi hai."
    show ep1 wed_suecar_sue_reason with d
    sue "Aur suno, main ye sab tumhe kisi wajah se bata rahi hu."
    simon "Oh. Aisa kyun?"
    show ep1 wed_suecar_sue_keepaneye with d
    sue "Main chahti hu ki tum uspe thoda dhyan rakho."
    simon "Aur kiske liye dekhna hai exactly?"
    show ep1 wed_suecar_sue_strange with d
    sue "Pata nahi. Kuch bhi ajeeb sa."
    show ep1 wed_suecar_sue_keepaneye with d
    sue "Bas koi bewakoofi mat karna."
    stop music fadeout 2
    sue "Agar use pata chal gaya na, toh tum samajh lo gaye kaam se."
    jump ep1_24_bhfr