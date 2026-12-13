label ep5_14_angels:
    play music why_you_do_this fadein 3 volume 0.4
    show ep5 angels_001 with wiperight
    simon "(Since I had some extra time, I decided to ask around about university housing.)"
    show ep5 angels_002 with d
    simon "(But they didn't have any good news for me.)"
    simon "(I can't apply for housing until next semester.)"
    show ep5 angels_003 with d
    simon "(I thought I could do something to change her mind...)"
    show ep5 angels_004 with d
    simon "(I even tried to lay on the charm...)"
    show ep5 angels_005 with d
    simon "(But I think that only made things worse.)"
    show ep5 angels_006 with d
    simon "(Maybe I should have brought Dylan along to help...)"
    show ep5 angels_007 with wipeleft
    simon "(No.)"
    simon "(That's exactly what's wrong with me.)"
    show ep5 angels_008 with d
    simon "(I don't want to always depend on my friends.)"
    if choice_made("ep3_04_challenge_won"):
        show ep5 angels_009 with d
        devilla "Hey, champion."
    else:
        show ep5 angels_009 with d
        devilla "Hi, [name]."
    $ debug_other_paths()
    show ep5 angels_010 with d
    simon "Devilla?"
    simon "(Oh. She must have come with Angela!)"
    show ep5 angels_011 with d
    simon "Are you also here recruiting girls for the night club?"
    show ep5 angels_012 with d
    devilla "Nah. That's Angela's thing."
    show ep5 angels_013 with d
    devilla "But in a way, I'm also here looking for help."
    devilla "I overheard your conversation."
    show ep5 angels_014 with d
    devilla "Do you need a place to stay?"
    show ep5 angels_013 with d
    devilla "I thought you lived in a big, expensive apartment building."
    show ep5 angels_015 with d
    simon "Oh, you knew about that?"
    simon "Well, I used to live in an apartment building, but... shit happened."
    show ep5 angels_014 with d
    devilla "What shit might that be?"
    show ep5 angels_016 with d
    devilla "Did you fuck your landlord's wife, then he had to kick you to the curb or something?"
    show ep5 angels_017 with d
    simon "Huh?!"
    show ep5 angels_018 with d
    devilla "Haha. Just kidding."
    devilla "You look too kind for that."
    show ep5 angels_019 with d
    simon "Haha... Right..."
    show ep5 angels_020 with d
    simon "Well, what matters is that I'm staying at a friend's house for now."
    simon "But, well... I can't exactly stay there forever."
    show ep5 angels_013 with d
    devilla "That's what friends are for though, right?"
    show ep5 angels_021 with d
    simon "I guess."
    show ep5 angels_022 with d
    simon "But I've got to think about my future, you know?"
    simon "I need to stand on my own two feet."
    if choice_made("ep4_susanhome_accept_the_job"):
        show ep5 angels_023 with d
        simon "I have a job, but my boss is sketchy."
    else:
        show ep5 angels_023 with d
        simon "I used to work for this woman, but I don't really trust her."
    $ debug_other_paths()
    show ep5 angels_024 with d
    simon "I wish I had a nice place to live and a steady paycheck."
    simon "Doing something I like."
    show ep5 angels_013 with d
    devilla "And what do you like?"
    show ep5 angels_025 with d
    simon "Well, I like..."
    show ep5 angels_026 with d
    simon "Hmmm."
    show ep5 angels_027 with d
    simon "I..."
    show ep5 angels_028 with d
    devilla "Pfffft..."
    show ep5 angels_029 with d
    devilla "If that's what you like so much, maybe you should come work for us."
    show ep5 angels_030 with d
    simon "Hahaha. Could you imagine?"
    show ep5 angels_031 with d
    devilla "Haha..."
    show ep5 angels_032 with d
    devilla "I mean, we are expanding..."
    devilla "And we'll probably need all the help we can get..."
    devilla "Plus, you get along so well with Alfredo."
    show ep5 angels_034 with d
    simon "(Who?)"
    show ep5 angels_035 with d
    simon "(Oh, their security guy!)"
    show ep5 angels_032 with d
    devilla "And you're already well-acquainted with our bear."
    show ep5 angels_036 with d
    simon "Working alongside a bear... That's got to be interesting."
    show ep5 angels_032 with d
    devilla "But don't think of this as a favor from a friend."
    show ep5 angels_037 with d
    devilla "I remember what you did to my bear."
    devilla "Angela may have forgiven you, but I haven't."
    show ep5 angels_038 with d
    simon "All right, all right... I get it."
    show ep5 angels_039 with d
    devilla "We've also got a few empty rooms there."
    show ep5 angels_040 with d
    simon "At the night club?"
    show ep5 angels_041 with d
    devilla "Yep, we have... many rooms."
    show ep5 angels_042 with d
    simon "I don't know, Devilla..."
    show ep5 angels_013 with d
    devilla "You don't need to answer me now."
    devilla "Just call me when you've made up your mind."
    show ep5 angels_043 with d
    simon "Thank you, Devilla."
    simon "Don't take this the wrong way, but I didn't expect this level of kindness from you."
    show ep5 angels_044 with d
    devilla "Kindness? We work hard at the club."
    devilla "We aren't running a charity."
    show ep5 angels_045 with d
    simon "Of course you aren't."
    show ep5 angels_046 with d
    simon "Charity..."
    show ep5 angels_047 with d
    simon "Wait... That club has been around for quite some time, hasn't it?"
    show ep5 angels_048 with d
    devilla "I think so. The place is quite old."
    show ep5 angels_047 with d
    simon "Why are you expanding now of all times?"
    simon "Do you buy sex toys from a certain woman who owns a beach house?"
    simon "Do you have an event to attend soon?"
    show ep5 angels_049 with d
    devilla "Whoa, whoa. Calm down, tiger!"
    devilla "So many questions!"
    devilla "Still..."
    show ep5 angels_048 with d
    devilla "How do you know all that?"
    show ep5 angels_050 with d
    devilla "We have an agreement to send escorts to a charity ball."
    devilla "They always ask for our girls."
    show ep5 angels_047 with d
    simon "So, the Hell Angels are going to be there?"
    show ep5 angels_048 with d
    devilla "Perhaps..."
    devilla "Where are you going with this?"
    menu:
        "Ask Devilla for help"(True):
            $ ep5_angels_ask_devilla_for_help = True
            $ player_choice("ep5_angels_ask_devilla_for_help:true")
            if choice_made("ep3_07_cafe2_agree_to_help") or choice_made("ep4_susanhome_accept_the_job"):
                show ep5 angels_051 with d
                simon "(I've already got my ticket to the ball.)"
                simon "(But it would be nice to have some help on the inside.)"
            else:
                show ep5 angels_052 with d
                simon "Could you help me get into the ball?"
                show ep5 angels_053 with d
                devilla "Get you in?"
                devilla "What would you want to do at a charity ball?"
            $ debug_other_paths()
            show ep5 angels_054 with d
            simon "I'm looking for someone... Maybe you could help."
            show ep5 angels_055 with wiperight
            devilla "Who are you looking for? Do I know them?"
            show ep5 angels_056 with d
            simon "It's my father."
            simon "He disappeared a few years back, and this ball is in his honor."
            show ep5 angels_057 with d
            devilla "I see..."
            if choice_made("ep3_04_challenge_won"):
                show ep5 angels_058 with d
                devilla "Well normally... I'm not one to grant favors."
                devilla "But you passed our test, so you are entitled to a prize."
                show ep5 angels_059 with d
                devilla "Which you used to free your friend..."
                show ep5 angels_060 with d
                devilla "But Angela kept insisting it was a noble request and that you deserved better."
                devilla "Honestly, I don't know what she sees in you..."
                devilla "But for her sake, I'll help."
                show ep5 angels_061 with d
                simon "I have to admit I'm a bit offended, but I accept the help."
                show ep5 angels_062 with d
                devilla "I guess you're not so bad."
                if choice_made("ep3_07_cafe2_agree_to_help") or choice_made("ep4_susanhome_accept_the_job"):
                    show ep5 angels_063 with d
                    simon "I'll be at the ball, so let me give you some details about my father."
                    simon "Anything you can learn will help me out."
                    show ep5 angels_064 with d
                    devilla "We've got a deal."
                    show ep5 angels_086 with d
                    devilla "Anyway..."
                else:
                    show ep5 angels_065 with d
                    devilla "Anyway, let's meet up tomorrow at 8 pm in front of the club."
                    devilla "From there, we can head to the ball."
                    show ep5 angels_066 with d
                    simon "Thank you, Devilla."
                    show ep5 angels_086 with d
                    devilla "Anyway..."
                $ debug_other_paths()
            else:
                show ep5 angels_067 with d
                devilla "I can't do that though."
                devilla "If they found out we were smuggling someone into the dance, that would destroy our reputation."
                show ep5 angels_068 with d
                devilla "Unless..."
                show ep5 angels_069 with d
                simon "Unless...?"
                show ep5 angels_070 with d
                devilla "Unless you were an employee of ours."
                show ep5 angels_071 with d
                simon "I feel like you're tricking me into working for you."
                show ep5 angels_070 with d
                devilla "Oh, no. No tricks."
                devilla "It's straight up blackmail."
                devilla "So, what do you say?"
                menu:
                    "Accept Devilla's job"(True):
                        $ ep5_angels_accept_devillas_job = True
                        $ player_choice("ep5_angels_accept_devillas_job:true")
                        show ep5 angels_063 with d
                        simon "Fine."
                        simon "I don't think I have much of a choice at this point."
                        show ep5 angels_064 with d
                        devilla "Excellent!"
                        show ep5 angels_072 with d
                        devilla "You just made a deal with Devilla!"
                        show ep5 angels_073 with d
                        simon "Huh...?"
                        show ep5 angels_086 with d
                        devilla "Anyway..."
                    "Don't accept the job":
                        $ ep5_angels_not_accept_the_job = True
                        $ player_choice("ep5_angels_not_accept_the_job:true")
                        simon "I don't know..."
                        simon "I think I'll try another way."
                        devilla "Your loss."
                        show ep5 angels_086 with d
                        devilla "Anyway..."
                $ debug_other_path()
            $ debug_other_paths()
            show ep5 angels_087 with d
            devilla "There's still a lot of work to be done."
            show ep5 angels_088 with d
            devilla "By the way, I heard you met our new girl."
            show ep5 angels_089 with d
            simon "Are you talking about Gabby?"
            show ep5 angels_090 with d
            devilla "That's right."
            devilla "What did you think of her?"
            show ep5 angels_091 with d
            simon "She's cool."
            simon "I hope she makes a good addition to the team."
            show ep5 angels_090 with d
            devilla "Good to hear."
            devilla "If you meet any other girls with potential, let me know."
            show ep5 angels_092 with d
            devilla "I imagine you must have some pretty friends."
            show ep5 angels_093 with d
            simon "Well, I do, but..."
            show ep5 angels_094 with d
            simon "Wait, potential for what?"
            show ep5 angels_095 with d
            devilla "Hmm..."
            show ep5 angels_096 with d
            devilla "That's a discussion for another time."
            devilla "Bye, [name]..."
            show ep5 angels_097 with d
            simon "(I'd better be getting out of here too.)"
        "Don't ask Devilla for help":
            $ ep5_angels_dont_ask_devilla_for_help = True
            $ player_choice("ep5_angels_dont_ask_devilla_for_help:true")
            show ep5 angels_074 with d
            simon "Never mind."
            simon "I just had this crazy idea, but it's really nothing."
            show ep5 angels_075 with d
            devilla "Well, there's still a lot of work to be done."
            show ep5 angels_076 with d
            devilla "By the way, I heard you met our new girl."
            show ep5 angels_077 with d
            simon "Are you talking about Gabby?"
            show ep5 angels_078 with d
            devilla "That's right."
            devilla "What did you think of her?"
            show ep5 angels_079 with d
            simon "She's cool."
            simon "I hope she makes a good addition to the team."
            show ep5 angels_078 with d
            devilla "Good to hear."
            devilla "If you meet any other girls with potential, let me know."
            show ep5 angels_080 with d
            devilla "I imagine you must have some pretty friends."
            show ep5 angels_081 with d
            simon "Well, I do, but..."
            show ep5 angels_082 with d
            simon "Wait, potential for what?"
            show ep5 angels_083 with d
            devilla "Hmm..."
            show ep5 angels_084 with d
            devilla "That's a discussion for another time."
            devilla "Bye, [name]..."
            show ep5 angels_085 with d
            simon "(I'd better be getting out of here too.)"
    $ debug_other_path()
    stop music fadeout 5
    jump ep5_15_lilycall