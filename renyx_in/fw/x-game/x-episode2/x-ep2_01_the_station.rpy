define episode_2_name = _("Episode 2 - Raw Encounters")
label ep2_01_the_station:
    hide ep1
    scene black with Fade(1,0,0)
    $ validate_mods()
    play music throbbing_anxiety volume 0.3 fadein 3
    pause 2
    show ep2 thu_road_simon_arrested with intro_dissolve
    simon "(I've never been arrested before.)"
    simon "(To the best of my knowledge.)"
    show ep2 thu_road_simon_station with medium_dissolve
    simon "Didn't you say you were taking me to the station?"
    show ep2 thu_road_cop_doing with d
    cop "That's exactly what I'm doing."
    show ep2 thu_road_simon_another with d
    simon "(Is he taking me to a different police station?)"
    simon "(Or maybe one in another town?)"
    simon "(What if he was actually sent by Lily's husband?)"
    show ep2 thu_road_simon_handcuff with d
    simon "(Well, at least he didn't handcuff me.)"
    simon "(Is it actually possible to jump out of a moving car?)"
    show ep2 thu_road_simon_thinking with d
    simon "(What am I thinking?)"
    show ep2 thu_road_simon_out with d
    simon "(This guy's never going to let me go.)"
    simon "(What if he's a member of the mafia?)"
    play sound hit_reverb_dark_1 volume 0.7
    show ep2 thu_road_simon_finger with d
    simon "(They're going to cut off my fingers!)"
    simon "(I've seen it in the movies!)"
    play sound door_car2 volume 0.7
    show ep2 thu_road_simon_aaa with None
    simon "AAGGHH!"
    show ep2 thu_road_simon_illgo with d
    simon "All right, all right. I'm going."
    show ep2 thu_road_simon_pinky with medium_dissolve
    simon "Could we settle for you just cutting off a pinky?"
    show ep2 thu_road_cop_what with d
    cop "..."
    show ep2 thu_road_simon_mafia with d
    simon "You're not with the mafia, are you?"
    show ep2 thu_road_simon_smellsbad with d
    simon "Something smells fishy here."
    show ep2 thu_road_simon_nochoice with d
    simon "(I don't think I have a say in the matter.)"
    stop music fadeout 5
    show ep2 thu_station_simon_thehell with fast_fade
    simon "(What the hell is going on?)"
    simon "(What is this place?)"
    show ep2 thu_station_simon_here with d
    simon "(What am I doing here?!)"
    play music game_changer volume 0.17
    show ep2 thu_station_dylan_long with None
    dy "Here at last!"
    dy "Took you long enough, bro."
    show ep2 thu_station_simon_dylan with d
    simon "Dylan! What are you...?"
    show ep2 thu_station_simon_holdon with d
    simon "Wait a minute..."
    simon "... Was all of this your idea?"
    show ep2 thu_station_simon_pickup with d
    dylan "I couldn't find you anywhere, so I got worried."
    dylan "But then I remembered you sent me your location before and forgot to turn off the tracker."
    dylan "So I asked them to pick you up."
    show ep2 thu_station_dylan_preaching with d
    if chose('join_bookclub'):
        dylan "Since you decided to join the book club and help me with a certain Russian problem..."
        dylan "I decided I should do something for you."
        dylan "My girls here will take care of you."
    else:
        dylan "Maybe my girls here can convince you to join the book club."
        dylan "That's sure to help me with a certain Russian problem."
    show ep2 thu_station_dylan_ride with d
    dylan "But tell me... did you enjoy the ride here?"
    show ep2 thu_station_dylan_thegirls with d
    dylan "And how about the chicks?"
    dylan "I did good, huh?"
    show ep2 thu_station_simon_cop with d
    simon "You thought it'd be a good idea to send a cop to arrest me?"
    dylan "Yeah! That was dope, right?"
    show ep2 thu_station_dylan_what with d
    dylan "Wait. A cop?"
    show ep2 thu_station_simon_bigguy with d
    simon "The big guy out there you sent to pick me up."
    show ep2 thu_station_dylan_alfredo with d
    dylan "Oh, you mean Alfredo!"
    dylan "He's the security guard here."
    dylan "With him at the door, it guarantees only quality product goes in and out."
    show ep2 thu_station_simon_products with d
    simon "What do you mean by product?"
    show ep2 thu_station_dylan_thegoods with medium_dissolve
    dylan "Girls! Show him the goods!"
    show ep2 thu_station_simon_goods with d
    simon "The goods?"
    show ep2 thu_station_strippers with fast_fade
    simon "(I wonder if he means...)"
    show ep2 thu_station_simon_notthat with fast_fade
    simon "(Of course that wasn't what he was talking about that.)"
    simon "(Honestly, I don't know how I can still be thinking about sex after everything with Lily.)"
    show ep2 thu_station_simon_notknowing with d
    simon "(Dylan ended up helping me out without knowing he was doing it.)"
    simon "(Sticking around Lily's would have been pushing my luck.)"
    play music lost_days fadeout 2 fadein 2 volume 0.17
    show ep2 thu_station_simon_whatsthis with d
    simon "So, what have we here?"
    show ep2 thu_station_dylan_holdon with d
    dylan "Hold on, buddy."
    dylan "Take it easy."
    show ep2 thu_station_dylan_important with medium_dissolve
    dylan "This is an important choice."
    show ep2 thu_station_dylan_blue with d
    dylan "You can take the blue drink and relax, quietly enjoying your high."
    show ep2 thu_station_dylan_red with d
    dylan "Or you can go for the red drink, which will give you a more intense experience."
    show ep2 thu_station_dylan_important with d
    dylan "The important thing is that, one way or another, you will make it to wonderland."
    show ep2 thu_station_simon_whatdrinks with d
    simon "What's in each drink?"
    show ep2 thu_station_dylan_trustme with d
    dylan "Bro... just trust me."
    dylan "You pick one, and I'll have the other."
    menu:
        "Blue"(True):
            show ep2 thu_station_angela_enjoy with d
            angela "Good choice!"
            angela "Bottoms up!"
            show ep2 thu_station_dylan_blue_cheers with d
            play sound wineglass volume 0.7
            dylan "Cheers!"
            $ red_drink = False
        "Red"(True):
            show ep2 thu_station_devilla_enjoy with d
            devilla "Oh, someone likes to have fun!"
            devilla "Enjoy!"
            show ep2 thu_station_dylan_red_cheers with d
            play sound wineglass volume 0.7
            dylan "Cheers!"
            $ red_drink = True
    play sound human_drink_water volume 0.75
    show ep2 thu_station_dylan_bro with d
    dylan "Bro..."
    play sound whoosh_metallic_5 volume 0.7
    play music you_cant_stop_me fadeout 1 fadein 1
    show oppaiman_presents_white as ep2 with Fade(1,1.3,0.3, color= "#fff")
    pause 2
    show white as ep2 with white_fade
    scene white with None
    show ep2 titlecard with d
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    pause 4
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    stop music fadeout 4
    $ on_screen_translation('{b}{color=#FFBA01}' + _t(episode_2_name), interact=False)
    pause 4
    jump ep2_02_chloecall