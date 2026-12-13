label ep1_18_tue_susan:
    show ep1 tue_mall_entrance with long_fade
    simon "(Dylan ki help ki wajah se, main Susan ke sath meeting ke liye time pe pohonch gaya hu.)"
    show ep1 tue_mall_susan with fade
    play music lessons_learned fadein 2 volume 0.25
    menu:
        "Hi, Susan":
            pass
        "Hey, boss"(True):
            show ep1 tue_mall_hiboss with d
            susan "Hello, [name]."
            $ points_susan += 1
    show ep1 tue_mall_susanearly with d
    susan "Achha hai. Tum time se pehle aa gaye."
    show ep1 tue_mall_susandelivery with d
    susan "Mujhe chaahiye ki tum ye samaan is address pe pahuncha do."
    show ep1 tue_mall_susanearly with d
    susan "Wahan jao, ghanti bajao, box do, aur seedhe wapas aa jao."
    susan "Bas itna hi karna hai."
    susan "Parking lot mein ek cycle hai, tum use use kar sakte ho."
    susan "Koi question hai?"
    show ep1 tue_mall_susansilent with d
    menu:
        "What am I delivering?"(True):
            show ep1 tue_mall_susananswer with d
            susan "Hum yahan kapde bechte hain, [name]. Tum aur kya bhejoge?"
            simon "(Sahi hai, ye sawal maine khud hi bulaya tha.)"
        "Customer kaun hai?":
            show ep1 tue_mall_susananswer with d
            susan "Uska naam box pe likha hai, address ke theek upar."
            simon "Oh, right."
        "Nahi":
            pass
    show ep1 tue_mall_susanearly with d
    susan "Tum cycle apne paas rakh sakte ho, bas jab bhi delivery ho, use kaam pe le aana."
    simon "Thanks."
    stop music fadeout 2
    show ep1 tue_mall_simonbike_wonder with fade
    simon "(Delivery boy, haan?)"
    simon "(Soch raha hu customer hot hogi ya nahi.)"
    jump ep1_19_sexy_customer