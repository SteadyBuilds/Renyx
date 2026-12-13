label ep2_05_the_game:
    show black_screen with long_dissolve
    scene ep2 fri_simonhome_morning with long_fade
    simon "(What do we have in store for us today?)"
    play sound phone_pop volume 0.7
    show ep2 fri_simonhome_morning_phone with d
    simon "(I got a message from Julia!)"
    if not_english():
        julia "Hey, Twinkle Toes. I found this place full of vintage games. Wanna go with me?" (what_italic=True)
    if not chose('ep1_hangout_julia'):
        simon "(Well, I guess it wouldn't be so bad to meet up with her and play some video games.)"
    else:
        simon "(It's nice to have a friend I can play video games with.)"
        simon "(Maybe more than just friends?)"
        menu:
            "Best friends":
                $ ep2_more_than_friends = False
                simon "(Maybe more like... a best friend?)"
            "Friends with benefits":
                $ ep2_more_than_friends = True
                simon "(Yeah, I could see that happening.)"
                $ points_julia += 1
            "Maybe a long-term relationship"(True):
                $ ep2_more_than_friends = True
                simon "(Just maybe?)"
                $ points_julia += 2
    show ep2 fri_simonhome_morning_thinking with medium_dissolve
    simon "(Well, let's not rush things too much.)"
    simon "(Let's see what sort of place we're going to first.)"
    show ep2 fri_simonhome_morning_looking with d
    simon "(It's not that far from here!)"
    simon "(I've still got some time to get ready.)"
    show ep2 fri_arcade_bench with long_fade
    simon "(I don't think she's here yet.)"
    show ep2 fri_arcade_lookinside with d
    simon "(What a strange place...)"
    play music outgoing volume 0.15
    show ep2 fri_arcade_julia_fight with d
    julia "Hey, Twinkle Toes!"
    show ep2 fri_arcade_julia_hi with d
    simon "Oh! Hi, Julia."
    simon "I thought you were going to chicken out on me."
    show ep2 fri_arcade_julia_fight with d
    julia "I never back down from a fight."
    show ep2 fri_arcade_theplace with d
    julia "So, is this the place?"
    simon "I think so, yeah."
    show ep2 fri_arcade_julia_likethis with medium_dissolve
    julia "I didn't think it would be like this."
    julia "I just looked up places with old games, and this one popped up on the map."
    show ep2 fri_arcade_julia_silent with d
    simon "It does look pretty vintage."
    show ep2 fri_arcade_julia_oldpeople with d
    julia "Yeah, but it also looks like it's filled with a bunch of weirdos."
    show ep2 fri_arcade_julia_goin with d
    julia "Well, we're already here. We can at least take a look inside."
    show ep2 fri_arcade_simon_classic with d
    simon "You just want to play some classic games, right?"
    show ep2 fri_arcade_julia_talks with d
    julia "Yeah. It's just, I didn't get to play video games very often when I was a kid."
    julia "So I haven't played a lot of the classics."
    show ep2 fri_arcade_julia_thinks with d
    julia "But ever since I met you, I've been thinking a lot about gaming."
    julia "It helps with the tension of being on a waitlist for college, you know...?"
    show ep2 fri_arcade_simon_thinking with d
    simon "(Hmm. So she's on a waitlist...)"
    simon "(She could even be a classmate!)"
    show ep2 fri_arcade_julia_silent with d
    simon "I have a vintage video game console back at my place."
    show ep2 fri_arcade_julia_excited with d
    julia "Really? Does it still work?"
    show ep2 fri_arcade_julia_silent with d
    simon "Yep. It's one of the few things from my childhood that I can remember."
    simon "So I had to bring it with me."
    show ep2 fri_arcade_julia_talks with d
    julia "Can I see it?"
    show ep2 fri_arcade_simon_mess with d
    simon "My room is a mess right now..."
    show ep2 fri_arcade_julia_laughs with d
    julia "Haha, and you think I care about that?"
    show ep2 fri_arcade_julia_talks with d
    julia "You should've seen my place in Tokyo."
    julia "Anyway, what console is it?"
    show ep2 fri_arcade_julia_silent with d
    simon "It's a Super System 64."
    show ep2 fri_arcade_julia_excited with d
    julia "I CAN'T BELIEVE IT!"
    julia "I just have to see it!"
    show ep2 fri_arcade_julia_talks with d
    julia "Do you know how hard it is to find one of those nowadays?"
    show ep2 fri_arcade_simon_thinking with d
    simon "(She's really into this.)"
    show ep2 fri_arcade_julia_talks with d
    julia "Do you have any roommates?"
    show ep2 fri_arcade_julia_silent with d
    simon "No, I live by myself."
    show ep2 fri_arcade_julia_okay with d
    julia "Okay... But we're only going there to play video games."
    julia "No funny business."
    show ep2 fri_arcade_simon_thinking with d
    simon "(She's sending a lot of mixed signals.)"
    simon "(I'm so confused!)"
    show ep2 fri_arcade_simon_go with wipeleft
    simon "Want to get going?"
    stop music fadeout 8
    jump ep2_05b_julia_play