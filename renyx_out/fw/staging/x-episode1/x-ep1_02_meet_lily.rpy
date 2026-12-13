label ep1_02_meet_lily:
    play sound alarm_clock
    show ep1 mon_simonhome_outside_morning with None
    stop music
    p "Wapas asliyat mein aate hain."
    stop sound
    play music lighter_times volume 0.8
    show ep1 mon_simonhome_in_building with fade
    p "Main abhi apne naye room mein shift hua hu."
    show ep1 mon_simonhome_simon_inbed with fade
    p "Kal raat meri yahan pehli raat thi."
    p "Yaar, mujhe apna purana bed bahut yaad aa raha hai..."
    p "Main yahan college ke liye aaya hu aur apna kharcha chalane ke liye part-time job bhi mil gayi hai."
    p "Agli hafte se classes start hain, aur aaj hi mujhe apne naye boss se milna hai."
    show ep1 mon_simonhome_simon_gettingup with d
    p "Lagta hai mujhe apna introduction thoda practice kar lena chahiye."
    show ep1 mon_simonhome_simon_naming with d
    p "Hi, main hu..."
    if renpy.variant('web') and (renpy.variant('touch') or renpy.variant('mobile')) and (
            preferences.fullscreen or is_iOSWeb_cache) or is_macWeb_cache:
        $ name = "Simon"
        $ persistent.name = name
        jump ep1_02_meet_lily_afternaming
    else:
        menu:
            "Kya aap apne character ka naam select karna chahte hain?"
            "Haan, main apna naam khud select karunga":
                label ep1_02_meet_lily_naming:
                    $ name = renpy.input(_("What is your name?"), length=32, screen = "inputname")
                    $ name = name.strip()
                    $ persistent.name = name
                    if name == "":
                        jump ep1_02_meet_lily_naming
                    else:
                        jump ep1_02_meet_lily_afternaming
            "Nahi, default name hi theek hai":
                $ name = "Simon"
                $ persistent.name = name
                jump ep1_02_meet_lily_afternaming
screen inputname(prompt):
    style_prefix "inputname"

    if ask_name_input_name:
        add 'black_screen'
    vbox:
        xalign 0.5
        spacing 10
        pos 0.5, gui.input_name_prompt_y_pos
        xsize gui.dialogue_width
        text prompt style "inputname_prompt" xalign 0.5
        frame:
            padding (50, 12, 50, 8)
            xalign 0.5
            xminimum 567
            input value VariableInputValue("name_input_field", returnable=True) xalign 0.5 color "#ffffff" pixel_width 567
        if renpy.variant('small'):
            hbox:
                textbutton _("Use default name") action Return('Simon') xalign 0.5 xsize 600
                textbutton _("OK") action Return(name_input_field) xalign 0.5 xsize 600
        else:
            textbutton _("OK") action Return(name_input_field) xalign 0.5
            textbutton _("Use default name") action Return('Simon') xalign 0.5
style inputname_prompt is default
style inputname_prompt xalign 0.5 properties gui.text_properties("dialogue")
style inputname xalign 0.5 xmaximum gui.dialogue_width
style inputname_button is default properties gui.button_properties("choice_button")
style inputname_button_text is default properties gui.button_text_properties("choice_button")
label ep1_02_meet_lily_afternaming:
    simon "Main [name] hu."
    show ep1 mon_simonhome_simon_named with d
    simon "Toh aaj mere paas karne ko bas yahi kaam hai ki poore city ka ek chakkar laga lu."
    show ep1 mon_simonhome_theneighbors with fade
    simon "Shayad mujhe apne neighbours se milna chahiye."
    show ep1 mon_simonhome_thecity with d
    simon "Ya fir thoda ghoomne nikal jau."
    show ep1 mon_simonhome_thesights with fade
    simon "Wahan ka accha view dekhu."
    show ep1 mon_simonhome_beautiful with d
    simon "Dekhu toh sahi ki bahar ki duniya kitni sundar hai."
    show ep1 mon_simonhome_doorknock with d
    play sound knock_knock
    "*Knock, knock.*" (what_italic=True)
    show ep1 anim_lily_pan with d
    pause 13
    simon "(Door pe koi hai.)"
    scene ep1 mon_simonhome_simon_clothes with d
    stop music fadeout 4
    simon "(Pehle mujhe kuch pehen lena chahiye.)"
    menu:
        "Nah, this is fine"(True):
            show ep1 mon_simonhome_door_closed with wiperight
            pause 0.5
            play sound opening_door_1 volume 0.75
            show ep1 mon_simonhome_door_lily_hi with wiperight
            play music stunned_man volume 0.15
            l "Hi."
            show ep1 mon_simonhome_door_lily_oh with d
            l "Ohh..."
            show ep1 mon_simonhome_door_lily_ahem with d
            l "Umm... Ahem. Tum [name] ho na?"
            $ ep1_pantson = False
            $ player_choice("ep1_pantson:false")
        "Kapde pehno":
            play sound wearing_clothes_1
            show ep1 mon_simonhome_simon_pants with d
            simon "(Kam se kam mujhe kuch toh pehen hi lena chahiye tha.)"
            show ep1 mon_simonhome_door_closed with wiperight
            pause 0.5
            play sound opening_door_1 volume 0.75
            show ep1 mon_simonhome_door_lily_hi with wiperight
            play music stunned_man volume 0.15
            l "Hi."
            show ep1 mon_simonhome_door_lily_youresimon with d
            l "Tum [name] ho na?"
            $ ep1_pantson = True
            $ player_choice("ep1_pantson:true")
    show ep1 mon_simonhome_door_simon_me with d
    simon "Haan, main hi hu."
    show ep1 mon_simonhome_lily_phone with d
    lily "Main Lily hu. Humne phone pe baat ki thi."
    show ep1 mon_simonhome_simon_thatslily with d
    simon "(Yeh Lily hai?!)"
    show ep1 mon_simonhome_lily_hotphone with d
    simon "(Inki aawaz kitni calm aur achhi thi.)"
    simon "(Par sirf aawaz se kaise pata chale ki koi ladki hot hai ya nahi...)"
    scene ep1 mon_simonhome_lily_simon_sorry with None
    lily "Ahem. [name]?"
    simon "Ah, sorry."
    simon "Aap meri landlady hain, right?"
    show ep1 mon_simonhome_lily_thatsright with d
    lily "Haan, theek kaha."
    lily "Sorry main kal town mein nahi thi jab tum arrive hue."
    show ep1 mon_simonhome_lily_findhere with d
    lily "Mujhe umeed hai tumhe andar sab kuch comfortable laga hoga."
    show ep1 mon_simonhome_simon_answers with d
    simon "Haan, sab theek tha. Thank you."
    show ep1 mon_simonhome_lily_chauffeur with d
    lily "Mera driver theek jagah pe gaya tha tumhe pick karne?"
    show ep1 mon_simonhome_simon_mem_station with fade
    simon "(Sahi hai. Inhone train station pe apne driver ko bheja tha mujhe lane ke liye.)"
    show ep1 mon_simonhome_simon_mem_keys with d
    simon "(Usne mujhe mere naye apartment ki keys di aur ekdum VIP treatment diya.)"
    simon "(Main rich toh nahi hu, par yeh aurat pakka bahut ameer lagti hain.)"
    show ep1 mon_simonhome_simon_answers with fade
    simon "Haan, gaya tha."
    show ep1 mon_simonhome_lily_chauffeur with d
    lily "Aur Susan se baat hui tumhari?"
    show ep1 mon_simonhome_simon_newboss with d
    simon "(Susan meri nayi boss hai.)"
    simon "(Inka kuch aisi setting hui hai ki Lily mujhe yahan rehne degi jab tak main Susan ke yahan kaam karunga.)"
    show ep1 mon_simonhome_simon_notyet with d
    simon "Abhi nahi. Main actually wahi jaane ka soch raha tha unse milne."
    simon "Waise bhi mall se kuch cheezein khareedni hain."
    simon "Jaise ek towel."
    show ep1 mon_simonhome_simon_towel with d
    simon "Main lana bhool gaya tha."
    show ep1 mon_simonhome_lily_isee with d
    lily "Achha."
    lily "Agar koi bhi problem ho, toh mera ghar yahan se zyada door nahi hai."
    lily "Tumhare paas mera number hai, jab mann kare call ya text kar dena."
    show ep1 mon_simonhome_simon_mrslily with d
    simon "Thank you, Lily... matlab, uh... Mrs..."
    simon "Sorry, mujhe aapka surname yaad nahi raha."
    show ep1 mon_simonhome_lily_lastname with d
    lily "Mujhe bas Lily bulao."
    lily "Mujhe apne husband ka surname use karna pasand nahi hai."
    show ep1 mon_simonhome_out_lily with fade
    menu:
        "Ask about her husband"(True):
            show ep1 mon_simonhome_m_simon_husband with d
            simon "Maine aapke husband se mulaqat nahi ki."
            simon "Kya ye jagah unki hai?"
            show ep1 mon_simonhome_m_lily_hewish with d
            lily "Hmph. Woh sochte honge."
            show ep1 mon_simonhome_m_lily_mylabor with d
            lily "Ye sab meri property hain - meri khud ki mehnat ki kamai."
            show ep1 mon_simonhome_m_simon_question with d
            simon "Toh phir woh kya kaam karte hain?"
            show ep1 mon_simonhome_m_lily_he with d
            lily "Woh..."
            lily "...Well, busy insaan hain."
            show ep1 mon_simonhome_m_simon_isee with d
            simon "Oh... samajh gaya."
            simon "(Yeah. Ye mera kaam nahi hai.)"
            show ep1 mon_simonhome_m_lily_alderson with d
            lily "Alderson."
            show ep1 mon_simonhome_m_simon_what with d
            simon "Huh?"
            show ep1 mon_simonhome_m_lily_alderson with d
            lily "Mera naam Lily Alderson hai."
            show ep1 mon_simonhome_m_lily_lily with d
            lily "Par please, tum mujhe Lily hi bulao."
            $ lily_husband = True
            $ player_choice("lily_husband:true")
        "Unke surname ke baare mein pucho":
            show ep1 mon_simonhome_m_simon_question with d
            simon "Par kya ye aapka bhi surname nahi hai?"
            simon "Mera matlab, aapki shaadi jo hui hai."
            show ep1 mon_simonhome_m_simon_unless with d
            simon "Jab tak ki..."
            show ep1 mon_simonhome_m_simon_thinks with d
            simon "(Ya toh woh mar chuke hain, ya phir unka divorce hone wala hai.)"
            simon "(Chahe jo ho, ye topic nikal ke maine bahut bada raita faila diya.)"
            show ep1 mon_simonhome_m_simon_sorry with d
            simon "Sorry. Yeh mera kaam nahi hai."
            show ep1 mon_simonhome_m_lily_itsfine with d
            lily "Koi baat nahi."
            lily "Aur tum theek keh rahe ho. Ye mera surname bhi hai."
            show ep1 mon_simonhome_m_lily_lily with d
            lily "Lily Alderson."
            $ lily_husband = True
            $ player_choice("lily_husband:true")
        "Zyada sawaal na puchna hi behtar tha.":
            show ep1 mon_simonhome_m_simon_fine with d
            simon "Oh. Samajh gaya."
            $ player_choice("lily_husband:false")
    show ep1 mon_simonhome_lily_somewhere with d
    lily "Waise, tumne hi toh kaha tha na ki tumhe kahin jaana hai?"
    show ep1 mon_simonhome_simon_forgot with d
    simon "Sahi hai! Main toh bhul hi gaya tha!"
    show ep1 mon_simonhome_lily_comeback with d
    lily "Wapas aake mujhe batana agar kuch chahiye ho toh."
    lily "Par wahi baat, mujhe Lily bulana."
    if choice_made("lily_husband"):
        menu:
            "Usko Mrs. Alderson bulao":
                show ep1 mon_simonhome_simon_lily with d
                simon "Thank you, Mrs. Alderson."
                show ep1 mon_simonhome_lily_itslily with d
                lily "Maine abhi kya bola?"
                lily "Sirf Lily."
                $ callsher_lily = False
                $ player_choice("callsher_lily:false")
            "Call her Lily"(True):
                show ep1 mon_simonhome_simon_lily with d
                simon "Thank you, Lily."
                $ callsher_lily = True
                $ player_choice("callsher_lily:true")
                $ points_lily += 1
    else:
        show ep1 mon_simonhome_simon_lily with d
        simon "Thank you, Lily!"
        $ player_choice("callsher_lily:true")
        $ callsher_lily = True
    show ep1 mon_simonhome_lily_mall_bus with d
    lily "Agar mall ja rahe ho, toh bus se jaana chahiye."
    lily "Bus stop bas yahin raste pe hai."
    show ep1 mon_simonhome_lily_toohot with d
    lily "Tum shayad chal ke bhi pohonch sakte ho, par bahar garmi itni hai ki koshish bhi mat karna."
    if chose("ep1_pantson"):
        stop music fadeout 4.0
    show ep1 mon_simonhome_simon_thanksagain with d
    simon "Samajh gaya. Thanks again!"
    simon "Baad mein milte hain."
    if not chose("ep1_pantson"):
        show ep1 mon_simonhome_lily_nopants with None
        stop music
        lily "Tum sach mein aise hi bahar jaane wale ho kya?"
        show ep1 mon_simonhome_simon_ohshit with d
        simon "Oh, shit. Yeh toh kaand ho jata!"
        simon "Thank you, Lily!"
        play sound opening_door_1
        show ep1 mon_simonhome_enters with d
        pause
        show ep1 mon_simonhome_leaves with d
        pause
    show ep1 mon_simonhome_malltime with d
    simon "(Sahi hai. Ab mall chalne ka time ho gaya hai.)"
    jump ep1_03_bus_stop
return