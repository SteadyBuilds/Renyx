label ep2_04b_roof:
    play music pasture_blues fadein 4 volume 0.15
    show ep2 thu_roof_simon_theroof with long_fade
    simon "The rooftop?"
    show ep2 thu_roof_alyssa_night with medium_dissolve
    alyssa "Yep."
    alyssa "It's still a little early, but this place is just the best when night rolls around."
    show ep2 thu_roof_alyssa_sit with wipeleft
    alyssa "I sometimes sit here after class just to clear my head."
    show ep2 thu_roof_simon_sit with medium_dissolve
    simon "You work two jobs. That must be so stressful."
    show ep2 thu_roof_alyssa_talks with d
    alyssa "Then I go home and take care of my two brothers."
    show ep2 thu_roof_alyssa_question with d
    alyssa "Do you have any siblings, [name]?"
    show ep2 thu_roof_simon_talks with d
    simon "No."
    simon "I don't think so."
    show ep2 thu_roof_simon_silent with d
    alyssa "You don't think so?"
    show ep2 thu_roof_simon_explain with d
    simon "I mean, I don't remember ever having siblings."
    simon "And my mother never mentioned a brother or a sister."
    simon "So I guess not."
    show ep2 thu_roof_alyssa_happy with d
    alyssa "That doesn't seem like the sort of information she should keep from you."
    show ep2 thu_roof_simon_question with d
    simon "What's it like having two brothers?"
    show ep2 thu_roof_alyssa_talks with d
    alyssa "It's hard being the only girl in the family."
    alyssa "But I'm the oldest, so they have to listen to me."
    show ep2 thu_roof_simon_talks with d
    simon "And I bet you kick their asses when they don't."
    show ep2 thu_roof_alyssa_talks with d
    alyssa "It's happened more often than I'd care to admit. Hahaha."
    alyssa "My mother lets them off the hook too easily."
    alyssa "Then I always have to be the mean one."
    show ep2 thu_roof_simon_question with d
    simon "What about your father?"
    show ep2 thu_roof_alyssa_sad with d
    alyssa "He's...not around."
    show ep2 thu_roof_alyssa_silent with d
    simon "I see."
    show ep2 thu_roof_simon_sad with d
    simon "I'm with you there. My father's not around either."
    simon "He's been missing for a number of years now."
    simon "I've been looking for him."
    show ep2 thu_roof_alyssa_sad with d
    alyssa "Sorry to hear that."
    show ep2 thu_roof_alyssa_silent with d
    simon "So am I."
    show ep2 thu_roof_both_sitting with long_dissolve
    pause
    show ep2 thu_roof_simon_happy with d
    simon "But, hey! New memories, right?"
    simon "Wasn't that what you said?"
    show ep2 thu_roof_alyssa_happy with d
    alyssa "Indeed. New memories!"
    show ep2 thu_roof_alyssa_looking with d
    alyssa "Speaking of memories, is she finally ready to show her face?"
    simon "She? Who?"
    show ep2 thu_roof_alyssa_moon with medium_dissolve
    alyssa "The moon! Isn't she pretty?"
    stop music fadeout 6
    show ep2 thu_roof_simon_pretty with medium_dissolve
    simon "Yep. She's gorgeous."
    menu:
        "Lean in for a kiss"(True):
            play music can_i_be_forgiven fadein 1 volume 0.17
            show ep2 thu_roof_alyssa_ah with d
            alyssa "Ack."
            show ep2 thu_roof_simon_wrong with d
            simon "Did I read the situation wrong?"
            show ep2 thu_roof_alyssa_vibe with d
            alyssa "No... Not at all."
            alyssa "You just caught me off guard a little."
            show ep2 thu_roof_kiss with medium_dissolve
            simon "(I'm glad she wanted this too.)"
            show ep2 thu_roof_simon_thisplace with d
            simon "(And she's right. This place is nice.)"
            simon "(I'm happy she trusts me enough to share it with me.)"
            show ep2 thu_roof_alyssa_well with d
            alyssa "Um, [name]?"
            show ep2 thu_roof_simon_second with d
            simon "Having second thoughts?"
            show ep2 thu_roof_alyssa_well with d
            alyssa "Yes..."
            show ep2 thu_roof_alyssa_yesno with d
            alyssa "... And no."
            alyssa "It's not like I don't want this."
            alyssa "It's just been a while since I was last with someone."
            show ep2 thu_roof_alyssa_hurt with d
            alyssa "And I've been hurt before..."
            alyssa "... So I just want to take things slow."
            alyssa "But I also don't want you to think I'm playing hard to get or something."
            show ep2 thu_roof_simon_youresaying with d
            simon "So, what are you saying exactly?"
            show ep2 thu_roof_alyssa_excited with d
            alyssa "I'm saying that I'm happy."
            alyssa "And I want you to know that this is a big step for me."
            alyssa "I'm glad you're here, taking it with me."
            show ep2 thu_roof_simon_weregood with d
            simon "So, we're good?"
            show ep2 thu_roof_alyssa_weregood with d
            alyssa "We're good."
            alyssa "Shall we pick up where we left off?"
            show ep2 thu_roof_both_kiss with d
            simon "(It's good she got that off her chest.)"
            simon "(I can take things slow.)"
            show ep2 thu_roof_alyssa_date with d
            alyssa "I didn't think tonight would turn into a date."
            alyssa "But I'm glad it did."
            show ep2 thu_roof_alyssa_date2 with d
            simon "Me too."
            $ ep2_alyssa_kiss = True
            $ player_choice("ep2_alyssa_kiss:true")
            $ points_alyssa += 2
        "Don't do anything":
            $ player_choice("ep2_alyssa_kiss:false")
            $ ep2_alyssa_kiss = False
            pass
    show ep2 thu_roof_simon_thanks with medium_dissolve
    simon "Thank you for tonight."
    simon "And you're right, by the way. This is a special place."
    simon "Thank you for sharing it with me."
    stop music fadeout 7
    show ep2 thu_roof_alyssa_go with medium_dissolve
    alyssa "Well, I think I should go now."
    alyssa "See you soon?"
    simon "Sure."
    show ep2 thu_roof_alyssa_bye with long_fade
    alyssa "Bye, [name]."
    simon "Bye."
    jump ep2_05_the_game