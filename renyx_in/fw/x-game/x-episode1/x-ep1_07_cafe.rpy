label ep1_07_cafe:
    hide screen cellphone
    stop music fadeout 4
    play music punch_1_2_original volume 0.15
    play sound door_shop_bell volume 0.75
    show ep1 mon_cafe_alyssa_dance1 with fade
    a "One..."
    show ep1 mon_cafe_alyssa_dance2 with dissolve
    a "Two..."
    show ep1 mon_cafe_alyssa_dance3 with dissolve
    a "Three..."
    show ep1 mon_cafe_alyssa_dance4 with dissolve
    a "Four..."
    stop music
    show ep1 mon_cafe_alyssa_dance5 with vpunch
    a "!!!" (what_bold=True)
    show ep1 mon_cafe_alyssa_shy with dissolve
    a "Please tell me you didn't see that."
    menu:
        "See what?"(True):
            stop music fadeout 2
            prot "See what?"
            prot "I saw absolutely no one dancing or anything."
            show ep1 mon_cafe_alyssa_shy_good with dissolve
            a "Good because that would have been embarrassing!"
            $ points_alyssa += 1
            $ alyssa_cafe_dance_joke = True
        "You mean the dance routine?":
            stop music fadeout 2
            prot "You've got some moves!"
            a "Uh... Thanks, I guess..."
            show ep1 mon_cafe_alyssa_shy_bad with dissolve
            a "Well, that's embarrassing..."
            $ alyssa_cafe_dance_joke = False
    show ep1 mon_cafe_alyssa_greet with dissolve
    play music cafe_de_philosophie volume 0.12
    a "Anyway! Welcome to MoonBucks Café!"
    alyssa "My name is Alyssa, and I'll be your barista today."
    alyssa "So, what can I get for you?"
    show ep1 mon_cafe_alyssa_wait with dissolve
    prot "Actually, I'm new in town, so I figured I'd stop in for a fancy cup of coffee..."
    show ep1 mon_cafe_alyssa_menu with dissolve
    alyssa "Oh! Would you like to see our menu then?"
    prot "That would be nice."
    show ep1 mon_cafe_alyssa_walk with dissolve
    alyssa "I'll be right back."
    show ep1 mon_cafe_simon_menu with dissolve
    prot "Umm... I don't know what any of this means..."
    show ep1 mon_cafe_simon_menu_affogato with dissolve
    prot "I mean, what even is an affogato?"
    show ep1 mon_cafe_alyssa_explain with dissolve
    alyssa "It's a shot of espresso poured over a scoop of vanilla ice cream."
    show ep1 mon_cafe_simon_menu_affogato with dissolve
    prot "Ice cream? Really?"
    show ep1 mon_cafe_alyssa_explain_wonder with dissolve
    alyssa "Hmm... Maybe that's not your thing."
    show ep1 mon_cafe_alyssa_explain_idea with dissolve
    alyssa "How about we start you with an americano so we don't scare you off, huh?"
    menu:
        "Americano it is then"(True):
            show ep1 mon_cafe_simon_menu_talks with dissolve
            prot "All right. One americano it is then."
            show ep1 mon_cafe_alyssa_menu_happy with dissolve
            alyssa "Great! I'll be right back with your order."
            show ep1 mon_cafe_alyssa_makes_coffee with dissolve
            play sound pouring_a_cup_of_tea volume 0.4
            alyssa "Usually people take their americanos to go, but you're welcome to stay if you'd like."
            show ep1 mon_cafe_alyssa_back_americano with dissolve
            stop sound fadeout 0.2
            alyssa "Here you are."
            $ ep1_cafe_americano = True
            $ player_choice("ep1_cafe_americano:true")
        "I'm good, thanks":
            show ep1 mon_cafe_simon_menu_talks with dissolve
            prot "I think I'll pass for now, but thank you."
            prot "I don't know the first thing about coffee. I probably shouldn't even have come."
            show ep1 mon_cafe_alyssa_menu_happy with dissolve
            alyssa "Well, you're welcome to stay now that you're here."
            $ ep1_cafe_americano = False
            $ player_choice("ep1_cafe_americano:false")
    show ep1 mon_cafe_alyssa_talks with dissolve
    alyssa "My boss isn't here yet, and we've got no other tables."
    show ep1 mon_cafe_alyssa_listens with dissolve
    prot "Is it always like this?"
    prot "Seems quite empty."
    show ep1 mon_cafe_alyssa_talks with dissolve
    alyssa "We had some customers earlier, all kick-starting the day with a cup of coffee."
    alyssa "We'll get another spike at lunch when people drop by for a sandwich or something sweet."
    alyssa "But I normally have this hour devoid of customers every day."
    show ep1 mon_cafe_alyssa_listens with dissolve
    if chose('alyssa_cafe_dance_joke'):
        prot "Is that when you do the thing I didn't see you doing?"
    else:
        prot "Is that when you practice your moves?"
    show ep1 mon_cafe_alyssa_moves with dissolve
    alyssa "My body just moves on its own when certain songs come on!"
    alyssa "And, yes, I do like to practice my dance moves when no one's around."
    menu:
        "Sorry for ruining your moment"(True):
            prot "Sorry for interrupting!"
            show ep1 mon_cafe_alyssa_happy with dissolve
            alyssa "Nah, you're good! It's not like I have stage fright or anything."
            alyssa "You just caught me off guard."
            alyssa "Plus, this is a public place. No reason to apologize."
            $ points_alyssa += 1
        "I'm glad I got a glimpse":
            prot "I'm glad I got to catch a glimpse."
            show ep1 mon_cafe_alyssa_happy with dissolve
            alyssa "That's what I get for dancing in public."
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "Now that you know some of my hobbies, it's only fair that you tell me something about yourself."
    alyssa "You said you just moved here, right?"
    show ep1 mon_fanservice_alyssa1 with dissolve
    prot "Yeah, I came for college."
    alyssa "Oh, and how's that going?"
    prot "Well, classes don't start till next week, so I don't really have an answer for that."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Wait. You say you're new in town, but just how new are you?"
    show ep1 mon_cafe_simon_answer with dissolve
    prot "I just got here yesterday. I haven't even finished unpacking."
    prot "Which is like, one bag of clothes to be fair."
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "And this idiot forgot to pack a towel."
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Guess what Mr. Idiot did right when he arrived at his new home?"
    show ep1 mon_cafe_alyssa_happy_shower with dissolve
    alyssa "He took a shower."
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "He took a shower."
    show ep1 mon_cafe_alyssa_happy_laughs with dissolve
    alyssa "Hahaha. Rookie mistake."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Wait, how did you dry off then?"
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Well..."
    show ep1 mon_simonhome_int_drying with fade
    prot "I live on the second floor, and I have a window."
    prot "Let me tell you, it sure is windy in this town!"
    show ep1 mon_cafe_alyssa_happy_laughs with fade
    alyssa "Oh my god!"
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "Don't you have any neighbors?"
    show ep1 mon_cafe_simon_ontable_dumb with dissolve
    prot "I do, but I don't think anyone saw me. I kept all the lights off."
    show ep1 mon_cafe_alyssa_happy_question3 with dissolve
    alyssa "Didn't you think about asking one of them if they had a spare towel to lend you?"
    show ep1 mon_cafe_simon_ontable_dumb2 with dissolve
    prot "Well..."
    show ep1 mon_cafe_simon_ontable_dumbidea with dissolve
    prot "My landlady might have been able to help me out."
    prot "But I don't think she'd be very keen to help if I showed up naked at her doorstep."
    show ep1 mon_cafe_alyssa_happy_question with dissolve
    alyssa "I suppose not."
    show ep1 mon_cafe_simon_ontable_wait with dissolve
    prot "Wait, now you know more embarrassing stuff about me than I know about you!"
    show ep1 mon_cafe_alyssa_happy_tease with dissolve
    alyssa "That's what you get for walking in on a girl when she's in the middle of doing something that should be kept private!"
    show ep1 mon_cafe_simon_ontable_yousaidit with dissolve
    prot "You just said this is a public place..."
    show ep1 mon_cafe_alyssa_happy_tease2 with dissolve
    alyssa "Relax. I'm just teasing!"
    show ep1 mon_cafe_alyssa_happy_out with dissolve
    alyssa "I'm used to dancing in public."
    show ep1 mon_cafe_alyssa_legs with dissolve:
        yalign 0.0
    alyssa "Just not here, of course."
    show ep1 mon_cafe_alyssa_legs:
        subpixel True
        yalign 0.0
        linear 3.0 yalign 1.0
    menu:
        "Comment on her great shape"(True):
            prot "You certainly have the legs for it."
            show ep1 mon_cafe_alyssa_legs:
                subpixel True
                yalign 1.0
                linear 3.0 yalign 0.0
            prot "You look like a professional dancer."
            show ep1 mon_cafe_alyssa_happy_out with dissolve
            alyssa "That's because I am one!"
            alyssa "Well, not a true professional, but I have danced in front of people."
            $ ep1_compliment_alyssa = True
        "Don't say anything":
            pass
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "I'm part of a dance team."
    alyssa "Sometimes we hold performances."
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Sounds fun."
    show ep1 mon_cafe_alyssa_invitation with dissolve
    alyssa "You know what? You should come sometime!"
    alyssa "We hold dance lessons every Thursday night."
    alyssa "I could even show you around town if that interests you."
    alyssa "My classes are also that day if you'd like to drop by."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Probably should have started with this, but do you like dancing?"
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Uh... No, not really."
    prot "I'm good at Dance Dance Supreme though."
    show ep1 mon_fanservice_alyssa2 with dissolve
    alyssa "What's that?"
    prot "Oh, it's just this video game."
    alyssa "About dancing?"
    prot "Yeah. You should definitely try it out!"
    show ep1 mon_cafe_alyssa_deal with dissolve
    alyssa "I could..."
    alyssa "If you say yes to at least one dance lesson at my studio."
    menu:
        "Deal"(True):
            show ep1 mon_cafe_alyssa_deal_happy with dissolve
            prot "You got it."
            alyssa "Okay. See you Thursday night then!"
            $ ep1_joindance = True
            $ player_choice("ep1_joindance:true")
        "I'll think about it":
            show ep1 mon_cafe_alyssa_deal_think with dissolve
            prot "I'll have to think about it."
            prot "But who knows."
            show ep1 mon_cafe_alyssa_invitation_question with dissolve
            alyssa "Let me know when you decide."
            alyssa "You know where to find me!"
            $ ep1_joindance = False
            $ player_choice("ep1_joindance:false")
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    stop music fadeout 2
    prot "All right. Better get going now."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "I didn't catch your name!"
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Oh, sorry! It's [name]."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "Nice to meet you, [name]."
    play music fly_that_kite volume 0.2
    show ep1 mon_cafe_alyssa_invitation_question_listens with dissolve
    prot "Nice to meet you too."
    show ep1 mon_cafe_alyssa_invitation_question with dissolve
    alyssa "See you around."
    play sound door_shop_bell
    $ went_cafe = True
    jump ep1_05_mall_fr