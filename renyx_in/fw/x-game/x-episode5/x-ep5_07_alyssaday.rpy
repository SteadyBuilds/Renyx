label ep5_07_alyssaday:
    play music within_these_walls fadein 5 volume 0.3
    show ep5 alyssaday_001 with d
    alyssa "Good morning, sleepyhead!"
    show ep5 alyssaday_002 with d
    simon "Oh. Good morning, Alyssa."
    show ep5 alyssaday_003 with d
    alyssa "You scared me a little last night."
    alyssa "Did you sleep all right?"
    show ep5 alyssaday_004 with d
    simon "I had this weird dream."
    show ep5 alyssaday_005 with d
    alyssa "So that's why you tossed and turned last night while you were sleeping."
    show ep5 alyssaday_006 with d
    simon "Sorry if I woke you."
    show ep5 alyssaday_007 with d
    alyssa "No worries!"
    show ep5 alyssaday_008 with d
    alyssa "Sorry to make you sleep on a mat."
    alyssa "It's not so bad once you get used to it though."
    show ep5 alyssaday_009 with d
    simon "You're used to it then?"
    show ep5 alyssaday_010 with d
    alyssa "I am."
    show ep5 alyssaday_011 with d
    simon "Then this isn't the first time you've slept here?"
    show ep5 alyssaday_012 with d
    alyssa "Nope."
    show ep5 alyssaday_013 with d
    alyssa "Imagine how awful it is to sleep in a house with multiple teenage boys."
    show ep5 alyssaday_014 with d
    alyssa "That's why I sleep here from time to time."
    alyssa "Well, that and to get some practice time for myself."
    show ep5 alyssaday_015 with d
    simon "Right. Like for the dance performance at the charity ball."
    show ep5 alyssaday_016 with d
    alyssa "Yup..."
    show ep5 alyssaday_017 with d
    alyssa "Looking down in the dumps when you showed up here yesterday has something to do with that, doesn't it?"
    show ep5 alyssaday_018 with d
    simon "Yeah."
    simon "I found out that the charity ball is held to honor my father — in a way."
    show ep5 alyssaday_019 with d
    alyssa "Oh really?"
    alyssa "How did I not know that?"
    show ep5 alyssaday_020 with d
    simon "It's complicated."
    simon "There's nothing official with his name on it."
    show ep5 alyssaday_021 with d
    simon "I also found out that I've been to the ball before."
    simon "Probably looking for my father."
    show ep5 alyssaday_022 with d
    alyssa "Really? When was that?"
    show ep5 alyssaday_023 with d
    simon "A few years back."
    play sound bag_zips_open
    show ep5 alyssaday_024 with d
    simon "I don't remember exactly when, but I found this photo."
    show ep5 alyssaday_025 with d
    simon "Have a look."
    show ep5 alyssaday_026 with d
    alyssa "Oh, this is that crazy girl!"
    show ep5 alyssaday_027 with d
    alyssa "So it was you with her back then."
    show ep5 alyssaday_028 with d
    simon "Wait. You know Emily?"
    show ep5 alyssaday_029 with d
    alyssa "I wouldn't say I know her."
    alyssa "But I was at the ball one time, trying to get them to let my group dance there."
    show ep5 alyssaday_030 with d
    alyssa "They ended up picking another group that year, but I stayed there long enough to see this girl running around."
    show ep5 alyssaday_031 with d
    alyssa "She sure had a lot of energy."
    show ep5 alyssaday_032 with d
    simon "(What did you do, Emily?)"
    show ep5 alyssaday_033 with d
    alyssa "And you're thinking about looking for your father at the ball?"
    show ep5 alyssaday_034 with d
    simon "Either him or someone close to him."
    if choice_made('ep3_07_cafe2_agree_to_help'):
        show ep5 alyssaday_035 with d
        alyssa "It's great that you already have your entry guaranteed with us!"
        show ep5 alyssaday_036 with d
        alyssa "After the performance, I can help you look for him if you want."
        show ep5 alyssaday_037 with d
        simon "Thank you, Alyssa."
        show ep5 alyssaday_038 with d
        simon "Do you think he'll be there?"
        show ep5 alyssaday_039 with d
        alyssa "I don't know..."
        show ep5 alyssaday_040 with d
        alyssa "But I'm sure something in that place will bring back a memory or two!"
    else:
        show ep5 alyssaday_041 with d
        alyssa "And you already know how you're going to get in?"
        alyssa "They must have a pretty exclusive list."
        show ep5 alyssaday_042 with d
        alyssa "Your father must be a very important person..."
        show ep5 alyssaday_043 with d
        simon "I don't know how I'll get in yet... But I'll find a way."
        show ep5 alyssaday_044 with d
        alyssa "I'm sure you will!"
    $ debug_other_path()
    show ep5 alyssaday_045 with d
    simon "And speaking of going places, I have to get to class."
    show ep5 alyssaday_045_1 with d
    simon "Do you mind if I change real quick?"
    show ep5 alyssaday_045_1 with d
    pause
    show ep5 alyssaday_046 with d
    alyssa "Oh, you're going already?"
    show ep5 alyssaday_047 with d
    simon "Yeah... I kind of overslept."
    show ep5 alyssaday_048 with d
    alyssa "Maybe just a tad... Haha."
    show ep5 alyssaday_049 with d
    stop music fadeout 5
    alyssa "See you later then, [name]!"
    show ep5 alyssaday_050 with d
    simon "See you!"
    jump ep5_08_universitydylan