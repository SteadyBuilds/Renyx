label ep4_09_susanhome:
    play music blood_in_the_bayou fadeout 3 fadein 3 volume 0.45
    show ep4 susanhome_001 with long_fade
    simon "(This reminds me of that day with Sue.)"
    simon "(Sue seemed to think there was a lot of mystery surrounding Susan's place.)"
    show ep4 susanhome_001_1 with d
    pause
    play sound bus_brakes
    show ep4 susanhome_002 with d
    simon "(So far though, I haven't seen anything special about it.)"
    stop sound
    show ep4 susanhome_003 with d
    simon "(Except for this view maybe.)"
    show ep4 susanhome_004 with fade
    simon "(Oh, there she is.)"
    show ep4 susanhome_005 with d
    susan "Hi, [name]."
    susan "Thanks for dropping by."
    show ep4 susanhome_006 with d
    susan "Please come in."
    show ep4 susanhome_007 with d
    simon "(I wonder if she had another talk with Lily yesterday.)"
    simon "(Does Susan know I've snooped around her place twice now?)"
    show ep4 susanhome_008 with d
    simon "(The first time was when I came here with Sue.)"
    simon "(The second time was with Chloe's drone.)"
    show ep4 susanhome_009 with d
    susan "Please, have a seat."
    show ep4 susanhome_010 with d
    susan "Like I said on the phone, this won't take long."
    show ep4 susanhome_011 with d
    susan "But first things first..."
    susan "Are you all right? You haven't said a word."
    show ep4 susanhome_012 with d
    susan "Oh, I know why that might be!"
    susan "You're nervous because today is your first day of classes."
    susan "Is that it?"
    menu:
        "Agree with her":
            $ ep4_susanhome_to_agree = True
            $ player_choice("ep4_susanhome_to_agree:true")
            show ep4 susanhome_013 with d
            simon "Yep."
            simon "That's exactly it."
            if not choice_made('ep3_the_ride_tell_her_the_truth'):
                show ep4 susanhome_014 with d
                susan "Or is it really that you're nervous because you lied to me about Charlie?"
                show ep4 susanhome_015 with d
                simon "What are you talking about?"
                show ep4 susanhome_014 with d
                susan "You said you remembered him, but you weren't telling the whole truth."
                show ep4 susanhome_016 with d
                susan "It's funny because I usually know when someone's lying."
                susan "I guess I just wanted to believe you."
                show ep4 susanhome_017 with d
                susan "But after talking to Lily, I decided to investigate things further."
                susan "Charlie was on the phone when the accident happened."
                show ep4 susanhome_018 with d
                susan "He was talking to you, wasn't he?"
                susan "You called his phone more than a few times."
                show ep4 susanhome_019 with d
                susan "He wasn't the type to talk on the phone when he was driving."
                susan "He always said it was dangerous."
                show ep4 susanhome_020 with d
                susan "But you were very persistent, weren't you, [name]?"
                show ep4 susanhome_021 with d
                simon "I..."
                simon "I needed to talk to him."
            else:
                show ep4 susanhome_022 with d
                susan "But that's not all, is it?"
                show ep4 susanhome_014 with d
                susan "The last time we talked, you tried telling me that you remembered Charlie."
                susan "But I didn't listen. And now you probably don't trust me."
                show ep4 susanhome_023 with d
                simon "Well, do you believe me now?"
                show ep4 susanhome_024 with d
                susan "I do."
                show ep4 susanhome_025 with d
                susan "I found out he was talking on the phone at the time of the accident."
                susan "Was it with you?"
                menu:
                    "Yes, it was with me":
                        $ ep4_susanhome_yea = True
                        $ player_choice("ep4_susanhome_yea:true")
                        show ep4 susanhome_026 with d
                        simon "It was. I was so mad at him for some reason."
                        show ep4 susanhome_027 with d
                        simon "I think I might have been the reason he got distracted."
                    "Lie and say no":
                        $ ep4_susanhome_no = True
                        $ player_choice("ep4_susanhome_no:true")
                        $ points_susan -= 1
                        show ep4 susanhome_028 with d
                        simon "No. It must have been someone else."
                        show ep4 susanhome_029 with d
                        susan "Liar."
                        susan "It's as plain as the look on your face."
            play music big_man fadein 2 volume 0.45
            show ep4 susanhome_030 with vpunch
            sue "WHAT?!"
            show ep4 susanhome_031 with d
            sue "So it was your fault that my uncle..."
            show ep4 susanhome_032 with d
            sue "All of that was because of you!"
            show ep4 susanhome_033 with d
            simon "Sue!"
            simon "No, I —"
            show ep4 susanhome_034 with d
            sue "After everything auntie did for your father!"
            show ep4 susanhome_035 with d
            simon "What are you talking about?!"
            show ep4 susanhome_036 with d
            susan "*Sigh.* Sue, please..."
            susan "Go back to your room."
            show ep4 susanhome_037 with d
            sue "What?! Why?"
            show ep4 susanhome_038 with d
            sue "If anyone should go anywhere, it's him!"
            sue "He should go to jail!"
            show ep4 susanhome_039 with d
            susan "Sue, please."
            show ep4 susanhome_040 with d
            sue "Fuck this!"
            stop music fadeout 5 
            show ep4 susanhome_041 with d
            simon "Will she be okay?"
            show ep4 susanhome_042 with d
            susan "Eventually."
            show ep4 susanhome_043 with d
            simon "How about you? Aren't you going to yell at me too?"
            show ep4 susanhome_044 with d
            susan "I... I can't even process what's going on right now, [name]."
            show ep4 susanhome_045 with d
            simon "I've told you everything I know."
            simon "I guess you'll just have to think it over later."
            simon "But for now, I want to know what Sue meant by \"everything\" you did for my father."
            show ep4 susanhome_046 with d
            susan "Well..."
            show ep4 susanhome_047 with d
            susan "If we're going there, we'd better talk outside."
            susan "It's high time you found out what really happened to your father."
            jump ep4_09_susanhome_badending
        "Tell the truth"(True):
            $ ep4_susanhome_tell_the_truth = True
            $ player_choice("ep4_susanhome_tell_the_truth:true")
            show ep4 susanhome_059 with d
            simon "(What have I got to lose?)"
            show ep4 susanhome_060 with d
            simon "Have you talked to Lily the past few days?"
            show ep4 susanhome_061 with d
            susan "Huh?"
            susan "I mean, not today or yesterday, but she did drop by the day before that."
            show ep4 susanhome_062 with d
            simon "Good. Then you still don't know."
            show ep4 susanhome_063 with d
            susan "Still don't know what?"
            show ep4 susanhome_064 with d
            simon "I wanted to know more about my father, but no one would give me any straight answers."
            show ep4 susanhome_065 with d
            simon "Not you, not Lily, not my mother..."
            simon "So I decided to investigate it myself."
            show ep4 susanhome_066 with d
            simon "Let's just say, I know you know a lot more than you're letting on."
            show ep4 susanhome_067 with d
            susan "[name], we've talked about this."
            show ep4 susanhome_068 with d
            simon "No. We really haven't."
            simon "Otherwise, you would have told me about the \"awful things\" you guys did to my father."
            show ep4 susanhome_069 with d
            susan "What? How do you know about that?"
            susan "Have you been spying on me, [name]?"
            show ep4 susanhome_070 with d
            simon "I ha —"
            stop music fadeout 3
            show ep4 susanhome_071 with d
            sue "Shit."
            show ep4 susanhome_072 with d
            susan "Sue? You up and moving?"
            show ep4 susanhome_073 with d
            sue "Yeah. I just woke up."
            show ep4 susanhome_074 with d
            susan "Give me a second, [name]."
            show ep4 susanhome_075 with d
            susan "Is everything all right?"
            show ep4 susanhome_076 with d
            sue "I'm just a little dizzy is all."
            sue "Could you get me some water?"
            show ep4 susanhome_077 with d
            susan "Of course!"
            show ep4 susanhome_078 with d
            susan "I'll be right back."
            play music big_man fadein 3 volume 0.45
            show ep4 susanhome_079 with d
            sue "*Whispers.* Hey, moron!"
            show ep4 susanhome_080 with d
            sue "What in the fuck do you think you're doing?!"
            show ep4 susanhome_081 with d
            simon "Sue? What are you doing here?"
            show ep4 susanhome_082 with d
            sue "I'm just hanging around, not being an idiot."
            sue "Unlike you apparently."
            show ep4 susanhome_083 with d
            simon "What?"
            show ep4 susanhome_084 with d
            sue "What the fuck are you telling her?"
            show ep4 susanhome_085 with d
            simon "The truth. I have to."
            show ep4 susanhome_086 with d
            susan "What truth, [name]?"
            menu:
                "I have been spying on you"(True):
                    $ ep4_susanhome_i_was_spying_on_you = True
                    $ player_choice("ep4_susanhome_i_was_spying_on_you:true")
                    show ep4 susanhome_087 with d
                    simon "I have been spying on you, Susan."
                    play sound glass_break 
                    show ep4 susanhome_089_1 with vpunch
                    pause 0.5
                    show ep4 susanhome_088 with d
                    susan "What?"
                    show ep4 susanhome_090 with d
                    simon "You know I came to this town looking for information on my father."
                    show ep4 susanhome_091 with d
                    simon "Nobody, you included, would tell me anything, so I figured out a way."
                    show ep4 susanhome_092 with d
                    susan "You figured out a way? And that involved spying on me?"
                    show ep4 susanhome_093 with d
                    susan "What? Have you set up cameras all around my house?"
                    show ep4 susanhome_094 with d
                    simon "Actually, we used a drone."
                    show ep4 susanhome_095 with d
                    susan "Seriously?"
                    show ep4 susanhome_094 with d
                    simon "I had help from a friend."
                    simon "Someone from college."
                    show ep4 susanhome_096 with d
                    susan "Wow... I had no idea you'd stoop so low."
                    show ep4 susanhome_097 with d
                    susan "But getting to the bottom of this is clearly very important to you."
                    susan "It's not something you're going to let go."
                    show ep4 susanhome_098 with d
                    sue "So, what did you find out?"
                    show ep4 susanhome_099 with d
                    susan "Sue?"
                    susan "Are you in on this too?"
                    show ep4 susanhome_100 with d
                    sue "I... I, umm..."
                    menu:
                        "No, I acted alone"(True):
                            $ ep4_susanhome_no = True
                            $ player_choice("ep4_susanhome_no:true")
                            $ points_sue += 1
                            show ep4 susanhome_101 with d
                            simon "No, she had no idea what I was doing."
                            show ep4 susanhome_102 with d
                            susan "Okay."
                            show ep4 susanhome_103 with d
                            susan "Well then... what did you learn exactly?"
                            show ep4 susanhome_104 with d
                            simon "I found out that you, Lily, and Sam did something to my father."
                            show ep4 susanhome_105 with d
                            simon "Maybe Charlie too, for all I know."
                            show ep4 susanhome_106 with d
                            sue "What?!"
                            show ep4 susanhome_107 with d
                            simon "Where's my father?!"
                            show ep4 susanhome_108 with d
                            susan "Oh, [name]..."
                            show ep4 susanhome_109 with d
                            susan "I really don't know."
                            show ep4 susanhome_110 with d
                            simon "Stop with the lies."
                            simon "I didn't lie to you. The least you could do is grant me that common courtesy."
                            show ep4 susanhome_111 with d
                            susan "Well..."
                            show ep4 susanhome_112 with d
                            susan "The truth is, I really don't know where your father could be, [name]."
                            show ep4 susanhome_113 with d
                            simon "What's that supposed to mean?"
                            show ep4 susanhome_114 with d
                            simon "Then what about all the terrible things you did to him?"
                            show ep4 susanhome_115 with d
                            sue "Uncle Charlie had nothing to do with it. I can tell you that much!"
                            show ep4 susanhome_116 with d
                            simon "Then why was I so angry at him that night?"
                            show ep4 susanhome_117 with d
                            sue "What night?"
                            show ep4 susanhome_118 with vpunch
                            simon "THE NIGHT OF THE ACCIDENT."
                            simon "I was talking to him on the phone."
                            show ep4 susanhome_119 with d
                            simon "We argued, and right after he got in that car crash."
                            show ep4 susanhome_120 with d
                            sue "What...?"
                            sue "So you...?"
                            sue "It was your fault that he...?"
                            show ep4 susanhome_121 with d
                            simon "I don't know. I still can't remember everything clearly."
                            simon "But that might be the case."
                            show ep4 susanhome_122 with d
                            simon "Honestly, I have no idea who I was back then or why I treated Charlie so badly."
                            simon "But this new me is being honest with you, and I've told you everything I know."
                            show ep4 susanhome_123 with d
                            simon "So it's your turn, Susan."
                            show ep4 susanhome_124 with d
                            susan "I... I need some time to process all of this."
                            show ep4 susanhome_125 with d
                            simon "No. I don't have any more time to waste."
                            show ep4 susanhome_126 with d
                            susan "Well then."
                            susan "Let's talk."
                            show ep4 susanhome_127 with d
                            sue "What?! Did you hear what he just confessed to?"
                            show ep4 susanhome_128 with d
                            susan "Yes, Sue. He just told us everything."
                            susan "But no matter what he did, he deserves to know what happened."
                            show ep4 susanhome_129 with d
                            simon "(Finally!)"
                            show ep4 susanhome_130 with d
                            sue "But, auntie —!"
                            show ep4 susanhome_131 with d
                            susan "Sue. You should leave."
                            show ep4 susanhome_132 with d
                            stop music fadeout 3
                            sue "But, I..."
                            show ep4 susanhome_133 with d
                            sue "Fine."
                            sue "But this isn't over!"
                            show ep4 susanhome_134 with d
                            susan "Come on, [name]. It's time for me to tell you the truth."
                            jump ep4_09_susanhome_goodending
                        "She knew all about it!":
                            $ ep4_susanhome_suespy1 = True
                            $ player_choice("ep4_susanhome_suespy1:true")
                            jump ep4_09_susanhome_suespy
                "Sue sent me to spy on you":
                    $ ep4_susanhome_suespy2 = True
                    $ player_choice("ep4_susanhome_suespy2:true")
                    jump ep4_09_susanhome_suespy
label ep4_09_susanhome_suespy:
    $ points_sue -= 1
    show ep4 susanhome_155 with d
    simon "Sue asked me to snoop around your place."
    simon "She thinks there's something fishy going on with you."
    show ep4 susanhome_156 with d
    simon "And that you had something to do with Charlie's accident."
    show ep4 susanhome_157 with d
    sue "What are you doing?"
    show ep4 susanhome_158 with d
    susan "Is this...? Is this true, Sue?"
    show ep4 susanhome_159 with d
    sue "N-no..."
    show ep4 susanhome_160 with d
    susan "Do you really think I would have done anything to hurt Charlie?"
    show ep4 susanhome_161 with d
    sue "I don't know!"
    show ep4 susanhome_162 with d
    sue "You just act so weird all the time!"
    sue "I never know what you're really feeling."
    show ep4 susanhome_163 with d
    susan "What do you want me to do?"
    susan "Mope around the house all day?"
    show ep4 susanhome_164 with d
    susan "You're making this into an obsession, Sue!"
    susan "Everyone has their own way of dealing with grief!"
    show ep4 susanhome_165 with d
    sue "I just want to know what happened to my uncle!"
    menu:
        "Tell her what happened"(True):
            $ ep4_susanhome_tell_what_happened = True
            $ player_choice("ep4_susanhome_tell_what_happened:true")
            show ep4 susanhome_166 with d
            simon "I... may have an answer for you."
            show ep4 susanhome_167 with d
            sue "What do you mean?"
            show ep4 susanhome_168 with d
            susan "Yeah. What do you mean, [name]?"
            show ep4 susanhome_169 with d
            simon "I told you I remembered Charlie."
            simon "We were talking on the phone..."
            show ep4 susanhome_170 with d
            simon "... on the night of the accident."
            show ep4 susanhome_171 with d
            susan "Charlie always had a strict rule against talking on the phone when he was driving..."
            show ep4 susanhome_172 with d
            simon "It was an important call."
            simon "I don't remember what it was about, but I remember being very angry at him."
            show ep4 susanhome_173 with d
            simon "Maybe that's how he lost control."
            show ep4 susanhome_174 with d
            sue "Why were you mad at Uncle Charlie?!"
            show ep4 susanhome_175 with d
            simon "I don't know."
            simon "I'd love to figure that out though."
            show ep4 susanhome_176 with d
            simon "It was so... weird."
            simon "It didn't feel like it was really me in that memory."
            show ep4 susanhome_177 with d
            sue "What?! Don't give me that shit!"
            sue "Are you telling me you're some new man or something?"
            show ep4 susanhome_178 with d
            sue "Oh please!"
            show ep4 susanhome_179 with d
            susan "Sue."
            show ep4 susanhome_180 with d
            sue "What?"
            show ep4 susanhome_181 with d
            susan "Maybe you should hang out in your room for a while."
            show ep4 susanhome_182 with d
            sue "What? Why?"
            show ep4 susanhome_183 with d
            susan "This matter is more delicate than it seems."
            show ep4 susanhome_184 with d
            sue "I won't be left out again!"
            show ep4 susanhome_185 with d
            susan "Sue."
            susan "I promise to tell you everything you want to know."
            stop music fadeout 5
            susan "But please just go to your room for now."
            show ep4 susanhome_186 with d
            sue "Fine. Whatever."
            show ep4 susanhome_187 with d
            sue "And you... We're going to have a little chat later on."
            show ep4 susanhome_188 with d
            sue "Fucktard."
            show ep4 susanhome_135_1 with d
            susan "Come on, [name]. It's time I told you the truth."
            jump ep4_09_susanhome_goodending
        "Don't say anything":
            $ ep4_susanhome_not_say_anything = True
            $ player_choice("ep4_susanhome_not_say_anything:true")
            show ep4 susanhome_189 with d
            simon "I think there are just some things we'll never find out."
            show ep4 susanhome_190 with d
            susan "Is that so?"
            susan "Because I distinctly remember you telling me you remembered Charlie."
            show ep4 susanhome_191 with d
            simon "Shit..."
            show ep4 susanhome_135_1 with d
            susan "Anyway, we should continue this talk outside."
            susan "It's high time you found out what really happened to your father."
            jump ep4_09_susanhome_badending
label ep4_09_susanhome_badending:
    show ep4 susanhome_048 with fade
    simon "Are you really going to tell me?"
    show ep4 susanhome_049 with d
    susan "I'm not happy with how this happened, [name]."
    susan "But you deserve to know the truth."
    show ep4 susanhome_050 with d
    susan "Sit."
    call ep4_10_susanflashback from _call_ep4_10_susanflashback
    show ep4 susanhome_051 with d
    susan "The fact is, that's why I responded to your message in the first place."
    susan "I wanted to ask for your help with something at the event."
    show ep4 susanhome_052 with d
    susan "But after everything I've heard today..."
    susan "I don't know if I'm comfortable counting on you."
    show ep4 susanhome_053 with d
    susan "Sue and I are going to need some time to work through this."
    show ep4 susanhome_055 with d
    simon "I get it."
    simon "I think I should go."
    show ep4 susanhome_056 with d
    susan "That would probably be for the best."
    show ep4 susanhome_057 with d
    susan "I'll walk you to the door."
    stop music fadeout 5
    show ep4 susanhome_058 with d
    simon "That's not necessary."
    simon "I'll show myself out."
    jump ep4_11_suetalk
label ep4_09_susanhome_goodending:
    if choice_made('ep4_susanhome_i_was_spying_on_you'):
        show ep4 susanhome_135 with d
        simon "Where are we going exactly?"
        show ep4 susanhome_136 with fade
        susan "I just wanted to make sure there weren't any drones flying circles over my head."
        show ep4 susanhome_137 with d
        simon "Okay. I deserved that one."
    else:
        show ep4 susanhome_048 with fade
        simon "Are you really going to tell me?"
    $ debug_other_path()
    show ep4 susanhome_049 with d
    susan "You deserve to know the truth."
    show ep4 susanhome_050 with d
    susan "Have a seat."
    call ep4_10_susanflashback from _call_ep4_10_susanflashback_1
    play music stay_lost_with_me fadeout 2 fadein 5 volume 0.45
    show ep4 susanhome_050 with d
    susan "Please, let's sit back down. I'm not quite done yet."
    show ep4 susanhome_138 with d
    susan "If that settles things, there's something about the event I could really use your help with."
    show ep4 susanhome_139 with d
    susan "I'd pay extra of course."
    show ep4 susanhome_140 with d
    simon "(God knows I could use some extra cash.)"
    show ep4 susanhome_141 with d
    simon "Sure. I'm in."
    show ep4 susanhome_142 with d
    susan "Excellent."
    susan "I need you to make an out-of-town delivery."
    show ep4 susanhome_143 with d
    simon "Ummm... On a bike...?"
    show ep4 susanhome_144 with d
    susan "Of course not."
    susan "You'll accompany my driver."
    susan "Then you'll get back the day after the ball."
    show ep4 susanhome_140 with d
    simon "(Not good.)"
    if choice_made('ep3_07_cafe2_agree_to_help'):
        simon "(I promised Alyssa I'd dance with her group.)"
        simon "(But I can't exactly tell Susan about that.)"
        show ep4 susanhome_148 with d
        simon "Actually, I can't."
        simon "I already have important plans for that night."
        show ep4 susanhome_150 with d
        susan "Well, I guess I can find someone else in time."
        susan "Plus, we both could probably use some time apart to think about what we discussed today."
        susan "Maybe it's for the best."
        show ep4 susanhome_151 with d
        simon "Thank you, Susan."
    else:
        simon "(I need to go to the ball.)"
        simon "(But I could also use the money.)"
        simon "(What should I do?)"
        menu:
            "Take the job"(True):
                $ ep4_susanhome_accept_the_job = True
                $ player_choice("ep4_susanhome_accept_the_job:true")
                show ep4 susanhome_145 with d
                simon "All right. I'll do it."
                show ep4 susanhome_146 with d
                susan "Excellent."
                susan "On the day of the ball, I'll be waiting for you at the store after noon."
                show ep4 susanhome_147 with d
                simon "Got it."
            "Don't take the job":
                $ ep4_susanhome_refuse_work = True
                $ player_choice("ep4_susanhome_refuse_work:true")
                show ep4 susanhome_148 with d
                simon "Um... Is it okay if I didn't?"
                show ep4 susanhome_149 with d
                susan "Oh... Well, you messaged about work, so I figured you'd take the job."
                show ep4 susanhome_150 with d
                susan "Well, I guess I can find someone else in time."
                susan "Plus, we both could probably use some time apart to think about what we discussed today."
                susan "Maybe it's for the best."
                show ep4 susanhome_151 with d
                simon "Thank you, Susan."
    show ep4 susanhome_152 with d
    simon "Well, I should go."
    show ep4 susanhome_153 with d
    susan "Yes, of course."
    stop music fadeout 5
    show ep4 susanhome_154 with d
    susan "Have a nice day, [name]."
    jump ep4_11_suetalk