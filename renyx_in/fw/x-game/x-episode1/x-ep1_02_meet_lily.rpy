label ep1_02_meet_lily:
    play sound alarm_clock
    show ep1 mon_simonhome_outside_morning with None
    stop music
    p "Back to reality."
    stop sound
    play music lighter_times volume 0.8
    show ep1 mon_simonhome_in_building with fade
    p "I just moved into my new place."
    show ep1 mon_simonhome_simon_inbed with fade
    p "Last night was my first night sleeping here."
    p "Man, I miss my old bed..."
    p "I came here for college and got a part-time job to support myself."
    p "Classes start next week, and later today I'll be meeting my new boss."
    show ep1 mon_simonhome_simon_gettingup with d
    p "Perhaps I should practice introducing myself."
    show ep1 mon_simonhome_simon_naming with d
    p "Hi, I'm..."
    if renpy.variant('web') and (renpy.variant('touch') or renpy.variant('mobile')) and (
            preferences.fullscreen or is_iOSWeb_cache) or is_macWeb_cache:
        $ name = "Simon"
        $ persistent.name = name
        jump ep1_02_meet_lily_afternaming
    else:
        menu:
            "Would you like to choose your character's name?"
            "Yes, I'll choose my name":
                label ep1_02_meet_lily_naming:
                    $ name = renpy.input(_("What is your name?"), length=32, screen = "inputname")
                    $ name = name.strip()
                    $ persistent.name = name
                    if name == "":
                        jump ep1_02_meet_lily_naming
                    else:
                        jump ep1_02_meet_lily_afternaming
            "No, use the default name":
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
    simon "I'm [name]."
    show ep1 mon_simonhome_simon_named with d
    simon "Well, the only thing for me to do today is take a tour of the big city."
    show ep1 mon_simonhome_theneighbors with fade
    simon "Maybe I should introduce myself to my neighbors."
    show ep1 mon_simonhome_thecity with d
    simon "Or go sightseeing perhaps."
    show ep1 mon_simonhome_thesights with fade
    simon "Take in a nice view."
    show ep1 mon_simonhome_beautiful with d
    simon "See just how beautiful the world is out there."
    show ep1 mon_simonhome_doorknock with d
    play sound knock_knock
    "*Knock, knock.*" (what_italic=True)
    show ep1 anim_lily_pan with d
    pause 13
    simon "(Someone's at the door.)"
    scene ep1 mon_simonhome_simon_clothes with d
    stop music fadeout 4
    simon "(Maybe I should put on some pants first.)"
    menu:
        "Nah, this is fine"(True):
            show ep1 mon_simonhome_door_closed with wiperight
            pause 0.5
            play sound opening_door_1 volume 0.75
            show ep1 mon_simonhome_door_lily_hi with wiperight
            play music stunned_man volume 0.15
            l "Hi."
            show ep1 mon_simonhome_door_lily_oh with d
            l "Oh dear..."
            show ep1 mon_simonhome_door_lily_ahem with d
            l "Umm... *Ahem.* You're [name], right?"
            $ ep1_pantson = False
            $ player_choice("ep1_pantson:false")
        "Put on pants":
            play sound wearing_clothes_1
            show ep1 mon_simonhome_simon_pants with d
            simon "(At least let me put some pants on.)"
            show ep1 mon_simonhome_door_closed with wiperight
            pause 0.5
            play sound opening_door_1 volume 0.75
            show ep1 mon_simonhome_door_lily_hi with wiperight
            play music stunned_man volume 0.15
            l "Hi."
            show ep1 mon_simonhome_door_lily_youresimon with d
            l "You must be [name]."
            $ ep1_pantson = True
            $ player_choice("ep1_pantson:true")
    show ep1 mon_simonhome_door_simon_me with d
    simon "Yep, that's me."
    show ep1 mon_simonhome_lily_phone with d
    lily "I'm Lily. We spoke on the phone a few times."
    show ep1 mon_simonhome_simon_thatslily with d
    simon "(She's Lily?!)"
    show ep1 mon_simonhome_lily_hotphone with d
    simon "(She had such a mellow voice.)"
    simon "(But it's so hard to tell if a woman is hot or not by her voice alone...)"
    scene ep1 mon_simonhome_lily_simon_sorry with None
    lily "*Ahem.* [name]?"
    simon "Ah, sorry."
    simon "You're my landlady, right?"
    show ep1 mon_simonhome_lily_thatsright with d
    lily "That's right."
    lily "Sorry I wasn't in town yesterday to greet you when you arrived."
    show ep1 mon_simonhome_lily_findhere with d
    lily "I hope you've found everything to your liking in there."
    show ep1 mon_simonhome_simon_answers with d
    simon "I did. Thank you."
    show ep1 mon_simonhome_lily_chauffeur with d
    lily "Did our chauffeur come to the right place to pick you up?"
    show ep1 mon_simonhome_simon_mem_station with fade
    simon "(Right. She had her driver pick me up at the train station.)"
    show ep1 mon_simonhome_simon_mem_keys with d
    simon "(He handed me the keys to my new apartment and treated me like a king.)"
    simon "(I'm certainly not rich, but this lady must be loaded.)"
    show ep1 mon_simonhome_simon_answers with fade
    simon "He did, yes."
    show ep1 mon_simonhome_lily_chauffeur with d
    lily "And have you spoken with Susan yet?"
    show ep1 mon_simonhome_simon_newboss with d
    simon "(Susan's my new boss.)"
    simon "(They made some sort of arrangement where Lily will allow me to live here as long as I keep working for Susan.)"
    show ep1 mon_simonhome_simon_notyet with d
    simon "Not yet. I was actually planning on heading out and meeting her later."
    simon "I need to buy some stuff at the mall anyway."
    simon "A towel, for instance."
    show ep1 mon_simonhome_simon_towel with d
    simon "I forgot to bring one."
    show ep1 mon_simonhome_lily_isee with d
    lily "I see."
    lily "If you run into any issues, I don't live too far from here."
    lily "You have my number, so feel free to call or text whenever."
    show ep1 mon_simonhome_simon_mrslily with d
    simon "Thank you, Lily... I mean, uh... Missus..."
    simon "Sorry, I didn't catch your last name."
    show ep1 mon_simonhome_lily_lastname with d
    lily "Just call me Lily."
    lily "I don't like using my husband's last name."
    show ep1 mon_simonhome_out_lily with fade
    menu:
        "Ask about her husband"(True):
            show ep1 mon_simonhome_m_simon_husband with d
            simon "I haven't met your husband."
            simon "Is this place his?"
            show ep1 mon_simonhome_m_lily_hewish with d
            lily "Hmph. He wishes."
            show ep1 mon_simonhome_m_lily_mylabor with d
            lily "These are my properties — the fruits of my own labor."
            show ep1 mon_simonhome_m_simon_question with d
            simon "What does he do for work then?"
            show ep1 mon_simonhome_m_lily_he with d
            lily "He's..."
            lily "... Well, he's a busy man."
            show ep1 mon_simonhome_m_simon_isee with d
            simon "Oh... I see."
            simon "(Yeah. That's none of my business.)"
            show ep1 mon_simonhome_m_lily_alderson with d
            lily "Alderson."
            show ep1 mon_simonhome_m_simon_what with d
            simon "Huh?"
            show ep1 mon_simonhome_m_lily_alderson with d
            lily "It's Lily Alderson."
            show ep1 mon_simonhome_m_lily_lily with d
            lily "But, please, just call me Lily."
            $ lily_husband = True
            $ player_choice("lily_husband:true")
        "Ask her about her last name":
            show ep1 mon_simonhome_m_simon_question with d
            simon "But isn't it your last name too?"
            simon "I mean, with you being married and all."
            show ep1 mon_simonhome_m_simon_unless with d
            simon "Unless..."
            show ep1 mon_simonhome_m_simon_thinks with d
            simon "(He's either dead, or they're getting divorced.)"
            simon "(Either way, I fucked up by bringing it up.)"
            show ep1 mon_simonhome_m_simon_sorry with d
            simon "Sorry. That's none of my business."
            show ep1 mon_simonhome_m_lily_itsfine with d
            lily "It's fine."
            lily "And you're right. It's my last name too."
            show ep1 mon_simonhome_m_lily_lily with d
            lily "Lily Alderson."
            $ lily_husband = True
            $ player_choice("lily_husband:true")
        "Better not ask":
            show ep1 mon_simonhome_m_simon_fine with d
            simon "Oh. Understood."
            $ player_choice("lily_husband:false")
    show ep1 mon_simonhome_lily_somewhere with d
    lily "Anyway, didn't you say you had some place to be?"
    show ep1 mon_simonhome_simon_forgot with d
    simon "Right! I almost forgot!"
    show ep1 mon_simonhome_lily_comeback with d
    lily "Let me know if you need anything when you get back."
    lily "But, again, call me Lily."
    if choice_made("lily_husband"):
        menu:
            "Call her Mrs. Alderson":
                show ep1 mon_simonhome_simon_lily with d
                simon "Thank you, Mrs. Alderson."
                show ep1 mon_simonhome_lily_itslily with d
                lily "What did I literally just finish saying?"
                lily "It's Lily."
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
    lily "If you're headed to the mall, you should take the bus."
    lily "The bus stop is just down the street."
    show ep1 mon_simonhome_lily_toohot with d
    lily "You could probably make it there on foot, but it's way too hot out there to even try."
    if chose("ep1_pantson"):
        stop music fadeout 4.0
    show ep1 mon_simonhome_simon_thanksagain with d
    simon "Got it. Thanks again!"
    simon "See you later."
    if not chose("ep1_pantson"):
        show ep1 mon_simonhome_lily_nopants with None
        stop music
        lily "Are you really going to go out there like that?"
        show ep1 mon_simonhome_simon_ohshit with d
        simon "Oh, shit. That would've been bad!"
        simon "Thank you, Lily!"
        play sound opening_door_1
        show ep1 mon_simonhome_enters with d
        pause
        show ep1 mon_simonhome_leaves with d
        pause
    show ep1 mon_simonhome_malltime with d
    simon "(Right. Time to head to the mall.)"
    jump ep1_03_bus_stop
return