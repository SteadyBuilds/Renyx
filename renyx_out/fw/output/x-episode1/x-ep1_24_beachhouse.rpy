label ep1_24_bhfr:
    show ep1 wed_beach_sue_here with long_fade
    sue "Hum aa gaye."
    play sound open_car_door volume 0.6
    show ep1 wed_beach_sue_the_beach_house with d
    sue "Beach House."
    play sound keys_jangling volume 0.6
    show ep1 wed_beach_sue_takethese with d
    play music boom volume 0.15
    sue "Yahan."
    sue "Yeh lo."
    simon "Tum andar nahi aa rahi ho kya?"
    show ep1 wed_beach_sue_keepeye with d
    sue "Main yahin ruk kar nazar rakhti hu."
    show ep1 wed_beach_simon_behere with d
    simon "Nazar rakhti hu? Humhe wahan andar nahi jana tha kya?"
    show ep1 wed_beach_sue_suitcase with d
    sue "Hum theek hain. Usne mujhe apna bag lene ko bola hai."
    sue "Andar jaate hi tumhe dikh jayega."
    simon "Toh phir tum khud kyun nahi kar leti yeh?"
    show ep1 wed_beach_sue_bitching with d
    sue "Zyada bakwas mat karo."
    sue "Main nahi chahti ki Susan mujhe unke ghar mein aas-paas dekhe."
    show ep1 wed_beach_simon_getcaught with d
    simon "Agar main pakda gaya toh?"
    show ep1 wed_beach_sue_younew with d
    sue "Toh keh dena ki tum rasta bhul gaye kyunki tum pehli baar andar aaye ho."
    simon "Theek hai."
    show ep1 wed_beach_simon_betterbe with d
    simon "Par iske badle mujhe kuch milna bhi chahiye."
    show ep1 wed_beach_sue_justgo with d
    sue "Chup chaap andar jao."
    simon "Yaar, theek hai."
    if renpy.emscripten:
        jump ep1_25_sue_beach
    else:
        jump ep1_fr_bh