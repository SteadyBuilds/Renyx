label ep3_24_chloesex:
play sound wood_stairs_up volume 0.7
show ep3 sat_chloesex_001_2 with fade
chloe "I'm just going to get a few things from my room and change into something more comfortable."
simon "Right! Of course."
show ep3 sat_chloesex_002 with d
stop sound
simon "Huh?"
show ep3 sat_chloesex_003 with d
simon "Oh! Did you record all that?"
simon "What a good idea. Now we can review the tape later."
play sound door_closet_close volume 0.7
show ep3 sat_chloesex_004 with fade
simon "Oh..."
show ep3 sat_chloesex_005 with d
simon "(Focus, [name]. She's just a friend.)"
show ep3 sat_chloesex_006 with d
simon "(Also, she's into women.)"
show ep3 sat_chloesex_007 with d
chloe "[name]... I think there's something we need to talk about."
play sound bed_movement_1 volume 0.7
show ep3 sat_chloesex_008 with d
chloe "Have a seat."
play sound bed_movement_5 volume 0.3
show ep3 sat_chloesex_009 with d
chloe "About the video..."
show ep3 sat_chloesex_010 with d
chloe "I want to apologize."
show ep3 sat_chloesex_011 with d
simon "Right, what was that all about?"
show ep3 sat_chloesex_012 with d
chloe "It's a bit embarrassing to admit, but I like to watch people..."
show ep3 sat_chloesex_013 with d
chloe "... during their..."
show ep3 sat_chloesex_014 with d
chloe "... most intimate moments."
show ep3 sat_chloesex_015 with d
simon "Wow, Chloe, that's kind of —"
play sound chair_fabric_5 volume 0.3
show ep3 sat_chloesex_016 with d
chloe "I know! It's wrong! But I like watching people."
show ep3 sat_chloesex_017 with d
chloe "I try to control myself, but..."
show ep3 sat_chloesex_018 with d
stop music fadeout 4
chloe "... I like to watch."
show ep3 sat_chloesex_019 with d
simon "(What?! What's going on? Is she hitting on me? Isn't she a lesbian?)"
simon "(What should I do?)"
menu:
    "Let her keep going"(True) if config.developer or _in_replay or chose('points_chloe', 8):
        label ep3_24_chloesex_keepgoing:
        $ ep3_sat_chloesex_continue = True
        $ player_choice("ep3_sat_chloesex_continue:true")
        show ep3 sat_chloesex_020 with d
        simon "Well..."
        simon "... I like watching too."
        play music the_mirror fadein 1 volume 0.5
        show ep3 sat_chloesex_021 with d
        chloe "Oh! I knew you'd get me!"
        show ep3 sat_chloesex_022 with d
        simon "But, wait, didn't you say you're into women?"
        show ep3 sat_chloesex_023 with d
        chloe "Of course I am! But I'm into men as well!"
        show ep3 sat_chloesex_024 with d
        chloe "I don't care too much about the equipment they're packing..."
        show ep3 sat_chloesex_025 with d
        chloe "As long as I can watch..."
        show ep3 sat_chloesex_026 with d
        chloe "... and be watched."
        show ep3 sat_chloesex_027 with d
        chloe "I saw the way you looked at me."
        show ep3 sat_chloesex_028 with d
        chloe "I know I'm no Lily or Susan. But still..."
        show ep3 sat_chloesex_029 with d
        chloe "Will you watch me, [name]?"
        show ep3 sat_chloesex_030 with d
        simon "Of course I'll watch you, Chloe."
        simon "I've been watching this whole time."
        show ep3 sat_chloesex_029 with d
        chloe "Really? This isn't weird for you?"
        play sound bed_movement_1 volume 0.7
        show ep3 sat_chloesex_031 with d
        simon "You can show me everything."
        show ep3 sat_chloesex_032 with d
        simon "Show me your most intimate moments."
        show ep3 sat_chloesex_033 with d
        chloe "You know how nice it is to feel..."
        play sound jeans_off_2 volume 0.5
        show ep3 sat_chloesex_034 with d
        chloe "... accepted."
        show ep3 sat_chloesex_035 with d
        simon "(Wow...)"
        play sound panties_off_1 volume 0.4
        show ep3 sat_chloesex_036 with d
        simon "(She's so...)"
        show ep3 anim_sat_chloesex_037 with d
        simon "Gorgeous..."
        show ep3 sat_chloesex_038 with d
        chloe "Do you really think so?"
        show ep3 sat_chloesex_039 with d
        simon "Of course I do."
        simon "And I want to see more."
        show ep3 sat_chloesex_040 with d
        chloe "Yes! That's exactly what I was hoping for!"
        show ep3 sat_chloesex_041 with d
        chloe "And since that's the case, you won't mind if I do this..."
        show ep3 sat_chloesex_042 with d
        chloe "Ahhh..."
        show ep3 sat_chloesex_043 with d
        chloe "I want you to watch me in my most intimate of moments..."
        show ep3 sat_chloesex_044 with d
        chloe "Ahhhhhh!"
        show ep3 sat_chloesex_045 with d
        chloe "Mmmmm..."
        show ep3 sat_chloesex_046 with d
        chloe "Ah... This is so inappropriate... I feel so... dirty!"
        play sound bed_sit_down volume 0.3
        show ep3 sat_chloesex_047 with d
        simon "So that's what you're into."
        show ep3 sat_chloesex_048 with d
        chloe "It feels so good to be watched."
        chloe "Knowing that at any moment someone could catch us."
        chloe "By the way..."
        show ep3 sat_chloesex_049 with d
        chloe "... I lied about my parents being out of town."
        show ep3 sat_chloesex_050 with d
        chloe "They could be back any minute."
        simon "What?!"
        show ep3 sat_chloesex_049 with d
        chloe "Isn't it more exciting that way?"
        chloe "Knowing they might barge in with no warning at all?"
        play sound panties_off_1 volume 0.5
        show ep3 sat_chloesex_051 with d
        chloe "You should take off your clothes too."
        chloe "That way, the two of us are taking the risk together!"
        menu:
            "Remove clothes"(True):
                $ ep3_sat_chloesex_remove_clothes = True
                $ player_choice("ep3_sat_chloesex_remove_clothes:true")
                simon "It's risky, but okay."
                play sound jeans_off_2 volume 0.5
                show ep3 sat_chloesex_052 with d
                chloe "Excellent!"
                simon "What the...?!"
                play sound shirtoff3 volume 0.5
                show ep3 sat_chloesex_053 with d
                simon "(Wow! She's a completely different person when she's horny!)"
                simon "(Who would have thought that the girl from the library would be so kinky?!)"
                show ep3 sat_chloesex_054 with d
                chloe "Wow! You have a gorgeous body to take in!"
                show ep3 sat_chloesex_055 with d
                chloe "Ahhh... It makes me even more turned on!"
                show ep3 sat_chloesex_056 with d
                simon "I can help with that."
                show ep3 sat_chloesex_057 with d
                chloe "Not yet."
                chloe "I want to show you more."
                play sound chair_fabric_5 volume 0.3
                show ep3 sat_chloesex_058 with d
                simon "What are you doing?"
                show ep3 sat_chloesex_059 with d
                chloe "But like I said..."
                play sound bed_sit_down volume 0.6
                show ep3 sat_chloesex_060 with hpunch
                chloe "... I like watching and being watched."
                show ep3 sat_chloesex_061 with d
                chloe "I want to see you in an intimate moment too."
                chloe "I want to watch you play with yourself."
                show ep3 sat_chloesex_062 with d
                chloe "But don't worry, I'll be doing the same."
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_063_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_063_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_063 with d
                simon "Well, in that case..."
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_064_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_064_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_064 with d
                chloe "Ahhh... It's better than I ever could have imagined."
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_063_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_063_var1_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_063_var1 with d
                simon "So this is the kind of thing you fantasize about?"
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_063_var2_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_063_var2_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_063_var2 with d
                chloe "Yes..."
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_066 with d
                chloe "It's so wrong, isn't it?"
                show ep3 sat_chloesex_067 with d
                chloe "You must be thinking..."
                show ep3 sat_chloesex_068 with d
                chloe "... I'm one hell of a..."
                show ep3 sat_chloesex_069 with d
                chloe "... pervert."
                show ep3 sat_chloesex_070 with d
                simon "Sure do."
                show ep3 sat_chloesex_071 with d
                chloe "Oh, yes..."
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_064_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_064_var1_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_064_var1 with d
                chloe "Mmmmmmm... Yes!"
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_073 with hpunch
                chloe "Aaaaahhhhhhhh!"
                show ep3 sat_chloesex_074 with d
                simon "Chloe? Are you okay?"
                show ep3 sat_chloesex_075 with hpunch
                simon "Huh?"
                chloe "Thanks for watching me!"
                chloe "And for showing off at the same time."
                show ep3 sat_chloesex_076 with d
                simon "It was... a little out of the ordinary, but if you're happy..."
                show ep3 sat_chloesex_077 with d
                chloe "We're not done yet."
                show ep3 sat_chloesex_078 with d
                simon "Oh... Now things are heating up."
                show ep3 sat_chloesex_079 with d
                chloe "I'm so wet. Feel free to shove it all in at once."
                simon "Are you sure?"
                show ep3 sat_chloesex_080 with d
                chloe "Trust me."
                show ep3 sat_chloesex_079 with d
                simon "If you say so..."
                show ep3 sat_chloesex_081 with d
                chloe "Aaaaaahhh!"
                show ep3 sat_chloesex_082 with d
                chloe "That felt amazing..."
                show ep3 sat_chloesex_083 with d
                simon "Are you sure it's not too much?"
                show ep3 sat_chloesex_084 with d
                chloe "It's great! Keep going!"
                show ep3 sat_chloesex_085 with d
                simon "(She really is dripping wet. My dick slid right in.)"
                show ep3 sat_chloesex_086 with d
                simon "(But still, I feel a certain amount of friction when I bury myself in her.)"
                simon "(She's just so tight!)"
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_088_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_088_var1_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_088_var1 with d
                simon "(Yet so delicate... Who would have thought she'd be like this?)"
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_088_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_088_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_088 with d
                simon "(This petite body of hers hides secrets.)"
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_089 with d
                simon "(Maybe I should get her into bed and start unraveling them.)"
                play sound bed_sit_down volume 0.7
                show ep3 sat_chloesex_090 with d
                chloe "Ahh... What a good idea!"
                chloe "But I think you'll like my ideas a bit more..."
                show ep3 sat_chloesex_091 with d
                show ep3 sat_chloesex_092_1 with d
                show ep3 sat_chloesex_092_2 with d
                show ep3 sat_chloesex_092 with d
                simon "Holy shit!"
                show ep3 sat_chloesex_093 with d
                simon "How?!"
                simon "(I was still inside her when she did that!)"
                simon "(I could feel her pussy twisting around my cock!)"
                show ep3 sat_chloesex_092 with d
                simon "(What an amazing feeling!)"
                show ep3 sat_chloesex_094 with d
                chloe "So, is this better?"
                show ep3 sat_chloesex_095 with d
                simon "I didn't know that kind of move was even possible!"
                show ep3 sat_chloesex_094 with d
                chloe "Oh, that...?"
                show ep3 sat_chloesex_096 with d
                chloe "I was thinking about..."
                show ep3 sat_chloesex_097 with d
                chloe "... how you're going to see me now."
                show ep3 sat_chloesex_098 with vpunch
                simon "(MY GOD!)"
                simon "Aaaaahhh!"
                show ep3 sat_chloesex_099 with d
                chloe "Aaaaaahhh!"
                show ep3 sat_chloesex_100 with d
                chloe "(I think this time, it might have been too much...)"
                chloe "(But it was worth it!)"
                simon "Wow, you almost got me with that..."
                show ep3 sat_chloesex_101 with d
                show ep3 sat_chloesex_102_1 with d
                show ep3 sat_chloesex_102_2 with d
                show ep3 sat_chloesex_102 with d
                chloe "Really?!"
                simon "(She did it again!)"
                chloe "Are you almost there?"
                show ep3 sat_chloesex_103 with d
                chloe "I think I can help you finish..."
                show ep3 sat_chloesex_104 with d
                simon "Oh yeah? What do you have in mind?"
                show ep3 sat_chloesex_103 with d
                chloe "Nothing..."
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_105_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_105_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_105 with d
                chloe "I just thought about staying here on top of you, wiggling my ass until you came."
                if choice_made('ep2_dictionarygirl'):
                    simon "Looks like Dictionary Girl has been looking up some adult words..."
                else:
                    simon "Good choice of words..."
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_106 with d
                chloe "It's not something I would normally say..."
                chloe "But you know how people are. They act differently when they're not being watched."
                show ep3 sat_chloesex_107 with d
                simon "But I'm watching you."
                show ep3 sat_chloesex_106 with d
                chloe "I'm letting you watch me! So I can act however I want."
                show ep3 sat_chloesex_108 with d
                chloe "Now... Back to business..."
                show ep3 sat_chloesex_109 with d
                chloe "I want you to finish..."
                show ep3 sat_chloesex_110 with vpunch
                chloe "... inside me!"
                show ep3 sat_chloesex_111 with d
                chloe "Please... It's the last thing I'm going to ask you to do tonight!"
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_112_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_112_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_112 with d
                chloe "Cum inside me, [name]!"
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_105_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_105_var1_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_105_var1 with d
                simon "(How could I say no to a request like that?!)"
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_114 with d
                simon "Okay, Chloe, I'll give it to you..."
                show ep3 sat_chloesex_113 with vpunch
                simon "OH MY...!"
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_112_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_112_var1_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_112_var1 with d
                simon "I'm going to..."
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_112_var1_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_112_var2_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_112_var2 with d
                simon "Chloe..."
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_112_var3_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_112_var3_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_112_var3 with d
                simon "I can't hold on..."
                pause
                $ allow_voicefx = False
                if is_voice_installed:
                    play voicefx ep3_anim_sat_chloesex_112_var5_voicefx fadein 0.5 fadeout 0.5
                    play foley ep3_anim_sat_chloesex_112_var5_foley fadein 0.5 fadeout 0.5
                show ep3 anim_sat_chloesex_112_var5 with d
                chloe "Hmm?"
                pause
                stop foley
                stop voicefx
                show ep3 sat_chloesex_115 with d
                simon "(My cock is throbbing! I can't hold back anymore!)"
                chloe "Time to give it to me."
                show ep3 sat_chloesex_116 with vpunch
                pause 0.5
                show ep3 sat_chloesex_116 with vpunch
                pause 0.5
                show ep3 sat_chloesex_116 with vpunch
                simon "AAAAAAHHH!"
                show ep3 sat_chloesex_117 with d
                chloe "Mmmmmmm..."
                simon "Ahhh... Wow..."
                chloe "Whoa, you made quite the mess there..."
                chloe "Delectable..."
                play sound bed_movement_1 volume 0.5
                show ep3 sat_chloesex_118 with d
                simon "Phew..."
                show ep3 sat_chloesex_119 with d
                simon "Glad we finished before your parents arrived."
                show ep3 sat_chloesex_120 with d
                chloe "Oh, right... About that..."
                show ep3 sat_chloesex_121 with d
                chloe "They really are out of town and not coming back tonight."
                chloe "I just said that to make things more interesting."
                show ep3 sat_chloesex_122 with d
                simon "So you lied?"
                show ep3 sat_chloesex_121 with d
                chloe "I wouldn't say I lied exactly."
                show ep3 sat_chloesex_123 with d
                chloe "I just told a story to get us both into character."
                show ep3 sat_chloesex_124 with d
                simon "We got into character...?"
                simon "(I think she's still seeing things like they're happening in books.)"
                show ep3 sat_chloesex_125 with d
                chloe "Well, I'm going to take a shower and freshen up."
                chloe "Make yourself comfortable until I get back."
                $ renpy.end_replay()
            "Stop that" if not _in_replay:
                $ ep3_sat_chloesex_stop_that = True
                $ player_choice("ep3_sat_chloesex_stop_that:true")
                stop music fadeout 5
                show ep3 sat_chloesex_126 with d
                simon "Okay, Chloe, let's take it easy..."
                simon "Are your parents really coming back?"
                show ep3 sat_chloesex_127 with d
                chloe "Yes! Doesn't that make this so exciting?"
                show ep3 sat_chloesex_128 with d
                simon "How's that exciting?! We can't do this if they are!"
                show ep3 sat_chloesex_129 with d
                simon "What if they catch you like this?"
                simon "Your father would kill me!"
                show ep3 sat_chloesex_130 with d
                simon "Come on. You have to get dressed and..."
                show ep3 sat_chloesex_131 with d
                simon "How are you so calm?"
                show ep3 sat_chloesex_132 with d
                chloe "It wasn't true, [name]."
                simon "What?"
                show ep3 sat_chloesex_133 with d
                chloe "My parents aren't coming back tonight."
                chloe "I only said that to make this more interesting."
                show ep3 sat_chloesex_134 with d
                chloe "But it looks like I was wrong about you."
                show ep3 sat_chloesex_135 with d
                chloe "Let's pretend this never happened, okay?"
                show ep3 sat_chloesex_136 with d
                simon "(She lied...)"
                simon "(I could have... Oh well.)"
                $ renpy.end_replay()
    "Stop her" if not _in_replay:
        $ ep3_sat_chloesex_stop_her = True
        $ player_choice("ep3_sat_chloesex_stop_her:true")
        show ep3 sat_chloesex_137 with d
        simon "Look, Chloe... I think you're amazing..."
        show ep3 sat_chloesex_138 with d
        simon "... But I don't really know what's going on here..."
        simon "And honestly, I'm not in the right mood for any of it."
        simon "I hope you understand."
        show ep3 sat_chloesex_139 with d
        chloe "Of course. I shouldn't have said those things."
        chloe "There must be a lot on your mind right now."
        show ep3 sat_chloesex_140 with d
        simon "Thank you for understanding."
        show ep3 sat_chloesex_141 with d
        chloe "I'll go freshen up and let you breathe for a minute."
        chloe "Be right back."
        $ renpy.end_replay()
jump ep3_25_chloetalk