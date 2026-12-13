label ep5_16_lilyhome:
show ep5 lilyhome_001 with long_fade
simon "(Hmm...)"
show ep5 lilyhome_002 with d
play sound intercom_ring volume 0.3
simon "(This time I'll buzz her intercom, just to be sure.)"
show ep5 lilyhome_003 with d
lily "Come in." (what_italic=True)
show ep5 lilyhome_004 with d
simon "(What a strange feeling, being back here again.)"
play sound door volume 0.6
play music winter_rain fadein 8 volume 0.35
show ep5 lilyhome_005 with d
lily "Hi, [name]."
simon "Hi, Lily."
show ep5 lilyhome_006 with d
lily "Come on in."
play sound door_closing2 volume 0.6
show ep5 lilyhome_007 with d
simon "Like I said..."
simon "I already packed up and vacated the apartment."
show ep5 lilyhome_008 with d
simon "I didn't have many things anyway."
show ep5 lilyhome_009 with d
simon "Here's the key."
show ep5 lilyhome_010 with d
lily "Thanks..."
lily "And sorry about that."
if choice_made("ep4_lunch2_i_fucked_your_wife"):
    show ep5 lilyhome_011 with d
    simon "You're sorry?"
    simon "You were the one who kicked me out of the apartment."
    show ep5 lilyhome_012 with d
    lily "And you're the one who chose to say what you did."
    show ep5 lilyhome_013 with d
    lily "Why did you tell Sam the truth?"
    lily "Was it just to feel superior?"
    show ep5 lilyhome_014 with d
    simon "I... I just wanted to hurt him."
    show ep5 lilyhome_015 with d
    simon "The things he said..."
    show ep5 lilyhome_016 with d
    lily "I know."
    show ep5 lilyhome_017 with d
    lily "That's why I'm sorry."
    lily "But..."
    show ep5 lilyhome_018 with d
    lily "This is what we need to talk about."
    simon "(Chloe's flash drive!)"
    simon "(She must have seen the videos we took of Susan and her.)"
    show ep5 lilyhome_019 with d
    lily "This was... Well, there are no words to describe how I feel."
    show ep5 lilyhome_020 with d
    lily "However, as creepy as it was, I understand the reason behind doing something like this."
    show ep5 lilyhome_021 with d
    simon "I needed to know more."
    show ep5 lilyhome_022 with d
    lily "I'll tell you what I know."
    show ep5 lilyhome_023 with d
    simon "No thanks."
    show ep5 lilyhome_024 with d
    lily "What? What do you mean?"
    show ep5 lilyhome_025 with d
    simon "Susan already told me about Sam's dealings with my father."
    simon "And she also told me about the ball tomorrow."
    show ep5 lilyhome_026 with d
    lily "I see."
    lily "So you're going to the ball too?"
    show ep5 lilyhome_025 with d
    simon "I am."
    show ep5 lilyhome_027 with d
    lily "Sam won't like that."
    lily "He'll be there. You should be on your guard."
    show ep5 lilyhome_028 with d
    simon "I'll come up with a plan."
    show ep5 lilyhome_027 with d
    lily "Just..."
    lily "Don't make any more trouble for yourself, okay?"
    show ep5 lilyhome_029 with d
    simon "I'll do whatever it takes."
    simon "Will you be there as well?"
    show ep5 lilyhome_030 with d
    lily "No."
else:
    show ep5 lilyhome_031 with d
    simon "You tried your best."
    simon "You don't need to worry about me."
    show ep5 lilyhome_032 with d
    lily "I think I should worry a little."
    show ep5 lilyhome_018 with d
    lily "We haven't talked about this yet."
    simon "(Chloe's flash drive!)"
    simon "(She must have seen the videos we took of Susan and her.)"
    show ep5 lilyhome_033 with d
    lily "As much as I don't approve..."
    lily "I understand why you did this."
    show ep5 lilyhome_034 with d
    lily "If you want, I can tell you what I know about your father."
    show ep5 lilyhome_035 with d
    simon "Susan told me about his dealings with Sam and about the charity ball."
    show ep5 lilyhome_036 with d
    lily "Oh..."
    lily "Then you already know everything I know."
    show ep5 lilyhome_035 with d
    simon "I think so."
    show ep5 lilyhome_037 with d
    lily "Will you try to attend the ball?"
    show ep5 lilyhome_038 with d
    simon "Yes."
    simon "Will you be there too?"
    show ep5 lilyhome_039 with d
    lily "Oh, no. Not a chance."
    simon "Why not?"
$ debug_other_paths()
show ep5 lilyhome_040 with d
simon "You don't look very well."
show ep5 lilyhome_041 with d
lily "I don't want to be anywhere near a place serving alcohol."
show ep5 lilyhome_042 with d
simon "(Right... The night we had sex, she'd already had a few drinks.)"
simon "(And that time she offered me tea, I caught a whiff of booze coming from her cup.)"
simon "(That explains a lot.)"
show ep5 lilyhome_043 with d
simon "I think I should go."
show ep5 lilyhome_044 with d
lily "Of course."
lily "I won't try to make you stay."
show ep5 lilyhome_045 with d
lily "You should take this."
show ep5 lilyhome_046 with d
simon "Thanks."
show ep5 lilyhome_047 with d
lily "I deleted the videos of Susan, but I left your girlfriend's videos."
lily "She's pretty by the way."
show ep5 lilyhome_048 with d
simon "My girlfriend?"
simon "Are you talking about Chloe?"
show ep5 lilyhome_049 with d
lily "Yeah, the girl with the glasses."
show ep5 lilyhome_050 with d
simon "She's not my girlfriend."
show ep5 lilyhome_051 with d
lily "I see. Then she must be another sort of friend."
lily "She is very pretty though."
lily "Honestly, I wouldn't be surprised if you've already got a girlfriend."
show ep5 lilyhome_052 with d
lily "Anyway, I've already taken up too much of your time."
show ep5 lilyhome_053 with d
simon "Okay, I'll be off then..."
simon "Or..."
show ep5 lilyhome_054 with d
simon "Is it that you want me to stay?"
show ep5 lilyhome_055 with d
lily "No, you don't have to do that..."
lily "Unless you want to..."
menu:
    "Stay"(True):
        $ ep5_lilyhome_to_stay = True
        $ player_choice("ep5_lilyhome_to_stay:true")
        $ points_lily += 1
        show ep5 lilyhome_056 with d
        simon "I could stay for a while."
        show ep5 lilyhome_057 with d
        lily "Thank you."
        show ep5 lilyhome_058 with d
        simon "(Well, this is awkward.)"
        simon "(Come to think of it... we haven't said more than a few words to each other since that time we had sex.)"
        show ep5 lilyhome_059 with d
        lily "So..."
        simon "(Great! She's going to be the one to break the silence!)"
        show ep5 lilyhome_060 with d
        lily "... She's not your girlfriend?"
        lily "Do you have any other girls in your life?"
        show ep5 lilyhome_061 with d
        simon "Umm..."
        show ep5 lilyhome_062 with d
        lily "I'm sorry. That's not a subject to broach lightly."
        show ep5 lilyhome_063 with d
        lily "But you know..."
        lily "I've been thinking a lot about you and your college adventures."
        show ep5 lilyhome_064 with d
        lily "Reminded me of old times..."
        show ep5 lilyhome_065 with d
        simon "I bet there were a lot of guys chasing after you when you were a freshwoman."
        show ep5 lilyhome_066 with d
        lily "Not as many as you might think."
        lily "You could say, it took me a while to bloom."
        show ep5 lilyhome_067 with d
        lily "Boys didn't really notice me."
        lily "Except for Sam, that is."
        show ep5 lilyhome_068 with d
        lily "He treated me well and showered me with praises."
        lily "We started dating, and I found myself enjoying his company."
        lily "I even started taking better care of myself."
        show ep5 lilyhome_069 with d
        lily "So we ended up getting married at a very young age..."
        lily "... And these days, I feel like I never really enjoyed life all that much."
        show ep5 lilyhome_070 with d
        simon "Do you find yourself wishing you had enjoyed single life more?"
        show ep5 lilyhome_069 with d
        lily "Exactly."
        lily "Especially during my college days."
        show ep5 lilyhome_071 with d
        lily "Now I'm happy enough just being in the presence of college kids."
        show ep5 lilyhome_072 with d
        simon "Come now. You could always go back to college."
        show ep5 lilyhome_073 with d
        lily "I've already graduated, [name]."
        lily "I just wish I could relive those years."
        show ep5 lilyhome_074 with d
        lily "I wish I had studied a little less."
        lily "Gone to more parties."
        stop music fadeout 8
        show ep5 lilyhome_075 with d
        simon "You didn't miss out on much."
        show ep5 lilyhome_076 with d
        lily "Even so, I think I would've liked it."
        show ep5 lilyhome_077 with d
        simon "Hmm..."
        show ep5 lilyhome_078 with d
        simon "I could throw you a college party."
        simon "All we need is lots of cheap beer and bad music."
        show ep5 lilyhome_079 with d
        lily "I would say yes, but I don't drink beer."
        show ep5 lilyhome_077 with d
        simon "Right..."
        show ep5 lilyhome_080 with d
        lily "But I wouldn't mind a bit of music."
        show ep5 lilyhome_081_1 with d
        pause 1
        show ep5 lilyhome_081 with d
        simon "Then let's have a party."
        menu:
            "Put on some upbeat music"(True):
                $ ep5_lilyhome_put_on_some_upbeat_music = True
                $ player_choice("ep5_lilyhome_put_on_some_upbeat_music:true")
                play music love_will_save_the_day volume 0.3
                show ep5 lilyhome_082 with d
                lily "Oh..."
                show ep5 lilyhome_083 with d
                lily "I like this song!"
                show ep5 lilyhome_084 with d
                simon "You're not supposed to like it."
                simon "It's just loud music you try to block out and shout over."
                show ep5 lilyhome_085 with d
                lily "Then you suck at parties because I'm enjoying it!"
                show ep5 lilyhome_086 with d
                simon "I never said I was good at throwing parties!"
            "Put on some calm music"(True):
                $ ep5_lilyhome_put_on_some_calm_music = True
                $ player_choice("ep5_lilyhome_put_on_some_calm_music:true")
                play music celestial_walkers volume 0.3
                show ep5 lilyhome_087 with d
                lily "So this is what young people listen to these days?"
                show ep5 lilyhome_088 with d
                simon "I warned you the music would be bad."
                show ep5 lilyhome_089 with d
                lily "That you did."
                lily "Matches the cheap beer."
                show ep5 lilyhome_090 with d
                simon "The true spirit of any college party."
        $ debug_other_path()
        stop music fadeout 3
        show ep5 lilyhome_091 with d
        lily "So, what do we do now?"
        show ep5 lilyhome_092 with d
        simon "I don't know."
        simon "I haven't gotten to that part yet."
        play music what_about_trust fadein 3 volume 0.2
        show ep5 lilyhome_093 with d
        lily "I think we should dance."
        show ep5 lilyhome_094 with d
        simon "Are you sure? Usually people get drunk before they dance at parties."
        show ep5 lilyhome_095 with d
        lily "I don't need drinks to loosen up!"
        show ep5 lilyhome_094 with d
        simon "Loosen up? That's your idea for the next part?"
        show ep5 lilyhome_095 with d
        lily "Don't you enjoy dancing, [name]?"
        show ep5 lilyhome_096 with d
        simon "Umm..."
        simon "Well, actually..."
        show ep5 lilyhome_097 with d
        simon "...I love dancing."
        lily "Wow..."
        simon "I do what I can."
        show ep5 lilyhome_098 with d
        lily "Hmm..."
        show ep5 lilyhome_099 with d
        lily "(Those moves...)"
        show ep5 lilyhome_100 with d
        lily "(He's so delicate...)"
        show ep5 lilyhome_101 with d
        lily "(... Yet he knows how to take the lead.)"
        show ep5 lilyhome_102 with hpunch
        lily "(And being held like this...)"
        show ep5 lilyhome_103 with d
        lily "(It makes me feel young again.)"
        show ep5 lilyhome_104 with d
        pause
        show ep5 lilyhome_105 with d
        simon "Umm..."
        show ep5 lilyhome_106 with d
        lily "Don't worry. I'm not drunk this time."
        lily "And I already served Sam with the divorce papers."
        lily "We're not doing anything wrong."
        show ep5 lilyhome_107 with d
        simon "Are you sure?"
        show ep5 lilyhome_108 with d
        lily "Yes."
        lily "I don't want you to be my collegiate boy toy or anything."
        lily "I just want to feel you again."
        lily "Without the burden of guilt."
        show ep5 lilyhome_109 with d
        lily "And I think..."
        show ep5 lilyhome_106 with d
        lily "... No, I hope... you want me too."
        menu:
            "I want you"(True):
                $ ep5_lilyhome_i_want_to = True
                $ player_choice("ep5_lilyhome_i_want_to:true")
                jump ep5_17_lilysex
            "Not now":
                $ ep5_lilyhome_not_now = True
                $ player_choice("ep5_lilyhome_not_now:true")
                stop music
                show ep5 lilyhome_110 with d
                simon "Sorry, Lily. I think I should go."
                show ep5 lilyhome_111 with d
                lily "I get it."
                show ep5 lilyhome_112 with d
                lily "Take care, [name]."
                show ep5 lilyhome_113 with d
                simon "You too, Lily."
                jump ep5_18_afterlily
        $ debug_other_path()
    "Leave":
        $ ep5_lilyhome_go_away = True
        $ player_choice("ep5_lilyhome_go_away:true")
        stop music
        show ep5 lilyhome_111 with d
        simon "I think... I should go."
        lily "I get it."
        show ep5 lilyhome_112 with d
        lily "Take care, [name]."
        show ep5 lilyhome_113 with d
        simon "You too, Lily."
        jump ep5_18_afterlily
$ debug_other_path()