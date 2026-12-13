label ep1_16b_dylan_partners:
    show ep1 tue_campusoffice_simonthanks with long_fade
    simon "Thanks, man!"
    show ep1 tue_campusoffice_dylansecret with d
    play music out_of_nowhere volume 0.1
    dylan "By the way, you didn't tell anyone about our secret, did you?"
    show ep1 tue_campusoffice_simonour with d
    simon "OUR secret?"
    dylan "Yeah, man. You know the one."
    show ep1 tue_campusoffice_simonyour with d
    simon "I know YOUR secret."
    show ep1 tue_campusoffice_dylanpartners with d
    dylan "We're partners in crime, dude."
    simon "I guess you're right..."
    dylan "Don't worry. If we ever get caught, Chloe can bail us out."
    show ep1 tue_campusoffice_simonchloe with d
    simon "Chloe? I thought she didn't know."
    show ep1 tue_campusoffice_dylanshedoesnt with d
    dylan "She doesn't."
    dylan "But she's the smartest girl you'll ever meet."
    dylan "She's gotten me out of trouble several times already."
    show ep1 tue_campusoffice_simonareyou with d
    simon "Are the two of you...?"
    show ep1 tue_campusoffice_dylanno with d
    dylan "No way! She's not my type, man."
    show ep1 tue_campusoffice_dylaninterested with d
    dylan "Why? Are you interested?"
    dylan "I could put in a word with her if you want."
    menu:
        "Accept"(True):
            show ep1 tue_campusoffice_simonthink with d
            simon "I mean... Sure?"
            $ let_dylan_help = True
            $ player_choice("let_dylan_help:true")
        "Don't accept":
            show ep1 tue_campusoffice_simonthink with d
            simon "Nah, better not."
            $ let_dylan_help = False
            $ player_choice("let_dylan_help:false")
    show ep1 tue_campusoffice_dylanletsgo with d
    stop music fadeout 4
    dylan "Speaking of Chloe, she's probably at the book club right now. Let's head over!"
    jump ep1_17_college_library