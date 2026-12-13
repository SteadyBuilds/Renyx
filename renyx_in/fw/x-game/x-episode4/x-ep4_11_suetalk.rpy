label ep4_11_suetalk:
    if not choice_made('ep2_sue_stop') and not choice_made_skip_debug('ep4_susanhome_suespy1') and not choice_made_skip_debug('ep4_susanhome_suespy2'):
        show ep4 suetalk_001 with long_fade
        sue "Hey, dipshit." (what_italic=True)
        play music tell_me_lies fadein 2 volume 0.37
        show ep4 suetalk_002 with d
        simon "What the...?"
        show ep4 suetalk_003 with d
        sue "Yeah, I'm talking to you."
        show ep4 suetalk_004 with d
        sue "Is it true?"
        show ep4 suetalk_005 with d
        simon "Is what true?"
        show ep4 suetalk_006 with d
        sue "Do you really have amnesia?"
        show ep4 suetalk_007 with d
        simon "(Of course! She must not have heard!)"
        show ep4 suetalk_008 with d
        simon "Where did you find this?"
        show ep4 suetalk_009 with d
        sue "I went through auntie's things while the two of you were having your chat."
        show ep4 suetalk_010 with d
        sue "Why didn't you tell me?"
        show ep4 suetalk_011 with d
        simon "It's not something I go around telling people as soon as I meet them."
        simon "But yeah, it's true."
        show ep4 suetalk_012 with d
        sue "So you really don't remember most of your past."
        show ep4 suetalk_013 with d
        simon "That's right..."
        show ep4 suetalk_014 with d
        sue "Then it's like you were born yesterday."
        show ep4 suetalk_015 with d
        simon "I mean, when you put it like that..."
        show ep4 suetalk_016_1 with d
        pause 0.5
        show ep4 suetalk_016 with d
        sue "Have you ever learned how to drive?"
        play sound door_car
        show ep4 suetalk_017 with d
        simon "I'm not sure."
        play sound door_car2
        show ep4 suetalk_018 with d
        sue "Good."
        sue "Hop in."
        show ep4 suetalk_019 with d
        simon "What are you doing?"
        show ep4 suetalk_020 with d
        sue "I'm being nice."
        sue "I'll give you a lift back to the campus."
        show ep4 suetalk_021 with d
        sue "But first, I'm going to teach you a few things about driving."
        show ep4 suetalk_022 with d
        simon "What?! But I don't know the first thing about —"
        show ep4 suetalk_023 with d
        sue "You don't actually know if you know or not. Isn't that right?"
        show ep4 suetalk_024 with d
        simon "Come again?"
        show ep4 suetalk_025 with d
        sue "My point exactly."
        sue "Come on."
        show ep4 suetalk_026 with d
        sue "There streets are pretty empty around this time."
        show ep4 suetalk_027 with fade
        sue "And don't worry. I'm not going to let you drive on the road or anything."
        sue "I just want you to figure something out."
        show ep4 suetalk_028 with d
        sue "What do you say?"
        menu:
            "Drive"(True):
                $ ep4_suetalk_so_lets_go = True
                $ player_choice("ep4_suetalk_so_lets_go:true")
                $ points_sue += 1
                show ep4 suetalk_029 with d
                simon "I can do this!"
                show ep4 suetalk_030 with d
                sue "So first, you have to —"
                play sound car_accelerating volume 0.8 
                show ep4 suetalk_031 with d
                simon "Relax."
                simon "I got this."
                show ep4 suetalk_032 with d
                pause 0.7
                show ep4 suetalk_033 with d
                pause 0.7
                stop sound fadeout 1
                show ep4 suetalk_034 with d
                simon "So?"
                show ep4 suetalk_035 with d
                sue "Wow."
                sue "You did absolutely everything wrong."
                show ep4 suetalk_036 with d
                sue "But it was cute of you to try."
            "Don't drive":
                $ ep4_suetalk_you_better_drive = True
                $ player_choice("ep4_suetalk_you_better_drive:true")
                show ep4 suetalk_037 with d
                simon "I don't know, Sue."
                simon "It doesn't seem like a great idea to me."
                show ep4 suetalk_038 with d
                sue "Pussy."
                show ep4 suetalk_039 with d
                sue "Fine, I didn't know where I was going with this anyway."
        show ep4 suetalk_040 with d
        sue "Let me."
        show ep4 suetalk_041 with d
        simon "Oh..."
        show ep4 suetalk_042 with d
        simon "(Nice.)"
        show ep4 suetalk_043 with d
        sue "Dumbass."
        play sound engine_start volume 0.8 
        show ep4 suetalk_044 with d
        simon "Hehe."
        stop sound fadeout 3
        show ep4 suetalk_045 with long_fade
        simon "So..."
        show ep4 suetalk_046 with d
        simon "Where's all this compassion coming from all of a sudden?"
        show ep4 suetalk_047 with d
        simon "You looked a little unwound back there."
        show ep4 suetalk_048 with d
        sue "Yeah. But then when I found out about your amnesia, I had a thought."
        show ep4 suetalk_049 with d
        sue "I can't exactly blame you for things you don't even remember."
        show ep4 suetalk_050 with d
        sue "I don't have the right."
        show ep4 suetalk_051 with d
        sue "So I decided to do something nice for a change."
        show ep4 suetalk_052 with d
        simon "By driving me to college?"
        play sound car_engine_off volume 0.4
        show ep4 suetalk_053 with d
        sue "Yeah..."
        sue "But I wanted to take you somewhere first."
        show ep4 suetalk_054 with d
        stop music fadeout 3
        sue "Auntie thinks her house has the best view around."
        sue "But I know another place."
        play sound door_car
        show ep4 suetalk_055 with d
        sue "We're here."
        play sound beach fadein 2 volume 0.16 loop
        show ep4 suetalk_056 with fade
        simon "Wow. Not bad."
        show ep4 suetalk_057 with d
        sue "Take a closer look."
        show ep4 suetalk_058 with d
        simon "What are we doing out here?"
        stop sound fadeout 5
        show ep4 suetalk_059 with d
        queue music [is_it_alright, could_i_believe] volume 0.4
        sue "I usually come out here to think."
        sue "And I've been thinking..."
        show ep4 suetalk_060 with d
        sue "Accidents aren't usually good things, but you had a chance to start over with yours."
        sue "And I know it wasn't your choice."
        show ep4 suetalk_061 with d
        sue "But right now, I do have a choice."
        show ep4 suetalk_062 with d
        sue "My parents never cared much for me."
        sue "I was pretty much always home alone."
        sue "Uncle Charlie was the only person in my family to ever make me smile."
        show ep4 suetalk_063 with d
        sue "So after he was out of the picture, things with my parents got even worse."
        show ep4 suetalk_064 with d
        sue "But I might have been making things difficult for them as well."
        sue "That's why I want to forget all of this about Aunt Susan."
        sue "I don't want you to investigate her anymore."
        show ep4 suetalk_065 with d
        simon "Consider it done."
        simon "I've heard everything she's got to say anyway."
        show ep4 suetalk_066 with d
        simon "It's nice to know more about you though."
        simon "The not-so-good experiences also form part of who we are."
        show ep4 suetalk_067 with d
        simon "And I'm sorry about your parents."
        simon "I had no idea they were like that."
        show ep4 suetalk_068 with d
        sue "It's like I'm not even there."
        show ep4 suetalk_069 with d
        sue "I could — I don't know — take an elephant home, and they wouldn't bat an eyelash."
        sue "They'd never notice."
        show ep4 suetalk_070 with d
        simon "(Oh...)"
        show ep4 suetalk_071 with d
        simon "What if, instead of an elephant, it were a person?"
        show ep4 suetalk_072 with d
        sue "It'd be like they were invisible."
        show ep4 suetalk_073 with d
        sue "Why? You need a place to crash or something?"
        menu:
            "Ask to stay at her place"(True) if points_sue >= 7 or config.developer:
                $ ep4_sue_invite = True
                $ player_choice("ep4_sue_invite:true")
                show ep4 suetalk_074 with d
                simon "Kind of, yeah."
                show ep4 suetalk_075 with d
                sue "Oh really?"
                show ep4 suetalk_076 with d
                simon "Please?"
                simon "Just until I can find another place."
                show ep4 suetalk_077 with d
                sue "Why? What happened to your old place?"
                show ep4 suetalk_078 with d
                simon "Well..."
                show ep4 suetalk_079 with d
                sue "You know what? I don't even want to know."
                show ep4 suetalk_080 with d
                sue "All right. You can stay with me for a few days."
                show ep4 suetalk_081 with d
                simon "Really?"
                show ep4 suetalk_082 with d
                sue "Yeah, but don't be getting any ideas."
                sue "You cook your own food and tidy up after yourself."
                show ep4 suetalk_083 with d
                sue "I'm no one's maid."
                show ep4 suetalk_084 with d
                simon "Thank you, Sue."
                simon "I can take care of myself."
                show ep4 suetalk_085 with d
                simon "Are you sure your parents won't care?"
                show ep4 suetalk_086 with d
                sue "If they do notice you... all the better."
                sue "They'd be pretty pissed, but they wouldn't say anything about it to you."
                show ep4 suetalk_087 with d
                simon "Got it."
                show ep4 suetalk_088 with d
                simon "And for the record, you'd make a terrible maid."
                show ep4 suetalk_089 with d
                sue "What? I'd be a killer maid if I put my mind to it."
                show ep4 suetalk_090 with d
                simon "Hmmm..."
                show ep4 suetalk_091 with d
                sue "What's going on in that filthy mind of yours?"
                show ep4 suetalk_092 with white_fade
                simon "Nothing..."
                show ep4 suetalk_093 with d
                sue "Right. I bet it was something dirty."
                show ep4 suetalk_094 with white_fade
                simon "No way."
                show ep4 suetalk_095 with d
                sue "Yeah?"
                show ep4 suetalk_096 with d
                sue "What's this then?"
                show ep4 suetalk_097 with d
                sue "I took you in as my roommate less than a minute ago, and you're already thinking about screwing me?"
                menu:
                    "Yeah"(True):
                        $ ep4_suetalk_yea = True
                        $ player_choice("ep4_suetalk_yea:true")
                        jump ep4_12_suesex
                    "No, sorry":
                        $ ep4_suetalk_no = True
                        $ player_choice("ep4_suetalk_no:true")
                        pass
            "Don't ask":
                $ ep4_suetalk_do_not_ask = True
                $ player_choice("ep4_suetalk_do_not_ask:true")
                show ep4 suetalk_098 with d
                simon "No. Forget I even mentioned it."
                show ep4 suetalk_099 with d
                sue "Are you okay?"
                show ep4 suetalk_100 with d
                simon "Yes and no."
                simon "But I'll be fine."
                show ep4 suetalk_101 with d
                simon "At the moment, I'd prefer to talk about something else."
                show ep4 suetalk_102 with d
                sue "If you say so."
                show ep4 suetalk_103 with d
                sue "You seem really tense and anxious."
                sue "Do you really have that much going on in that mind of yours?"
                show ep4 suetalk_104 with d
                simon "Yeah, I've got a lot going on involving my dad, Susan, and a few other people."
                show ep4 suetalk_105 with d
                sue "Hmm. Look at you self-reflecting."
                sue "I thought men let their helmet heads do all the thinking."
                show ep4 suetalk_106 with d
                simon "We only think about sex ninety percent of the time."
                simon "The other ten percent is devoted to other matters."
                show ep4 suetalk_107 with d
                sue "Is that so?"
                show ep4 suetalk_097 with d
                sue "And what if I do this?"
                sue "Where does your mind go?"
                menu:
                    "The ninety percent (Sex)"(True):
                        $ ep4_suetalk_90 = True
                        $ player_choice("ep4_suetalk_90:true")
                        jump ep4_12_suesex
                    "The ten percent (Other matters)":
                        $ ep4_suetalk_10 = True
                        $ player_choice("ep4_suetalk_10:true")
                        pass
        show ep4 suetalk_108 with d
        simon "Sorry, Sue."
        simon "My mind went somewhere else for a moment."
        show ep4 suetalk_109 with d
        sue "Oh? Somewhere serious?"
        show ep4 suetalk_110 with d
        simon "Yeah. You're not the only one with family issues."
        show ep4 suetalk_111 with d
        sue "What happened to your father anyway?"
        show ep4 suetalk_112 with d
        simon "That's the question I've been asking myself these past few years."
        show ep4 suetalk_113 with d
        sue "Right..."
        show ep4 suetalk_114 with d
        sue "I think we're both obsessed over our father figures."
        stop sound fadeout 5
        show ep4 suetalk_115 with d
        simon "You're probably the only person who really gets me."
        show ep4 suetalk_116 with d
        sue "I guess so."
        show ep4 suetalk_117 with d
        simon "You know... you can be pretty sweet when you want to be."
        stop music
        play sound hitting_leather
        show ep4 suetalk_118 with hpunch
        simon "Ouch!"
        show ep4 suetalk_119 with d
        simon "Why'd you have to go and do that?!"
        show ep4 suetalk_120 with d
        sue "Dumbass."
        play sound door_car
        show ep4 suetalk_121 with d
        simon "Ouch..."
        play sound door_car2
        show ep4 suetalk_122 with d
        sue "Come on. I'll take you back."
        show ep4 suetalk_123 with d
        simon "Ah, right!"
        show ep4 suetalk_124 with wipedown
        simon "Thanks for that, by the way."
    else:
        show ep4 suetalk_125 with long_fade
        simon "(That sure ended well.)"
        play music game_changer_2 volume 0.45
        play sound engine volume 0.5 
        show ep4 suetalk_126 with None
        simon "What the — ?"
        play sound car_fast volume 0.5
        show ep4 suetalk_127 with None
        pause 1.5
        show ep4 suetalk_128 with vpunch
        stop sound fadeout 3
        sue "Asshole!"
        show ep4 suetalk_129 with d
        simon "What the fuck...?"
        show ep4 suetalk_130 with d
        simon "(She's insane!)"
        stop music fadeout 3
        show ep4 suetalk_131 with d
        simon "(Goddamn. What a giant waste of time.)"
        simon "(At least it's still early.)"
        show ep4 suetalk_132 with long_fade
        simon "(I hope this day gets a whole lot better.)"
        show ep4 suetalk_133 with fade
        simon "(At least I'll get to campus early.)"
    jump ep4_13_hometoschool