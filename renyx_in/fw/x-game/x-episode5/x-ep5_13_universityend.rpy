label ep5_13_universityend:
    play music one_chance volume 0.45
    if choice_made("ep5_gabbyclass_ready"):
        show ep5 universityend_001 with d
        simon "AAAAAAGGGGHHHH!!!"
        show ep5 universityend_002 with d
        simon "Aaaaaggghhhh..."
        play sound door_open_hard 
        show ep5 universityend_003 with d
        simon "(That was a horrible idea.)"
        play sound dress_shirt_unroll volume 0.7 
        simon "(But let's hope it worked.)"
        show ep5 universityend_004 with d
        simon "(I hope no one saw me.)"
        simon "(The coast should be clear now.)"
        show ep5 universityend_005 with d
        simon "(Just act natural.)"
        show ep5 universityend_006 with d
        student_uni_male "I think he went that way!"
        show ep5 universityend_007 with d
        student_uni_male "Hey, buddy!"
        student_uni_male "Have you seen a naked guy run through here?"
        show ep5 universityend_008 with d
        simon "Um, what?"
        show ep5 universityend_009 with d
        student_uni_male "He must have gone that way!"
    $ debug_other_paths()
    play sound highschool_crowd1 volume 0.2
    show ep5 universityend_010 with d
    simon "(Everything's fine.)"
    simon "(Just a normal conversation with a normal college friend.)"
    simon "(Another ordinary day in the life of [name].)"
    show ep5 universityend_011 with d
    simon "(I'm pretty sure I'm done with classes for today.)"
    simon "(So, all that's left to do is go home and —)"
    stop sound fadeout 5
    show ep5 universityend_012 with d
    simon "(Oh, right...)"
    simon "(Besides, the charity ball is tomorrow, so I'll be busy from the moment I wake up.)"
    show ep5 universityend_013 with d
    simon "(Maybe I should spend today with friends.)"
    show ep5 universityend_014 with d
    simon "Hmmmm..."
    simon "(Dylan and Chloe are still in class.)"
    show ep5 universityend_015 with d
    simon "(Maybe I should check in with Julia.)"
    if choice_made("ep5_juliaday_hide_under_the_bed"):
        show ep5 universityend_016 with d
        simon "Hey, Ju —"
        show ep5 universityend_017 with d
        julia "TWINKLE TOES!" (what_italic=True)
        julia "You're alive!" (what_italic=True)
        show ep5 universityend_018 with d
        simon "Of course I am."
        show ep5 universityend_019 with d
        simon "If it were up to your mom though, I would no longer be among the living."
        show ep5 universityend_020 with d
        julia "Yup." (what_italic=True)
        julia "Sorry about that." (what_italic=True)
        show ep5 universityend_018 with d
        simon "It wasn't your fault. Relax."
    else:
        show ep5 universityend_016 with d
        simon "Hi, Julia!"
        julia "Hey, you!" (what_italic=True)
    $ debug_other_paths()
    show ep5 universityend_021 with d
    simon "What's up?"
    simon "I'm finished with class for today, so I thought we could hang out or something."
    show ep5 universityend_022 with d
    julia "Oh..." (what_italic=True)
    show ep5 universityend_023 with d
    julia "The problem is, I'm still in class."
    julia "I think it'll be a while before I can leave."
    show ep5 universityend_024 with d
    julia "But we can meet up at the party later. How's that sound?"
    show ep5 universityend_025 with d
    simon "Party? What party?"
    show ep5 universityend_026 with d
    julia "The party your friend invited me to."
    show ep5 universityend_025 with d
    simon "My friend invited you?"
    show ep5 universityend_026 with d
    julia "Yeah, that Russian friend of yours from the book club."
    show ep5 universityend_025 with d
    simon "Oooh. You mean Dylan."
    show ep5 universityend_027 with d
    julia "That's him!"
    show ep5 universityend_028 with d
    julia "Between us..."
    julia "Something seems off about him."
    show ep5 universityend_029 with d
    simon "Oh, there's a lot off about Dylan."
    simon "But he's all right, I guess."
    show ep5 universityend_028 with d
    julia "He seems nice. It's just that..."
    julia "I don't know. It doesn't seem like he's really Russian."
    show ep5 universityend_030 with d
    simon "(She wasn't kidding about being a genius.)"
    show ep5 universityend_031 with d
    simon "I don't know what you're talking about."
    show ep5 universityend_032 with d
    julia "Right. It's not that important anyway."
    julia "See you at the party later?"
    show ep5 universityend_033 with d
    simon "For sure." (what_italic=True)
    julia "Great! Back to class."
    jump ep5_14_angels