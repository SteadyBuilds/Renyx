label ep2_03b_memories:
    play music different_kind_of_love volume 0.2 fadein 3
    show ep2 thu_photos_doing with medium_fade
    simon "(Main ye sab kya kar raha hu?)"
    show ep2 thu_photos_dylan with d
    simon "(Lagta hai kal raat ke baad main poori tarah theek nahi ho paaya.)"
    simon "(Pata nahi Dylan abhi kaisa feel kar raha hoga.)"
    show ep2 thu_photos_right with d
    simon "(Sahi hai... Dylan!)"
    play sound phone_ringing volume 0.5
    show ep2 thu_photos_pickup with medium_dissolve
    simon "(Chal na, phone utha.)"
    show ep2 thu_photos_weird with d
    simon "(Achanak se ye ajeeb sa feel kahan se hone laga?)"
    simon "(Yaad hai mujhe ki main wahan gaya tha.)"
    simon "(Par uske baad sab kuch dhundla ho gaya.)"
    stop sound
    show ep2 thu_photos_nothing with d
    simon "(Phone nahi utha raha hai.)"
    simon "(Mujhe tension leni chahiye kya?)"
    show ep2 thu_photos_notexts with d
    simon "(Uska koi message bhi nahi aaya...)"
    show ep2 thu_photos_pictures with d
    simon "(Ruko! Ye saari pictures kahan se aa gayi?)"
    if not chose('red_drink'):
        show ep2 thu_photos_blue_pic1 with medium_dissolve
        simon "(Ye wahi time hai jab maine wo ajeeb drink pi thi.)"
        simon "(Uske baad ka mujhe barely kuch yaad hai.)"
        show ep2 thu_photos_blue_pic2 with None
        simon "(Mujhe bilkul yaad nahi ki maine aisa kuch kiya tha.)"
        show ep2 thu_photos_blue_pic3 with None
        simon "(Lagta hai wahan maine limit cross kar di thi.)"
        show ep2 thu_photos_blue_pic4 with None
        simon "(Ya shayad nahi!)"
    else:
        show ep2 thu_photos_red_pic1 with d
        simon "(Ye drink pine ke theek baad ki baat hai.)"
        simon "(Hehe. Devilla ke boobs kaafi mast hain.)"
        show ep2 thu_photos_red_pic2 with None
        simon "(Oh, usne mujhe dekh liya!)"
        show ep2 thu_photos_red_pic3 with None
        simon "(Mujhe laga tha use koi problem nahi hogi agar main dekhunga toh.)"
        show ep2 thu_photos_red_pic4 with None
        simon "(Aur sach mein koi problem nahi thi!)"
    show ep2 thu_photos_pic5 with None
    simon "(Oh, shit. Aur main toh sab theek se handle kar raha tha.)"
    simon "(Tabhi sochu mere sir mein itna dard kyun hai.)"
    show ep2 thu_photos_pic6 with None
    simon "(Oh...)"
    simon "(Ye baat aur clear ho gayi.)"
    show ep2 thu_photos_pic7 with None
    simon "(Main aisi offer ko mana nahi kar sakta tha.)"
    simon "(Lagta hai main tab tak peeta raha jab tak main behosh nahi ho gaya.)"
    simon "(Par Dylan to theek lag raha hai.)"
    show ep2 thu_photos_pic8 with None
    simon "(Kya woh theek tha...?)"
    show ep2 thu_photos_pic9 with None
    simon "(Oh, okay. Woh sach mein bilkul theek hai.)"
    simon "(Isne bhi zabardast party ki hogi. Shayad isliye ye phone nahi utha raha.)"
    stop music fadeout 3
    show ep2 thu_photos_sleep with medium_dissolve
    simon "(Kaash mere accident se pehle ki yaadein bhi itni aasani se waapis aa jaati...)"
    jump ep2_04_the_dance