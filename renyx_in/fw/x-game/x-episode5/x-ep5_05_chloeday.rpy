label ep5_05_chloeday:
    show black as ep5 with Dissolve(1)
    pause 1
    play music hard_wired fadein 2 volume 0.3
    show ep5 chloeday_001 with Dissolve(2)
    chloe "[name]?"
    show black as ep5 with fast_fade
    pause 0
    show ep5 chloeday_002 with Dissolve(1)
    simon "What...?"
    show ep5 chloeday_003 with d
    simon "Oh. Good morning, Chloe."
    simon "You're up early."
    show ep5 chloeday_004 with d
    chloe "Yep, and I'm still surprised you just conked out right after you arrived."
    show ep5 chloeday_005 with d
    chloe "It must have been a lot for you to process all at once."
    show ep5 chloeday_006 with d
    chloe "Your mind must have short-circuited."
    show ep5 chloeday_007 with d
    simon "It must have."
    simon "We barely had a chance to talk things through."
    show ep5 chloeday_008 with d
    simon "Sorry about that."
    show ep5 chloeday_009 with d
    chloe "It's okay. You looked exhausted."
    show ep5 chloeday_010 with d
    chloe "So, uh, breakfast?"
    show ep5 chloeday_011 with d
    simon "Oooh. That sounds nice."
    show ep5 chloeday_012 with d
    chloe "I did my best for my special guest."
    show ep5 chloeday_013 with d
    simon "Thanks, Chloe."
    simon "I hope I'm not causing you too much trouble."
    show ep5 chloeday_013_2 with d
    chloe "Not at all!"
    show ep5 chloeday_014 with d
    chloe "Here."
    chloe "You should eat something."
    show ep5 chloeday_015 with d
    chloe "Since I got up early, I decided to make breakfast."
    chloe "Then I did some digging."
    show ep5 chloeday_016 with d
    simon "Wow, you didn't have to do all that."
    simon "Thanks though."
    show ep5 chloeday_017 with d
    chloe "It's the least I could do."
    show ep5 chloeday_018 with d
    chloe "Ever since the bear attack, I've had this weird feeling."
    show ep5 chloeday_019 with d
    chloe "It was scary, and then funny, and then... well..."
    if choice_made('ep4_university_its_fine'):
        show ep5 chloeday_020 with d
        simon "We've been through this."
        simon "Everything's fine."
        show ep5 chloeday_021 with d
        chloe "I know, but..."
    show ep5 chloeday_022 with d
    simon "(It doesn't seem like she slept a wink.)"
    simon "(She must've been up all night thinking about this.)"
    show ep5 chloeday_023 with d
    chloe "After all that, I needed to find something to focus on."
    chloe "So I returned to my investigation."
    play sound keyboard
    show ep5 chloeday_024 with d
    chloe "But it was unsuccessful."
    chloe "This Emily girl has almost no online presence."
    show ep5 chloeday_025 with d
    chloe "But take a look at this."
    show ep5 chloeday_026 with d
    simon "What is it?"
    show ep5 chloeday_027 with d
    chloe "It's the guest list for the charity ball."
    show ep5 chloeday_028 with d
    chloe "And look who's on it."
    show ep5 chloeday_029 with d
    simon "Emily."
    show ep5 chloeday_030 with d
    simon "Wait, how'd you get your hands on that?"
    show ep5 chloeday_031 with d
    chloe "I'm a good detective, remember?"
    show ep5 chloeday_032 with d
    simon "You really are."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep5 chloeday_033 with d
        simon "Alyssa's dance group is also on the list."
        show ep5 chloeday_034 with d
        simon "I'm going to go there with them and find out what I can about my father."
        show ep5 chloeday_035 with d
        chloe "Wow, then you're our inside man now!"
        chloe "How exciting!"
        show ep5 chloeday_036 with d
        simon "I hope it works."
    else:
        show ep5 chloeday_037 with d
        simon "Is there any way you can put me on that list?"
        show ep5 chloeday_038 with d
        chloe "Um... I can try."
        chloe "But it won't be easy."
        chloe "Susan's probably got a list printed out, and that would be the official one."
        show ep5 chloeday_039 with d
        chloe "If you can get your hands on that list, I might be able to help you out."
        if not (not choice_made('ep2_sue_stop') and not choice_made_skip_debug('ep4_susanhome_suespy1') and not choice_made_skip_debug('ep4_susanhome_suespy2')):
            show ep5 chloeday_040 with d
            simon "I can check with Sue."
            simon "Maybe she can help."
            show ep5 chloeday_041 with d
            chloe "That would work!"
        else:
            if choice_made ('ep4_susanhome_accept_the_job'):
                show ep5 chloeday_040 with d
                simon "Susan asked me to make a delivery on the day of the ball, so I'll have to drop by there anyway. Maybe I can find something while I'm there?"
                show ep5 chloeday_041 with d
                chloe "Sounds like a plan!"
            else:
                show ep5 chloeday_042 with d
                simon "I don't know... Sue and I aren't exactly on good terms right now."
                simon "And I don't think Susan wants to see my face."
                show ep5 chloeday_043 with d
                chloe "I understand."
                chloe "In that case, I'll see what I can do."
            $ debug_other_path()
        $ debug_other_path()
    $ debug_other_path()
    show ep5 chloeday_044 with d
    simon "Anyway, I think it's time we headed to class, no?"
    show ep5 chloeday_045 with d
    chloe "Oh, that's right!"
    show ep5 chloeday_046 with d
    chloe "Do you know how to get there from here?"
    chloe "I'll meet up with you later."
    show ep5 chloeday_047 with d
    simon "Yeah. That's cool."
    simon "See you later, Chloe."
    jump ep5_08_universitydylan