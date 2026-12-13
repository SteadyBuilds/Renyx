default susan_question1 = False
default susan_question2 = False
default susan_question3 = False
label ep1_09_clothestore:
    hide screen cellphone
    hide screen FR2_Mall
    show ep1 mon_mall_simon_walking with fade
    simon "(Turned out to be a much more eventful day than I thought it might be...)"
    simon "(But now, I think it's time for me to head to Susan's store and have that talk with her.)"
    show ep1 mon_mall_simon_walking2 with d
    simon "(They mostly sell women's clothing here.)"
    simon "(I wonder what sort of job she has for me.)"
    play sound door_shop_bell
    show ep1 mon_clothestore_empty with fade
    simon "(I don't see Susan.)"
    show ep1 mon_clothestore_lookaround with d
    simon "(Maybe I should look around for a bit.)"
    show ep1 mon_clothestore_sees_sue with d
    stop music fadeout 2
    simon "(Wait. Isn't that the girl from before?)"
    simon "(What is she doing here?)"
    show ep1 mon_clothestore_sue_sees_you with d
    simon "(Oh, shit. She saw me!)"
    menu:
        "Say hello"(True):
            simon "Umm... Hello?"
            $ ep1_said_hi_sue = True
            $ player_choice("ep1_said_hi_sue:true")
        "Don't say anything":
            $ player_choice("ep1_said_hi_sue:false")
    show ep1 mon_clothestore_sue_looksaway with d
    play sound door_shop_bell_leftear volume 0.5
    ep1_clothestore_girl "..."
    play music lessons_learned fadein 2 volume 0.25
    show ep1 anim_susan_pan with d
    pause 14
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Come now, Sue. Be nice to the boy."
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "(That's Susan. I can tell from the picture.)"
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Hi, you must be [name]. I'm Susan, and this is Sue."
    show ep1 mon_clothestore_susan_angry with d
    simon "(Wow, is Sue her dau —)"
    show ep1 mon_clothestore_susan_angry_talks with d
    susan "And no, she's NOT my daughter!"
    show ep1 mon_clothestore_susan_angry with d
    simon "(Shit! Did I say that out loud?!)"
    show ep1 mon_clothestore_susan_pointsatsue with d
    susan "Sue is my niece."
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "I-I'm [name]."
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "Yes, I'm well aware."
    show ep1 mon_fanservice_susan1 with d
    susan "And you're early."
    simon "I had to grab some stuff for my room, so I decided to drop by and meet you before we officially began working together."
    susan "I see."
    susan "Good call."
    susan "It shows you're taking the job seriously at least."
    susan "Well done!"
    show ep1 mon_clothestore_susan_walksin_silent with d
    simon "(Careful, Susan. You might reveal a bit too much of yourself if you keep going like that.)"
    show ep1 mon_clothestore_susan_walksin_talks with d
    susan "I should explain what the work entails."
    show ep1 mon_fanservice_susan3 with d
    susan "First, you'll be working for me."
    susan "Not for this store."
    simon "I see."
    susan "I've already discussed everything with Lily, so you don't have to worry about rent."
    simon "(Are they friends or something?)"
    show ep1 mon_fanservice_susan2 with d
    susan "Also, I'll have no set schedule for you."
    show ep1 mon_fanservice_susan4 with d
    susan "You just need to be available to do a couple deliveries for me, okay?"
    susan "That's the most important part: I need someone trustworthy for these deliveries."
    susan "And your mother said you might need some help settling in."
    susan "So I guess you're the perfect fit for the job."
    show ep1 mon_clothestore_susan_b_question with d
    susan "Any questions?"
    label ep1_09_clothestore_questions:
        show ep1 mon_clothestore_susan_b with d
        menu:
            "When do I start?"(True) if not chose_skip_debug('susan_question1'):
                simon "So, when do I start?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "Don't worry. I'll text you when I need you."
                show ep1 mon_clothestore_susan_b_talks2 with d
                susan "Of course, it won't be urgent or anything. Just have a look at your phone from time to time."
                $ susan_question1 = True
                jump ep1_09_clothestore_questions
            "So, this job is paying for my rent?"(True) if not chose_skip_debug('susan_question2'):
                simon "So, working for you pays my rent. Is that right?"
                show ep1 mon_clothestore_susan_b_talks2 with d
                susan "Right. You won't have to worry about rent. Plus, I might throw you a small bonus depending on the delivery."
                $ susan_question2 = True
                jump ep1_09_clothestore_questions
            "How do you know my mother?"(True) if not chose_skip_debug('susan_question3'):
                simon "How do you and my mother know each other?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "We were friends back where you lived."
                susan "Then one day, I moved out here."
                show ep1 mon_clothestore_susan_b with d
                simon "Then you two aren't friends anymore?"
                show ep1 mon_clothestore_susan_b_complicated with d
                susan "It's complicated..."
                show ep1 mon_clothestore_susan_b with d
                simon "What about my father? Did you know him too?"
                show ep1 mon_clothestore_susan_b_talks with d
                susan "We've met, but I can't say I knew him."
                show ep1 mon_clothestore_susan_b with d
                simon "(You and me both, sister...)"
                show ep1 mon_clothestore_susan_b_surprised with d
                simon "This is you in this picture, right?"
                show ep1 mon_clothestore_susan_b_photo_talks with d
                susan "Where'd you get that?"
                show ep1 mon_clothestore_susan_b_photo with d
                simon "My mother gave it to me so I could recognize you."
                simon "She told me you aren't on social media, so it was really hard to find a photo of you."
                show ep1 mon_clothestore_susan_b_photo_talks with d
                susan "I see."
                susan "That was taken a long time ago."
                show ep1 mon_clothestore_susan_b_photo with d
                simon "Who was in the other half of the picture? Was it my mom?"
                show ep1 mon_clothestore_susan_b_photo_asks with d
                susan "Didn't you ask her that question?"
                show ep1 mon_clothestore_susan_b_photo with d
                simon "I did not."
                show ep1 mon_clothestore_susan_b_photo_asks with d
                susan "I think it'd be better if you heard that from her."
                $ susan_question3 = True
                jump ep1_09_clothestore_questions
            "No more questions":
                simon "Got it."
    show ep1 mon_clothestore_susan_b_sueworks with d
    susan "Oh, and last but not least, Sue works for me as well."
    show ep1 mon_clothestore_susan_b_suelooks with d
    sue "..."
    susan "So, the two of you may have to work together if the occasion calls for it."
    show ep1 mon_clothestore_susan_b with d
    simon "Understood. Well, I should be going then."
    simon "It was nice to meet you both."
    show ep1 mon_clothestore_susan_b_talks with d
    susan "Likewise."
    stop music fadeout 4
    show ep1 mon_clothestore_simonleaves with d
    pause
    jump ep1_10_home_afterstore