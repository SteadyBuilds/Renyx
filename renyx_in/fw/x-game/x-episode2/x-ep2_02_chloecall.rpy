label ep2_02_chloecall:
    show white as ep2 with long_dissolve
    play sound phone_vibrate volume 0.15
    "*Bzzzzt.*"
    hide white
    simon "Huh?"
    play sound phone_vibrate volume 0.15
    "*Bzzzzt.*"
    show ep2 thu_simonhome_phonering with long_dissolve
    play sound phone_vibrate volume 0.15
    simon "..."
    show ep2 thu_simonhome_pickup_phone with long_dissolve
    simon "Hello..."
    play music early_morning volume 0.3 
    show ep2 thu_chloehome_chloe_excited with long_dissolve
    chloe "Hey, you!"
    show ep2 thu_simonhome_simon_heychloe with d
    simon "Oh. Hey, Chloe."
    show ep2 thu_chloehome_chloe_worried with d
    chloe "This time, I'm sure I woke you."
    show ep2 thu_chloehome_chloe_silent with d
    simon "I cannot confirm nor deny that." (what_italic=True)
    show ep2 thu_chloehome_chloe_smiles with d
    chloe "Well, next time I promise not to call so early in the morning."
    show ep2 thu_chloehome_chloe_talks with d
    chloe "I have some information for you."
    if not chose('ep1_chloe_susan'):
        chloe "I know you told me not to check on your boss, but I found something you might want to know."
        show ep2 thu_chloehome_chloe_silent with d
        simon "I'm not so sure about that." (what_italic=True)
        simon "But let's hear it." (what_italic=True)
    show ep2 thu_chloehome_chloe_proud with d
    chloe "This information was hard to come by."
    chloe "Maybe Dylan was right. I think I should become a private investigator."
    menu:
        "Compliment her"(True):
            show ep2 thu_chloehome_chloe_silent with d
            simon "You already sound like a pro." (what_italic=True)
            show ep2 thu_chloehome_chloe_laughs with d
            chloe "Hahaha!"
            $ points_chloe += 1
            $ ep2_chloe_gooddetective = True
        "Don't say anything":
            $ ep2_chloe_gooddetective = False
            pass
    show ep2 thu_chloehome_chloe_serious with d
    chloe "But, hey, before we continue..."
    chloe "I had to do some digging on you and your family."
    show ep2 thu_chloehome_chloe_sad with d
    chloe "I know about the incident... and the coma."
    chloe "I am so sorry."
    show ep2 thu_simonhome_simon_fine with fade
    simon "It's fine. It feels like it was ages ago."
    show ep2 thu_chloehome_chloe_talks with fade
    chloe "But I have to ask..."
    show ep2 thu_chloehome_chloe_silent with d
    simon "Ask what?" (what_italic=True)
    show ep2 thu_chloehome_chloe_excited with d
    chloe "Did you get any superpowers?!"
    show ep2 thu_chloehome_chloe_silent with d
    simon "Are you serious?" (what_italic=True)
    show ep2 thu_chloehome_chloe_talks with d
    chloe "Well, people usually change after accidents."
    chloe "There was this guy who had brain surgery and woke up with a different accent."
    show ep2 thu_simonhome_simon_strange with fade
    simon "That... doesn't sound like much of a superpower."
    simon "But as for me..."
    menu:
        "Get mad":
            show ep2 thu_simonhome_simon_serious with d
            simon "It was quite the traumatic experience."
            simon "I don't remember much about my past or my father."
            simon "And my mother refuses to tell me things."
            simon "Also, I had to go through a bunch of physical therapy."
            simon "So, no. No superpowers or new accents for me."
            show ep2 thu_chloehome_chloe_sad with fade
            chloe "I'm sorry. I didn't mean to pry."
            show ep2 thu_simonhome_simon_serious with fade
            simon "It's fine. It's just not the easiest thing for me to talk about."
            show ep2 thu_chloehome_chloe_talks with fade
            chloe "I hope it gets easier with time."
            $ ep2_dictionarygirl = False
        "Joke"(True):
            show ep2 thu_simonhome_simon_jokes with d
            simon "Even if I did get superpowers, I couldn't just tell you."
            simon "After all, you already know my secret identity."
            show ep2 thu_chloehome_chloe_excited with fade
            chloe "I could be your sidekick!"
            show ep2 thu_chloehome_chloe_silent with d
            simon "What? Like Thunder Boy and Inspector Girl?" (what_italic=True)
            show ep2 thu_chloehome_chloe_explains with d
            chloe "Actually, thunder is just the sound lightning makes."
            show ep2 thu_chloehome_chloe_silent with d
            simon "In that case, we should change the names, huh?" (what_italic=True)
            simon "How about Thunder Boy and Dictionary Girl?" (what_italic=True)
            show ep2 thu_chloehome_chloe_laughs with d
            chloe "Fair enough. Hahaha!"
            $ points_chloe += 1
            $ ep2_dictionarygirl = True
            show ep2 thu_chloehome_chloe_talks with d
    chloe "Moving on."
    chloe "So... what do you want to hear first?"
    show ep2 thu_chloehome_chloe_silent with d
    simon "Tell me about my father." (what_italic=True)
    show ep2 thu_chloehome_chloe_notebook with d
    chloe "It was really hard to find anything on your dad."
    chloe "What do you remember about him?"
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "Not much, honestly." (what_italic=True)
    simon "I was really young when he went missing." (what_italic=True)
    show ep2 thu_chloehome_chloe_n_talks with d
    chloe "I see."
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Well, he used to work right here in this very town."
    chloe "He had an office at the mall."
    chloe "An engineering office from what I gathered."
    show ep2 thu_chloehome_chloe_n_closer with d
    play sound keyboard volume 0.5
    chloe "He used to work very closely with some guy called Mr. Alderson."
    show ep2 thu_simonhome_simon_thinking with fade
    simon "That's Lily's last name..."
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "Who's Lily?"
    show ep2 thu_simonhome_simon_thinking with fade
    simon "She's my landlady. Her husband would go by Mr. Alderson."
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "Well, it's a common surname, but I can check him out."
    stop music fadeout 4
    show ep2 thu_simonhome_simon_thinking with fade
    simon "There's one more thing."
    simon "Lily and Susan know each other..."
    play music a_travelers_gloom fadein 2 volume 0.2
    show ep2 thu_chloehome_chloe_n_surprised with None
    chloe "Right!"
    chloe "All this is likely no coincidence then."
    show ep2 thu_simonhome_simon_talks with fade
    simon "And how about Susan?"
    show ep2 thu_chloehome_chloe_n_odd with fade
    chloe "What an oddball, that one."
    chloe "It looks like Susan came out of nowhere."
    chloe "She got married to some rich guy, and they started working together."
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Then the rich guy died, and since they never had any kids, all his money went to her."
    chloe "Sounds suspicious if you ask me."
    show ep2 thu_simonhome_simon_question with fade
    simon "Do you think she had anything to do with his death?"
    show ep2 thu_chloehome_chloe_n_talks with fade
    chloe "It's hard to say."
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "I remember I had a picture of Susan with me on the night of my accident." (what_italic=True)
    simon "She has to have something to do with all this." (what_italic=True)
    show ep2 thu_chloehome_chloe_explains with d
    chloe "Honestly, she's like a ghost."
    chloe "Her digital footprint is almost nonexistent."
    chloe "Her clients from the store leave her nice reviews though."
    show ep2 thu_chloehome_chloe_n_closer with d
    chloe "Maybe she has some dark secret we don't know about."
    show ep2 thu_chloehome_chloe_n_silent with d
    simon "You're not the only one who thinks that." (what_italic=True)
    show ep2 thu_chloehome_chloe_s_excited with medium_dissolve
    chloe "You know something I don't?"
    chloe "Tell me everything!"
    show ep2 thu_simonhome_simon_thinking with fade
    menu:
        "Tell her"(True):
            show ep2 thu_simonhome_simon_talks with d
            simon "Her niece also thinks she's hiding something."
            simon "And, honestly, I do too."
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "Her niece... The one who works at the clothes store, right?"
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "Someone did her homework." (what_italic=True)
            if chose('ep1_chloe_sue'):
                show ep2 thu_chloehome_chloe_s_sad with medium_dissolve
                chloe "Yeah. You mentioned her before."
                simon "You're right. I did." (what_italic=True)
                show ep2 thu_chloehome_chloe_s_silent with medium_dissolve
            simon "We snooped around Susan's place, and it just looked too clean." (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "A façade."
            chloe "Classic mistake."
            show ep2 thu_simonhome_simon_question with fade
            simon "What do you mean?"
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "You know, it's like in movies when the cops check on someone and find out the person doesn't have even a single traffic ticket on their record."
            chloe "Too clean..."
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "So, you agree that she could be hiding something?" (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "Now I'm sure of it."
            $ points_chloe += 1
            $ ep2_chlow_knowsabout_sue_search = True
        "Don't tell her":
            simon "Maybe you should forget I said that."
            show ep2 thu_chloehome_chloe_s_talks with fade
            chloe "Oh, come on!"
            show ep2 thu_chloehome_chloe_s_silent with d
            simon "Let's keep that under wraps until I find out a bit more, okay?" (what_italic=True)
            show ep2 thu_chloehome_chloe_s_talks with d
            chloe "Fine."
            $ ep2_chlow_knowsabout_sue_search = False
    show ep2 thu_chloehome_chloe_sits with medium_dissolve
    chloe "There's one more thing I found out about Susan."
    chloe "She goes to these fundraiser things."
    chloe "I didn't have much time to check out the specifics though."
    show ep2 thu_chloehome_chloe_up with medium_dissolve
    chloe "There's one next week, so I'll try seeing what I can find out about it."
    show ep2 thu_chloehome_chloe_up_silent with d
    simon "Good. Thanks, Chloe." (what_italic=True)
    show ep2 thu_chloehome_chloe_up with d
    chloe "You're welcome. I'll keep you posted."
    chloe "How about we meet up later this week and discuss our findings?"
    stop music fadeout 4
    show ep2 thu_chloehome_chloe_up_silent with d
    simon "Sounds good." (what_italic=True)
    show ep2 thu_chloehome_chloe_up with d
    chloe "See you then!"
    jump ep2_03_emily