label ep3_06_cafe:
    show ep3 sat_cafe_001 with long_fade
    simon "(She says she's at a café... Could it be that café...?)"
    show ep3 sat_cafe_002 with d
    simon "(Well, that answers my question.)"
    simon "(Whoa. The café looks so different now!)"
    simon "(I'm glad they changed things up. Maybe now they'll get more customers dropping by.)"
    simon "(Did they make changes to the staff as well...?)"
    show ep3 sat_cafe_003 with d
    play music hot_piece_for_sale volume 0.2
    simon "(Nope. She's there too...)"
    show ep3 sat_cafe_004 with d
    simon "Hello..."
    show ep3 sat_cafe_005 with d
    chloe "Hey, [name]!"
    alyssa "Hi!"
    show ep3 sat_cafe_006 with d
    simon "(Uh-oh.)"
    show ep3 sat_cafe_007 with d
    alyssa "Do you two know each other?"
    show ep3 sat_cafe_008 with d
    chloe "Yep! He's the friend I was talking about!"
    chloe "I had no idea the two of you knew each other."
    show ep3 sat_cafe_009 with d
    chloe "Although it makes sense."
    chloe "A café is a great place to meet new people."
    chloe "Good choice for a newcomer."
    show ep3 sat_cafe_010 with d
    chloe "He probably should have started with another café though. This one's usually empty."
    show ep3 sat_cafe_011 with d
    simon "Always so insightful, Chloe!"
    show ep3 sat_cafe_012 with d
    alyssa "Yes! She's very intelligent!"
    alyssa "Chloe always tells me such interesting facts when she comes by."
    show ep3 sat_cafe_013 with d
    simon "I didn't know you two were friends."
    show ep3 sat_cafe_014 with d
    alyssa "Oh, Chloe's a regular."
    show ep3 sat_cafe_015 with d
    chloe "Books and coffee go so well together!"
    chloe "I always come here after I go to the bookstore."
    show ep3 sat_cafe_016 with d
    chloe "Come to think of it, I don't think we've ever had a conversation outside of this place, have we?"
    show ep3 sat_cafe_017 with d
    alyssa "Nope, but I think we should change that!"
    show ep3 sat_cafe_018 with d
    alyssa "And since you two are already friends, that makes it even easier! What do you say, [name]?"
    menu:
        "Accept"(True):
            $ ep3_06_cafe_accept = True
            $ player_choice("ep3_06_cafe_accept:true")
            $ points_chloe += 1
            $ points_alyssa += 1
            show ep3 sat_cafe_019 with d
            simon "Oh... That sounds surprisingly nice."
            show ep3 sat_cafe_020 with d
            simon "The three of us hanging out together? I can't see why not."
            if choice_made('ep2_alyssa_kiss'):
                show ep3 sat_cafe_021 with d
                simon "(Would that complicate things with Alyssa though?)"
                simon "(She doesn't seem to mind the idea.)"
                show ep3 sat_cafe_022 with d
                simon "(... Or is this some sort of test? Should I have said no?)"
                simon "(Or do they have different ideas?)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
            else:
                show ep3 sat_cafe_021 with d
                simon "(Or do they have different ideas?)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
                show ep3 sat_cafe_024 with d
                simon "(Snap out of it, [name]. Focus on the here and now.)"
                simon "(Later is still just possibilities...)"
        "Refuse":
            $ ep3_06_cafe_refuse = True
            $ player_choice("ep3_06_cafe_refuse:true")
            show ep3 sat_cafe_025 with d
            simon "Uh... We'll have to see about that..."
            if choice_made('ep2_alyssa_kiss'):
                show ep3 sat_cafe_021 with d
                simon "(I think refraining would be for the best. After all, something could happen between me and Alyssa.)"
                simon "(Unless I can handle them both...)"
                show ep3 sat_cafe_023 with white_fade
                simon "(Hehe. Nice.)"
                show ep3 sat_cafe_024 with d
                simon "(I shouldn't be imagining such things right now. I have more important things to focus on.)"
            else:
                show ep3 sat_cafe_026 with d
                alyssa "Oh, that's all right! You'll probably be pretty busy with classes starting soon and all."
    show ep3 sat_cafe_027 with d
    stop music fadeout 3
    alyssa "Well, I'll let you two talk about what you came to discuss."
    alyssa "If you want to order anything, [name], just let me know!"
    show ep3 sat_cafe_028 with d
    simon "Thanks!"
    show ep3 sat_cafe_029 with d
    play music not_afraid_to_stay volume 0.15
    chloe "Umm... I was beginning to worry."
    show ep3 sat_cafe_030 with d
    chloe "You were supposed to be here an hour ago."
    chloe "Did something happen?"
    if choice_made('let_dylan_help'):
        show ep3 sat_cafe_031 with d
        simon "(Hmm... Dylan said I was supposed to be honest with her. Let's see...)"
    menu:
        "Tell the truth"(True):
            $ ep3_06_cafe_tell_the_truth = True
            $ player_choice("ep3_06_cafe_tell_the_truth:true")
            $ points_chloe += 1
            show ep3 sat_cafe_032 with d
            simon "Errr... Well... Dylan kind of got into some trouble, and I had to help him out of it."
            show ep3 sat_cafe_033 with d
            simon "Although it was partially my fault."
            simon "Anyway, sorry for the delay."
            show ep3 sat_cafe_034 with d
            chloe "Ah, so that's what held you up!"
            chloe "He said something about being in a bind, but he said you would help him out this time."
            show ep3 sat_cafe_035 with d
            chloe "He says all sorts of things though, so I don't worry about him much."
            chloe "Besides, I figured he'd be fine with you at his side."
            chloe "Don't worry about being late!"
        "Make up a story":
            $ ep3_06_cafe_make_up_a_story = True
            $ player_choice("ep3_06_cafe_make_up_a_story:true")
            show ep3 sat_cafe_036 with d
            simon "Ah, what happened was that I..."
            show ep3 sat_cafe_037 with d
            simon "I..."
            show ep3 sat_cafe_038 with d
            simon "... Got caught in traffic on the way?"
            show ep3 sat_cafe_039 with d
            chloe "Oh... You weren't with Dylan then?"
            show ep3 sat_cafe_040 with d
            simon "How did you know about that?!"
            show ep3 sat_cafe_041 with d
            chloe "I'm a good detective. Remember?"
            show ep3 sat_cafe_042 with d
            chloe "What you and Dylan do is none of my business."
            chloe "But I don't want you to feel like you have to lie to me."
            show ep3 sat_cafe_043 with d
            simon "(Oh... Maybe I should have been more honest with her.)"
    show ep3 sat_cafe_044 with d
    chloe "Anyway! Tell me, have you learned anything new?"
    show ep3 sat_cafe_045 with d
    simon "Oh, right. That's what we're here to talk about."
    show ep3 sat_cafe_046 with d
    simon "I remembered something that I honestly don't know what to think about."
    show ep3 sat_cafe_047 with d
    chloe "Are you okay, [name]?"
    show ep3 sat_cafe_046 with d
    simon "Yeah."
    simon "Well, I think I will be."
    show ep3 sat_cafe_042 with d
    chloe "Whatever it is, you can share it with me."
    show ep3 sat_cafe_048 with d
    simon "Well... I remembered that I was talking on the phone with Charlie the night of the accident..."
    show ep3 sat_cafe_044 with d
    chloe "Charlie was Susan's husband, right?"
    simon "The man himself."
    show ep3 sat_cafe_049 with d
    chloe "It makes sense for you to remember the night of the accident."
    chloe "Did you know Charlie well then?"
    show ep3 sat_cafe_048 with d
    simon "It seems like I did."
    show ep3 sat_cafe_042 with d
    chloe "So what were you two talking about?"
    show ep3 sat_cafe_050 with d
    simon "I'm not sure."
    simon "But I was extremely rude to him."
    simon "And that made me think something."
    show ep3 sat_cafe_051 with d
    simon "Was that me? Was I a bad person?"
    simon "I don't know much about myself after all."
    if chose('points_chloe', 7):
        show ep3 sat_cafe_052 with d
        chloe "I haven't known you for all that long..."
        chloe "But I know you're a good person."
        show ep3 sat_cafe_053 with d
        chloe "I'll even forget my rational side for a second and speak from my heart."
        chloe "I can feel you're a good person."
        show ep3 sat_cafe_054 with d
        chloe "Call it a detective's intuition!"
        show ep3 sat_cafe_055 with d
        simon "Thanks, Chloe. That does reassure me in a way."
        show ep3 sat_cafe_053 with d
        chloe "Even if that were the case, who you were before doesn't matter!"
        chloe "You can forge your own path!"
    else:
        show ep3 sat_cafe_053 with d
        chloe "I'm not sure what to tell you..."
        chloe "But no matter who you were before, that doesn't define who you are today."
    show ep3 sat_cafe_056 with d
    chloe "Plus, maybe you're just remembering it wrong?"
    chloe "Memories aren't that reliable in the first place."
    show ep3 sat_cafe_057 with d
    chloe "Did you find out if Susan had anything to do with the accident?"
    show ep3 sat_cafe_058 with d
    simon "I honestly still have no idea."
    simon "When I asked her about it, she said there was no way I could have met her husband."
    show ep3 sat_cafe_059 with d
    alyssa "(Their conversation seems intense.)"
    show ep3 sat_cafe_060 with d
    alyssa "(What are they talking about?)"
    show ep3 sat_cafe_061 with d
    simon "Anyway, that's all my latest news."
    show ep3 sat_cafe_062 with d
    chloe "I think that'll do."
    chloe "I'll look into it a bit further."
    show ep3 sat_cafe_063 with d
    simon "Oh, are you leaving already?"
    show ep3 sat_cafe_064 with d
    chloe "If a certain someone hadn't been late..."
    show ep3 sat_cafe_065 with d
    chloe "I'm kidding. Don't worry about it."
    show ep3 sat_cafe_066 with d
    chloe "I just have to head to the bookstore."
    chloe "There's a reading starting soon."
    chloe "And there's probably already a line for the book signing."
    show ep3 sat_cafe_067 with d
    simon "Sorry I was late."
    simon "We would have had more time to talk if it weren't for that."
    show ep3 sat_cafe_068 with d
    chloe "I already said, don't worry about it."
    show ep3 sat_cafe_069 with d
    chloe "Besides, it looks like there's someone who needs to talk to you more than I do."
    jump ep3_07_cafe2