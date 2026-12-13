label ep3_25_chloetalk:
    play sound door_closet_close volume 0.5
    stop music
    show ep3 sat_chloetalk_001 with long_fade
    play music late_at_night volume 0.5
    simon "(Better not dwell on everything that just happened...)"
    show ep3 sat_chloetalk_002 with d
    simon "(I have to focus on what I'm going to say to Lily tomorrow.)"
    show ep3 sat_chloetalk_003 with d
    simon "(It's amazing how all it took for my thoughts to go straight back to Lily was being alone for one second.)"
    show ep3 sat_chloetalk_002 with d
    simon "(I have to find out what happened before this consumes me.)"
    chloe "I'm back!"
    play sound car_door_open volume 0.7
    show ep3 sat_chloetalk_004 with d
    simon "(Wow!)"
    play sound panties_off_1 volume 0.5
    show ep3 sat_chloetalk_005 with d
    chloe "So..."
    show ep3 sat_chloetalk_006 with d
    chloe "Did you think about what you're going to say to Lily?"
    show ep3 sat_chloetalk_007 with d
    simon "(She's acting like nothing crazy just had happened!)"
    show ep3 sat_chloetalk_008 with d
    simon "Not yet..."
    show ep3 sat_chloetalk_009 with d
    chloe "We'll think of something."
    chloe "The important thing is that you have to confront her."
    show ep3 sat_chloetalk_010 with d
    simon "Confront her... That's right."
    simon "I have to talk to her face-to-face about this."
    show ep3 sat_chloetalk_011 with d
    chloe "The difficult part now is explaining how you learned she had something to do with your father's disappearance'."
    show ep3 sat_chloetalk_012 with d
    simon "I can always say that I remembered something."
    show ep3 sat_chloetalk_013 with d
    chloe "That might work, but she also might get a bit suspicious."
    show ep3 sat_chloetalk_014 with d
    simon "At this point, who cares what she thinks?"
    show ep3 sat_chloetalk_013 with d
    chloe "True."
    show ep3 sat_chloetalk_015 with d
    chloe "See? You found your approach!"
    show ep3 sat_chloetalk_016 with d
    simon "I did! Thanks, Chloe."
    show ep3 sat_chloetalk_017 with d
    chloe "Now just follow your instincts..."
    show ep3 sat_chloetalk_018 with d
    chloe "... Then everything will turn out all right."
    show ep3 sat_chloetalk_019 with d
    simon "(She must be pretty tired... I think we'd better get some sleep.)"
    show ep3 sat_chloetalk_020 with d
    simon "Um, Chloe? It's getting late..."
    show ep3 sat_chloetalk_021 with d
    chloe "It is. I think we'd better get some shut-eye."
    if choice_made('ep3_sat_chloesex_remove_clothes'):
        play sound bed_movement_5 volume 0.3
        show ep3 sat_chloetalk_011 with d
        chloe "But before that..."
        chloe "Everything we did just a second ago..."
        show ep3 sat_chloetalk_019 with d
        chloe "Thank you for not judging me."
        show ep3 sat_chloetalk_028 with d
        chloe "I sometimes feel guilty for being like that."
        chloe "But it felt so good."
        show ep3 sat_chloetalk_011 with d
        chloe "Should I feel bad about it?"
        menu:
            "I don't think so"(True):
                $ ep3_chloetalk_no = True
                $ player_choice("ep3_chloetalk_no:true")
                show ep3 sat_chloetalk_012 with d
                simon "I don't think so."
                simon "If it makes you feel good and no one gets hurt, there's nothing to feel bad about."
                show ep3 sat_chloetalk_022 with d
                chloe "Thanks, [name]! You're the best."
                $ points_chloe += 1
            "A little":
                $ ep3_chloetalk_yes = True
                $ player_choice("ep3_chloetalk_yes:true")
                show ep3 sat_chloetalk_012 with d
                simon "I've never met anyone like you, so I can't really say for sure."
                show ep3 sat_chloetalk_013 with d
                simon "It was... unusual."
                simon "Even a little scary at times."
                show ep3 sat_chloetalk_022 with d
                chloe "Well..."
                chloe "You've got nothing to be scared of."
            "Maybe about the lying part":
                $ ep3_chloetalk_maybe = True
                $ player_choice("ep3_chloetalk_maybe:true")
                show ep3 sat_chloetalk_006 with d
                simon "I don't think so, but you did lie to me about your parents."
                simon "Though it was part of the whole experience, I think you could've been more upfront about what was going on."
                show ep3 sat_chloetalk_016 with d
                simon "No hard feelings though. And no regrets."
                show ep3 sat_chloetalk_022 with d
                chloe "Thanks, [name]! I'll work on that part."
        show ep3 sat_chloetalk_022 with d
        chloe "Zzzzz."
        show ep3 sat_chloetalk_023 with d
        simon "(She didn't get another word out! Must have really worn herself out.)"
        show ep3 sat_chloetalk_024 with d
        simon "(Maybe I should hold off on sleep though.)"
        simon "(Only now in this moment of silence am I really able to reflect on what's going on.)"
        play sound bed_movement_1 volume 0.7
        show ep3 sat_chloetalk_025 with d
        simon "(Sorry, Chloe...)"
        show ep3 sat_chloetalk_026 with d
        simon "(... But I'm not going to watch you sleep.)"
        show ep3 sat_chloetalk_027 with d
        simon "(I need to go over my plan.)"
        play sound door_closing2 volume 0.7
        show black
    else:
        show ep3 sat_chloetalk_028 with d
        chloe "I mean, you must be tired too, right?"
        chloe "You can stay in my room if you'd like..."
        play sound bed_movement_1 volume 0.7
        show ep3 sat_chloetalk_029 with d
        simon "That's not necessary. I'll take the sofa."
        show ep3 sat_chloetalk_030 with d
        simon "It's not like I'm going to be able to sleep anyway."
        play sound door_closing2 volume 0.7
        show black
    jump ep3_26_decision