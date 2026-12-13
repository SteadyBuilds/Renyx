label ep4_18_alyssasex:
play music circle volume 0.35 fadeout 2 fadein 2
show ep4 alyssasex_001 with long_fade
simon "I don't know how you do it!"
simon "You haven't even broken a sweat."
show ep4 alyssasex_002 with d
alyssa "I think you get used to it over time!"
alyssa "There are days when I finish practice and just go straight home. It's like second nature to me now."
show ep4 alyssasex_003 with d
alyssa "Today even tired me out though."
alyssa "I think we deserve a warm shower."
show ep4 alyssasex_004 with d
simon "I wouldn't be opposed to the idea..."
show ep4 alyssasex_005 with d
alyssa "Come on! The locker room is this way."
show ep4 alyssasex_006 with d
alyssa "But don't go getting any funny ideas!"
alyssa "You go to the boys' locker room, and I go to the girls'."
show ep4 alyssasex_007 with d
alyssa "And no peeking this time."
show ep4 alyssasex_008 with d
simon "How do I know you won't peek?"
show ep4 alyssasex_009 with d
alyssa "Don't be silly! That's totally your thing."
alyssa "I still haven't forgotten the day you caught a glimpse of me dancing in the café."
show ep4 alyssasex_010 with d
simon "Sorry about that."
show ep4 alyssasex_011 with d
alyssa "I didn't mean it in a bad way!"
alyssa "I'm not accusing you or anything."
show ep4 alyssasex_012 with d
simon "Well, I should, uh..."
show ep4 alyssasex_013 with d
alyssa "Right. Of course!"
show ep4 alyssasex_014 with d
alyssa "Everything's going to turn out all right, [name]."
play sound door_closing2
show ep4 alyssasex_015 with d
alyssa "You'll feel like yourself again real soon."
play sound bath volume 1.2
show ep4 alyssasex_016 with wiperight
simon "(I don't even know what \"myself\" is supposed to feel like.)"
show ep4 alyssasex_017 with d
simon "(But I know she's just trying to help.)"
play sound faucet_closing
show ep4 alyssasex_018 with d
simon "(The least I can do is not ruin her night with these thoughts of mine.)"
show ep4 alyssasex_019 with d
simon "(Maybe I'd better just head home.)"
show ep4 alyssasex_020 with d
simon "(I should just...)"
play sound knock_door_4_times
show ep4 alyssasex_021 with d
alyssa "[name]?" (what_italic=True)
show ep4 alyssasex_022 with d
simon "Coming."
show ep4 alyssasex_023 with d
alyssa "Okay! Take your time."
show ep4 alyssasex_024 with d
alyssa "I only came back here because..."
show ep4 alyssasex_025 with d
alyssa "... I don't know. I just had this weird feeling."
show ep4 alyssasex_026 with d
alyssa "I know you're not in the best of moods."
alyssa "But I just wanted to tell you that it's okay to feel that way."
show ep4 alyssasex_027 with d
alyssa "Anyone who really knows and cares for you will understand what you're going through."
show ep4 alyssasex_028 with d
alyssa "And I know you must be thinking that no one really knows you, but that's not true." (what_italic=True)
alyssa "You are who you are. The past doesn't matter." (what_italic=True)
show ep4 alyssasex_029 with d
alyssa "And most importantly..."
show ep4 alyssasex_030 with d
alyssa "... you need to know that..."
play sound door_open5
show ep4 alyssasex_031 with d
alyssa "... you're not alone."
show ep4 alyssasex_032 with d
""
show ep4 alyssasex_033 with d
alyssa "My mom always says a good hug fixes all wounds."
show ep4 alyssasex_034 with d
alyssa "She may not be one hundred percent correct, but it certainly makes things better, huh?"
simon "Thanks, Alyssa. I needed that."
if choice_made('ep2_alyssa_kiss') or _in_replay:
    show ep4 alyssasex_035 with d
    alyssa "Do you know how I can make it even better?"
    show ep4 alyssasex_036 with d
    simon "How?"
    show ep4 alyssasex_037_1 with d
    alyssa "Like this."
    show ep4 alyssasex_037 with d
    pause
    show ep4 alyssasex_038 with d
    simon "I think I needed that too."
    show ep4 alyssasex_039 with d
    alyssa "Well then maybe you'll like..."
    show ep4 alyssasex_040 with d
    alyssa "... this."
    pause
    show ep4 alyssasex_041 with d
    alyssa "I was thinking..."
    alyssa "We first met at the café. You could count that as a first date."
    show ep4 alyssasex_042 with d
    alyssa "Then you came here, and we gazed at the moon together."
    alyssa "That would be our second date."
    show ep4 alyssasex_043 with d
    simon "That one did feel like a date, but the first one..."
    show ep4 alyssasex_044 with d
    alyssa "Let me finish!"
    show ep4 alyssasex_045 with d
    alyssa "That would make this our third date!"
    show ep4 alyssasex_046 with d
    simon "Ohhh..."
    show ep4 alyssasex_047 with d
    alyssa "And you know what that means, don't you? The third date?"
    show ep4 alyssasex_048 with d
    simon "But if you're counting every little meeting, this would be like our fifth date..."
    show ep4 alyssasex_049 with d
    alyssa "That just means I made you hold out even longer!"
    show ep4 alyssasex_050 with d
    simon "Hold out for what? Um... I had that accident, you know... so there are quite a few things I don't remember."
    show ep4 alyssasex_051 with d
    simon "Would you mind spelling it out for me?"
    show ep4 alyssasex_052 with d
    stop music fadeout 6
    alyssa "Well... usually people mark the third date with a special something..."
    show ep4 alyssasex_053 with d
    alyssa "... They tend to take a big step forward."
    show ep4 alyssasex_054 with d
    alyssa "Would you like to take that step with me, [name]?"
    menu:
        "Take the step"(True):
            play music whole_lot_better fadein 2 volume 0.37
            $ ep4_alyssasex_take_the_step = True
            $ player_choice("ep4_alyssasex_take_the_step:true")
            show ep4 alyssasex_055 with d
            simon "I hope this answers your question..."
            show ep4 alyssasex_056 with d
            alyssa "Mmmm..."
            show ep4 alyssasex_057 with d
            simon "But I only want to take this step with you if you're totally comfortable with it, okay?"
            show ep4 alyssasex_058 with d
            alyssa "And I hope that..."
            play sound towel_drop volume 0.5
            show ep4 alyssasex_059 with d
            alyssa "... this answers your question."
            show ep4 alyssasex_060 with d:
                yalign 1.0
                ease 8 yalign 0.0
            simon "(Holy fuck...! I could get lost in those thighs...)"
            simon "(... and that fit body of hers.)"
            show ep4 alyssasex_061 with d
            simon "(Will I be able to last long with her?)"
            show ep4 alyssasex_062 with d
            alyssa "You're not regretting your decision, are you?"
            play sound shirtoff3 volume 0.8
            show ep4 alyssasex_063 with d
            simon "Not one tiny little bit."
            show ep4 alyssasex_064 with d
            alyssa "Mmm, glad to hear it!"
            if choice_made('ep1_shirt_off_alyssa'):
                show ep4 alyssasex_065 with d
                alyssa "I love your battle scars."
            else:
                show ep4 alyssasex_066 with d
                alyssa "(Wow, he really was serious about the scars that time.)"
            show ep4 alyssasex_067 with d
            simon "(She's squeezing me tight.)"
            show ep4 alyssasex_068 with d
            simon "(And her breasts are pressing up against me!)"
            simon "(They're so soft...)"
            show ep4 alyssasex_069 with d
            simon "(I guess that, given the situation, I shouldn't be ashamed I got hard from a hug.)"
            show ep4 alyssasex_070 with d
            alyssa "Glad to see you so excited!"
            play sound jeans_off_1 volume 0.8
            show ep4 alyssasex_071 with d
            alyssa "I hope this can become one of the good new memories you can build from."
            play sound jeans_off_2 volume 0.8
            show ep4 alyssasex_072 with d
            alyssa "Oh..."
            show ep4 alyssasex_073 with d
            alyssa "Wow..."
            show ep4 alyssasex_074 with d
            alyssa "*Giggles.*" (what_italic=True)
            show ep4 alyssasex_075 with d
            alyssa "It's the size of my forearm!"
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_076_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_076_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_076 with d
            alyssa "Let's see here..."
            alyssa "... Do you like it when I do this?"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_077_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_077_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_077 with d
            simon "Ohhhh..."
            simon "That's perfect."
            simon "I never would have imagined someone who exercises so much could have such soft hands."
            alyssa "Just because I work out, that doesn't mean I don't have a feminine side!"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_079_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_079_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_079 with d
            simon "Indeed."
            simon "I love your muscular form."
            pause
            stop foley
            stop voicefx
            show ep4 alyssasex_080 with d
            alyssa "You promise?"
            show ep4 alyssasex_081 with d
            alyssa "People usually say it makes me look a bit... masculine."
            simon "I certainly don't think so."
            show ep4 alyssasex_082 with d
            pause
            show ep4 alyssasex_083 with d
            simon "I see a whole lot of feminine."
            show ep4 alyssasex_084 with d
            alyssa "The breasts help, I know..."
            simon "(Fuck! They're almost as big as Susan's!)"
            simon "(At least bigger than Lily's!)"
            show ep4 alyssasex_085 with d
            alyssa "What is it, [name]? You think they don't fit my frame?"
            show ep4 alyssasex_086 with d
            simon "No! That's not it at all!"
            show ep4 alyssasex_087 with d
            simon "I think they're very..."
            show ep4 alyssasex_088 with d
            alyssa "They're very...?"
            show ep4 alyssasex_089 with d
            simon "Just wow..."
            show ep4 alyssasex_090 with d
            alyssa "Very wow? I've never gotten that response before..."
            show ep4 alyssasex_091 with d
            alyssa "Haha. You should see the look on your face!"
            alyssa "Relax, I'm just playing with you. I'm glad you like them."
            show ep4 alyssasex_092 with d
            simon "Oh... I'll show you just how much I like them."
            show ep4 alyssasex_093_1 with d
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_093_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_093_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_093 with d
            alyssa "Mmmmm..."
            alyssa "[name]..."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_094_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_094_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_094 with d
            alyssa "Aaahh!"
            alyssa "Oh god..."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_095_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_095_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_095 with d
            alyssa "Take it easy, [name]... They're really sensitive..."
            simon "Do you want me to stop?"
            alyssa "No! Not at all! Just... take it easy..."
            alyssa "... Otherwise, I'll get there way too fast."
            pause
            label ep4_18_alyssasex_loop1:
                menu:
                    "Handjob":
                        image ep4 anim_alyssasex_handjob_combo:
                            "ep4 anim_alyssasex_076" with Dissolve(0.1)
                            pause 5
                            "ep4 anim_alyssasex_077" with Dissolve(0.1)
                            pause 5
                            "ep4 anim_alyssasex_079" with Dissolve(0.1)
                            pause 5
                            repeat
                        $ allow_voicefx = True
                        if is_voice_installed:
                            play voicefx ep4_anim_alyssasex_handjob_combo_voicefx fadein 0.5 fadeout 0.5
                            play foley ep4_anim_alyssasex_handjob_combo_foley fadein 0.5 fadeout 0.5
                        show ep4 anim_alyssasex_handjob_combo with d
                        pause
                        jump ep4_18_alyssasex_loop1
                    "Tit sucking":
                        image ep4 anim_alyssasex_tits_combo:
                            "ep4 anim_alyssasex_093" with Dissolve(0.1)
                            pause 5
                            "ep4 anim_alyssasex_094" with Dissolve(0.1)
                            pause 5
                            "ep4 anim_alyssasex_095" with Dissolve(0.1)
                            pause 5
                            repeat
                        $ allow_voicefx = True
                        if is_voice_installed:
                            play voicefx ep4_anim_alyssasex_tits_combo_voicefx fadein 0.5 fadeout 0.5
                            play foley ep4_anim_alyssasex_tits_combo_foley fadein 0.5 fadeout 0.5
                        show ep4 anim_alyssasex_tits_combo with d
                        pause
                        jump ep4_18_alyssasex_loop1
                    "Continue":
                        $ renpy.pause()
            stop foley
            stop voicefx
            show ep4 alyssasex_098 with d
            alyssa "I think I'm going to get there way too quick."
            show ep4 alyssasex_099 with d
            simon "By get there you mean...?"
            show ep4 alyssasex_100 with d
            simon "Aaah! Got it!"
            show ep4 alyssasex_099 with d
            simon "But wouldn't that be a good thing?"
            show ep4 alyssasex_098 with d
            alyssa "I can... get there... with you just fondling my breasts..."
            alyssa "Isn't that kind of... weird?"
            show ep4 alyssasex_101 with d
            simon "Not really."
            simon "And now I just want to see that happen."
            show ep4 alyssasex_102 with d
            alyssa "AAAAHHH..."
            show ep4 alyssasex_103 with d
            alyssa "That feels so good, [name]... I think I'm just about there..."
            show ep4 alyssasex_104 with d
            simon "Really?"
            show ep4 alyssasex_105 with d
            alyssa "Yeah."
            show ep4 alyssasex_106 with d
            alyssa "Please... just keep going..."
            menu:
                "Tease her a little more":
                    $ ep4_alyssasex_tease_her_a_little_more = True
                    $ player_choice("ep4_alyssasex_tease_her_a_little_more:true")
                    show ep4 alyssasex_107 with d
                    simon "I've got an idea of how to make things more interesting."
                    play sound close_locker volume 0.8
                    show ep4 alyssasex_108 with d
                    alyssa "What are you planning to do?"
                    show ep4 alyssasex_109 with d
                    simon "I'll give you what you want."
                    show ep4 alyssasex_110 with d
                    simon "But you're going to have to wait a little longer for it."
                    show ep4 alyssasex_111 with d
                    alyssa "Aww! That's mean!"
                    show ep4 alyssasex_112 with d
                    alyssa "But, strangely, it makes me even more..."
                    show ep4 alyssasex_113 with d
                    simon "It makes you even more..."
                    show ep4 alyssasex_114 with d
                    simon "... horny?"
                    show ep4 alyssasex_115 with d
                    alyssa "How can you just blurt that out?"
                    alyssa "Don't tell me you're not... horny too?"
                    show ep4 alyssasex_116 with d
                    simon "Look for yourself."
                    show ep4 alyssasex_117 with d
                    alyssa "Where is this side of you coming from? I never could have imagined you'd be like this..."
                    show ep4 alyssasex_118 with d
                    alyssa "But I could get used to it."
                    show ep4 alyssasex_119 with d
                    alyssa "I think I like this controlling side of you."
                    alyssa "And I can see you're enjoying it too."
                    show ep4 alyssasex_120 with d
                    alyssa "I think you'll like this next part then..."
                "Make her cum":
                    $ ep4_alyssasex_make_her_come = True
                    $ player_choice("ep4_alyssasex_make_her_come:true")
                    show ep4 alyssasex_121 with d
                    alyssa "Aaaahhh!"
                    simon "It'll be worth it."
                    show ep4 alyssasex_122 with d
                    alyssa "Mmmmm... So good..."
                    show ep4 alyssasex_123 with d
                    alyssa "Aaahh... Ahh... Just like that..."
                    show ep4 alyssasex_124 with d
                    alyssa "Mmmm... [name], keep going. I'm going to... going to..."
                    show ep4 alyssasex_125 with vpunch
                    alyssa "Aaaaaahhh..."
                    show ep4 alyssasex_126 with vpunch
                    simon "Are you okay?"
                    show ep4 alyssasex_127 with d
                    alyssa "Yeah... I just..."
                    show ep4 alyssasex_128 with d
                    alyssa "Wow..."
                    play sound close_locker volume 0.7
                    show ep4 alyssasex_129 with d
                    alyssa "I think I need a second to catch my breath..."
                    show ep4 alyssasex_130 with d
                    simon "Well, I can always just —"
                    show ep4 alyssasex_131 with d
                    alyssa "Oh no! We're not done here yet!"
                    show ep4 alyssasex_120 with d
                    alyssa "Not until you get there too."
            show ep4 alyssasex_132 with d
            simon "I do love your ideas."
            show ep4 alyssasex_133 with d
            alyssa "Mmm... I just thought of a fairer way of moving forward..."
            show ep4 alyssasex_134 with d
            alyssa "... After all, I'm a woman of simple tastes."
            alyssa "I get there real quick."
            show ep4 alyssasex_135 with d
            alyssa "But with you I'll have to use..."
            show ep4 alyssasex_136 with d
            alyssa "... other methods."
            show ep4 alyssasex_137 with d
            simon "Don't worry. I'm in no rush."
            simon "I'll take it easy with you. You ready?"
            show ep4 alyssasex_138 with d
            alyssa "Like a true gentleman! I'm ready."
            show ep4 alyssasex_139 with d
            simon "Then allow me to..."
            show ep4 alyssasex_140 with d
            alyssa "Aaaahh..."
            show ep4 alyssasex_141 with d
            alyssa "(I don't think I was as ready as I thought...)"
            show ep4 alyssasex_142 with d
            alyssa "(And he hasn't even put it all in yet.)"
            alyssa "(A true, true gentleman!)"
            show ep4 alyssasex_143 with d
            alyssa "(I want him to stick it all in.)"
            alyssa "(But I don't want to have to ask for it...)"
            show ep4 alyssasex_144 with d
            alyssa "(Ah! I think I've got an idea!)"
            show ep4 alyssasex_145 with d
            alyssa "Hey, [name]... You're strong, aren't you?"
            show ep4 alyssasex_146 with d
            simon "Why? Am I being too rough?"
            show ep4 alyssasex_147 with d
            alyssa "No! It's just that I had another idea..."
            alyssa "Hold on tight."
            play sound close_locker volume 0.8
            show ep4 alyssasex_148 with d
            simon "Ahh!"
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_150_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_150_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_150 with d
            alyssa "(It's buried to the hilt!)"
            simon "I knew I'd like your ideas."
            simon "(She's got the ass of an athlete. It's perfect for this position!)"
            simon "(This way, I have more room to maneuver, so I can fit my whole dick inside her.)"
            simon "(She's so hot!)"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_150_var1_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_150_var1_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_150_var1 with d
            simon "(And she's loving it!)"
            simon "(She might be enjoying it more than I am.)"
            simon "(She makes me feel so special.)"
            pause
            stop foley
            stop voicefx
            show ep4 alyssasex_153 with d
            alyssa "Ah..."
            show ep4 alyssasex_154 with vpunch
            alyssa "Aaaaaahhhhnnggg!"
            show ep4 alyssasex_155 with d
            simon "(Oh my god. Did she cum already?)"
            play sound close_locker volume 0.7
            show ep4 alyssasex_155_1 with d
            alyssa "Oh..."
            show ep4 alyssasex_156 with d
            alyssa "That was amazing..."
            show ep4 alyssasex_157 with d
            alyssa "... But I want more!"
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_163_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_163_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_163 with d
            simon "There's a request I can't deny."
            simon "Aaaahh..."
            alyssa "Aaaahh... Right there... Just like that..."
            alyssa "Your hand... It's..."
            simon "Ahh... I think I got it now."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_163_var4_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_163_var4_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_163_var4 with d
            simon "You're the kind of woman who gets turned on by more than just penetration."
            alyssa "There's more than one way of getting there."
            alyssa "I see all of them as complementary..."
            alyssa "My breasts being fondled..."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_163_var1_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_163_var1_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_163_var1 with d
            alyssa "Your hand down there..."
            alyssa "All the while with you inside me..."
            pause
            label ep4_18_alyssasex_loop2:
                menu:
                    "Fuck her from the front":
                        image ep4 anim_alyssasex_front_combo:
                            "ep4 anim_alyssasex_150" with Dissolve(0.1)
                            pause 5
                            "ep4 anim_alyssasex_150_var1" with Dissolve(0.1)
                            pause 8
                            repeat
                        $ allow_voicefx = True
                        if is_voice_installed:
                            play voicefx ep4_anim_alyssasex_front_combo_voicefx fadein 0.5 fadeout 0.5
                            play foley ep4_anim_alyssasex_front_combo_foley fadein 0.5 fadeout 0.5
                        show ep4 anim_alyssasex_front_combo with d
                        pause
                        jump ep4_18_alyssasex_loop2
                    "Fuck her from behind":
                        image ep4 anim_alyssasex_behind_combo:
                            "ep4 anim_alyssasex_163" with Dissolve(0.1)
                            pause 6
                            "ep4 anim_alyssasex_163_var4" with Dissolve(0.1)
                            pause 6
                            "ep4 anim_alyssasex_163_var1" with Dissolve(0.1)
                            pause 6
                            repeat
                        $ allow_voicefx = True
                        if is_voice_installed:
                            play voicefx ep4_anim_alyssasex_behind_combo_voicefx fadein 0.5 fadeout 0.5
                            play foley ep4_anim_alyssasex_behind_combo_foley fadein 0.5 fadeout 0.5
                        show ep4 anim_alyssasex_behind_combo with d
                        pause
                        jump ep4_18_alyssasex_loop2
                    "Continue":
                        $ renpy.pause()
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_163_var3_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_163_var3_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_163_var3 with d
            alyssa "Every part... of my body..."
            alyssa "My whole body, it's..."
            pause
            stop foley
            stop voicefx
            show ep4 alyssasex_172 with vpunch
            pause 0.5
            show ep4 alyssasex_172 with vpunch
            pause 0.5
            show ep4 alyssasex_172 with vpunch
            alyssa "Oh, [name]!"
            show ep4 alyssasex_173 with d
            alyssa "Ahhh... Wow."
            show ep4 alyssasex_174 with d
            simon "Does everything feel good?"
            show ep4 alyssasex_175 with d
            alyssa "It's more than good..."
            alyssa "... Everything feels great."
            alyssa "I just came..."
            alyssa "... so many times..."
            show ep4 alyssasex_177 with d
            alyssa "It's only fair that you do the same."
            show ep4 alyssasex_179 with d
            alyssa "Will you come for me, [name]?"
            show ep4 alyssasex_181 with d
            alyssa "I want it all over my breasts."
            alyssa "Like I said... it doesn't end until you get there as well."
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_178_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_178_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_178 with d
            simon "(Fuck...I wouldn't say no to something like that, even if I wanted to.)"
            simon "You don't have to ask me twice!"
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_184_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_184_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_184 with d
            alyssa "Do you like it when I do this, [name]?"
            simon "That's perfect, Alyssa..."
            alyssa "It's so good for me too, [name]."
            pause
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_184_var1_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_184_var1_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_184_var1 with d
            alyssa "Aaahhnngg..."
            simon "(Is she going to cum again?!)"
            simon "(It would be amazing if we could cum together!)"
            alyssa "Ahhh..."
            image ep4 anim_alyssasex_handjob_combo:
                "ep4 anim_alyssasex_185" with Dissolve(0.1)
                pause 5
                "ep4 anim_alyssasex_178" with Dissolve(0.1)
                pause 5
                "ep4 anim_alyssasex_184" with Dissolve(0.1)
                pause 5
                repeat
            $ allow_voicefx = False
            if is_voice_installed:
                play voicefx ep4_anim_alyssasex_handjob_combo_voicefx fadein 0.5 fadeout 0.5
                play foley ep4_anim_alyssasex_handjob_combo_foley fadein 0.5 fadeout 0.5
            show ep4 anim_alyssasex_handjob_combo with d
            alyssa "Ahhhhh..."
            alyssa "Give me everything you've got, [name]!"
            pause
            menu:
                "Cum":
                    pass
            stop foley
            stop voicefx
            show ep4 alyssasex_187 with hpunch
            pause 0.5
            show ep4 alyssasex_187 with hpunch
            pause 0.5
            show ep4 alyssasex_187 with hpunch
            simon "Aaaahhh!"
            show ep4 alyssasex_188 with d
            alyssa "Ahh... There it is..."
            alyssa "It feels so warm..."
            show ep4 alyssasex_189 with d
            simon "Wow... Phew..."
            show ep4 alyssasex_190 with d
            alyssa "Okay... Now we can say we're done."
            show ep4 alyssasex_191 with d
            simon "I'm spent. That's for sure."
            show ep4 alyssasex_192 with d
            alyssa "Hahaha."
            show ep4 alyssasex_193 with d
            alyssa "Well, I'm glad we did it in the locker room."
            show ep4 alyssasex_194 with d
            simon "Might as well take another shower."
            show ep4 alyssasex_195 with d
            simon "Shall we?"
            show ep4 alyssasex_196 with d
            alyssa "After you."
            play music circle fadeout 2 fadein 2 volume 0.4
            play sound bath volume 0.7
            show ep4 alyssasex_197 with longer_fade
            simon "(I feel so much better, and it's all thanks to her.)"
            show ep4 alyssasex_198 with d
            alyssa "Hey!"
            alyssa "You're staring!"
            show ep4 alyssasex_199 with d
            simon "Sorry! My mind was elsewhere..."
            show ep4 alyssasex_200 with d
            alyssa "Ah. That's all right!"
            show ep4 alyssasex_201 with d
            simon "I was thinking about joining you..."
            show ep4 alyssasex_202 with d
            alyssa "Wow. Okay! Hahaha."
            play sound faucet_closing
            show black as ep4
            pause
            show ep4 alyssasex_203 with d
            alyssa "Thanks for today, [name]."
            show ep4 alyssasex_204 with d
            simon "What? I'm the one who should be thanking you."
            show ep4 alyssasex_205 with d
            alyssa "You're great, really."
            show ep4 alyssasex_206 with d
            alyssa "You've got nothing to worry about."
            show ep4 alyssasex_207 with d
            simon "You're right."
            show ep4 alyssasex_208 with d
            simon "And I'm at my peak when I'm with you!"
            show ep4 alyssasex_209 with d
            alyssa "Oh! Is that so?!"
            show ep4 alyssasex_combo1 with d
            $ renpy.pause(8)
            show text _ ("Click to continue") with d:
                xpos 0.5
                ypos 0.9
            $ renpy.pause(2)
            hide text _ ("Click to continue") with d
            $ renpy.pause()
            image ep4 alyssasex_combo1:
                "ep4 alyssasex_197_1" with Dissolve(1)
                pause 5
                "ep4 alyssasex_197_2" with Dissolve(1)
                pause 5
                "ep4 alyssasex_197_3" with Dissolve(1)
                pause 5
                "ep4 alyssasex_197_4" with Dissolve(1)
                pause 5
                "ep4 alyssasex_197_5" with Dissolve(1)
                pause 5
                repeat
            stop music fadeout 3 
            show ep4 alyssasex_210 with d
            alyssa "Let's get out of here. Otherwise, I'm going to melt."
            $ renpy.end_replay()
        "Don't take the step" if not _in_replay:
            $ ep4_alyssasex_dont_take_the_step = True
            $ player_choice("ep4_alyssasex_dont_take_the_step:true")
            show ep4 alyssasex_211 with d
            simon "I can't."
            show ep4 alyssasex_212 with d
            alyssa "Oh..."
            show ep4 alyssasex_213 with d
            simon "It's not that I don't want it."
            simon "It's just that the timing's not the greatest."
            show ep4 alyssasex_214 with d
            alyssa "I understand. Thank you for being honest with me."
            show ep4 alyssasex_215 with d
            alyssa "This is more than enough for now."
            show ep4 alyssasex_216 with d
            simon "Thank you for understanding."
            simon "I've just got a lot going on right now. My head is practically spinning."
            show ep4 alyssasex_217 with d
            alyssa "Of course I understand!"
else:
    show ep4 alyssasex_218 with d
    alyssa "I'm here if you need me. Just remember, you can always count on me."
    show ep4 alyssasex_219 with d
    simon "Thanks, Alyssa."
    stop music fadeout 4
    show ep4 alyssasex_220 with d
    alyssa "Now... I should go get dressed. I'm starting to feel a chill."
    show ep4 alyssasex_221 with d
    alyssa "I'll be back right back!"
$ debug_other_path()
jump ep4_19_livingsituation