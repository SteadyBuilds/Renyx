label ep5_19_fratparty:
play music gameday volume 0.35
show ep5 fratparty_001 with wiperight
simon "(This is my first college party. I've got to make sure I don't screw up tonight.)"
show ep5 fratparty_002 with d
simon "(I should look for Dylan.)"
show ep5 fratparty_003 with d
simon "(He should be here by now, and it won't be hard to find him with that dyed hair of his.)"
play sound door_thud volume 0.7
show ep5 fratparty_004 with wiperight
simon "(Why are all these people wearing bathing suits?)"
simon "(No one said anything about a pool party.)"
show ep5 fratparty_005 with d
simon "(There's no way I can go into a pool wearing this.)"
show ep5 fratparty_006 with d
chloe "You forgot your bathing suit, didn't you?"
show ep5 fratparty_007 with d
simon "No one said anything about bathing suits."
stop music fadeout 5
show ep5 fratparty_008 with d
chloe "Of course they didn't. They never tell the freshmen. Then they all have to jump in the pool in their underwear... or nothing."
simon "There's no way I'm jumping into any pool wearing this."
play music phuket volume 0.35 fadein 5
show ep5 fratparty_009 with d
chloe "You're lucky to have a friend who knows things."
play sound door_thud volume 0.5
show ep5 fratparty_010 with wiperight
simon "Are you just going to stand there and watch me change?"
if chose("ep3_sat_chloesex_continue"):
    show ep5 fratparty_010 with d
    chloe "Nothing I haven't seen before."
    chloe "And you know I like watching."
else:
    show ep5 fratparty_011 with d
    chloe "I'll give you some space."
$ debug_other_path()
if chose("ep4_livingsituation_chloe"):
    show ep5 fratparty_012 with d
    chloe "So, have you found a way to get into the ball tomorrow?"
    show ep5 fratparty_013 with d
    chloe "I tried everything, but I couldn't get your name on the list."
else:
    show ep5 fratparty_014 with d
    chloe "So, the ball is tomorrow. Do you know how you're going to get in?"
    show ep5 fratparty_015 with d
    simon "Not quite yet... Do you have any ideas?"
    show ep5 fratparty_013 with d
    chloe "I tried to get your name on the list, but it didn't work."
    show ep5 fratparty_016 with d
    simon "Wow, you actually tried?"
    show ep5 fratparty_013 with d
    chloe "Oh, I tried everything."
$ debug_other_path()
show ep5 fratparty_017 with d
simon "(What does she mean by \"tried everything\"?)"
show ep5 fratparty_018 with fade
chloe "Hello, Susan."
chloe "You'll do exactly as I say and put his name on that list..."
show ep5 fratparty_018_1 with d
chloe "If you don't, I'll have to release a certain video of you to the public."
susan "You don't scare me."
susan "And you're delusional if you think that video of me and Lily would ruin my reputation."
show ep5 fratparty_018_2 with d
chloe "I'm not talking about that."
chloe "I'm talking about the video of you groping a college student."
show ep5 fratparty_013 with fade
chloe "[name]? Are you going to change soon, or are you just going to stand there?"
show ep5 fratparty_019 with wiperight
simon "Are you sure about this, Chloe? Aren't they too short?"
chloe "Trust me. Women love a man in swim briefs."
if chose("ep3_sat_chloesex_continue"):
    show ep5 fratparty_020 with d
chloe "(Especially when they have a package like yours.)"
play sound door_open_hard volume 0.7
show ep5 fratparty_021 with d
julia "Oh, sorry. I thought there was no one in here."
show ep5 fratparty_022 with d
simon "Julia? You're here already?"
show ep5 fratparty_023 with d
julia "[name]? What's going on in here?"
show ep5 fratparty_024 with d
simon "Chloe was just helping me. I didn't bring a bathing suit."
show ep5 fratparty_025 with d
chloe "Oh, the two of you came together?"
chloe "I should get going then..."
chloe "We can talk another time."
show ep5 fratparty_026 with d
chloe "See you at the pool!"
show ep5 fratparty_027 with d
julia "That swimsuit looks good on you, Twinkle Toes."
show ep5 fratparty_028 with d
simon "You think so?"
simon "I feel weird leaving the bathroom wearing only this."
show ep5 fratparty_029 with d
julia "If you go out like that..."
show ep5 fratparty_030 with d
julia "I can go out like this."
show ep5 fratparty_031 with d
julia "... Just so you feel better."
show ep5 fratparty_032 with d
simon "I guess we're going then."
play sound_3 school_crowd volume 0.1 loop
show ep5 fratparty_033 with wiperight
simon "We need to do something to fit in more."
show ep5 fratparty_034 with d
simon "And I need a way to get my mind off of everything."
simon "The ball is tomorrow after all."
show ep5 fratparty_035 with d
julia "I think your swimsuit is doing a good enough job calling attention to us."
play sound girls_laughing volume 0.5 
play sound_2 photo volume 0.7
show ep5 fratparty_036 with d
pause
show ep5 fratparty_037 with d
simon "Um, I'm not sure if this is the best way of fitting in."
show ep5 fratparty_038 with d
julia "[name], check that out!"
show ep5 fratparty_039 with d
simon "Dance Dance Supreme!"
show ep5 fratparty_040 with d
julia "We have to play!"
if chose("ep1_win_arcade"):
    show ep5 fratparty_041 with d
    simon "I don't want to humiliate you in front of the whole frat party though."
else:
    show ep5 fratparty_042 with d
    simon "That's all I need, to be humiliated by a girl at a frat party."
$ debug_other_path()
stop music fadeout 5
show ep5 fratparty_043 with d
julia "Who said we need to compete against each other, dummy?"
show ep5 fratparty_044 with d
julia "We can play in co-op mode."
play music purple_tangerine_no_vocals volume 0.2
$ musicvar1 = renpy.music.get_playing()
play music purple_tangerine_vocals volume 0.2
$ musicvar2 = renpy.music.get_playing()
$ renpy.music.set_volume(0.2, 0.0)
$ renpy.music.set_volume(0.0, 0.0, channel="music_2")
$ renpy.music.play(musicvar1, channel="music", loop=True, synchro_start=True)
$ renpy.music.play(musicvar2, channel="music_2", loop=True, synchro_start=True)
$ renpy.music.set_volume(0.2, 0.0)
show ep5 fratparty_045 with d
julia "Attention, everyone!"
julia "You're about to see the greatest Dance Dance Supreme duo the world has ever seen!"
simon "(What's she doing?)"
julia "Come on, [name]!"
show ep5 fratparty_046 with d
bruce "Who's this girl?"
show ep5 fratparty_047 with d
heather "She sure is cocky!"
heather "I won't allow it."
show ep5 fratparty_048 with d
heather "What she's saying is ridiculous. Nobody beats us at DDS."
show ep5 fratparty_049 with d
julia "That's what you think!"
julia "Whoever loses has to jump naked into the pool!"
show ep5 fratparty_050 with d
heather "Deal!"
show ep5 fratparty_051 with d
julia "Are you ready to rock?"
show ep5 fratparty_052 with d
heather "The competition will now begin!"
heather "Bruce and Heather against Julia and [name]."
heather "The couple that scores the most points in a single match wins!"
heather "The couple that loses will have to jump into the pool naked — in front of the whole party!"
show ep5 fratparty_053 with d
heather "But to make things a little more interesting..."
show ep5 fratparty_054 with d
heather "We'll have to dance tied together." (what_italic=True)
show ep5 fratparty_055 with d
simon "(How are we supposed to dance like this?)"
show ep5 fratparty_056 with d
julia "Hold onto my waist."
simon "Have you done this before?"
$ renpy.music.set_volume(0.0, 0.2)
$ renpy.music.set_volume(0.2, 0.2, channel="music_2")
show ep5 fratparty_057 with d
julia "Nope. But we just need to make good use of our hands."
play sound game_sfx_1 volume 0.5
show ep5 fratparty_058 with d
pause
play sound game_sfx_2 volume 0.5
show ep5 fratparty_059 with d
pause
play sound game_sfx_6 volume 0.5
show ep5 fratparty_060 with d
pause
show ep5 fratparty_061 with d
pause
stop music fadeout 5 
$ renpy.music.stop(channel="music_2", fadeout=5)
$ renpy.music.set_volume(0.2, 0.0)
queue music toy_shed_blues volume 0.35
play sound applause_cheer_small volume 0.3 
show ep5 fratparty_062 with d
julia "Someone sure got excited."
stop sound fadeout 3
show ep5 fratparty_063 with d
simon "I'd say two people did."
show ep5 fratparty_064 with d
simon "(It's a pretty good score... for a rookie.)"
simon "(But if they've played like this before, we're definitely going to lose.)"
show ep5 fratparty_065 with d
julia "Now it's your turn!"
show ep5 fratparty_066 with d
julia "Let's help each other hide our... excitement."
show ep5 fratparty_067 with d
julia "I can still feel you, [name]."
show ep5 fratparty_068 with d
simon "Sorry."
show ep5 fratparty_069 with d
bruce "Damn, this is going to be hard."
heather "I figured they'd just fall over."
play sound bit_ui_warning_buzz volume 0.5 
show ep5 fratparty_070 with d
heather "My foot, Bruce!"
bruce "Sorry, baby."
show ep5 fratparty_071 with d
bruce "Ouch, Heather!"
play sound body_fall_mat8 volume 0.7
play sound_2 small_crowd_laughing volume 0.8 
show ep5 fratparty_072 with vpunch
heather "Nooooo!!!"
show ep5 fratparty_073 with d
julia "We won!"
show ep5 fratparty_074 with d
heather "Look at what you did!"
bruce "Sorry!"
heather "You're making me look ridiculous!"
show ep5 fratparty_075 with d
julia "A bet is a bet."
julia "Undress, you two!"
show ep5 fratparty_076 with d
heather "This is all your fault."
bruce "It's not my fault. You stepped on my toes."
show ep5 fratparty_077 with wiperight
pause
play sound crowd_medium_sized_crowd_laughing_out_loud volume 0.5 
show ep5 fratparty_078 with d
pause
play sound swimming_1 volume 0.7
show ep5 fratparty_078_1 with d
pause
show ep5 fratparty_079 with d
pause
show ep5 fratparty_080 with d
simon "Wait, Julia. Hold up."
show ep5 fratparty_081 with d
julia "Why?"
show ep5 fratparty_082 with d
julia "[name]!"
show ep5 fratparty_083 with d
simon "I can't let anyone see me like this!"
show ep5 fratparty_084 with d
julia "Don't worry about it."
show ep5 fratparty_085 with d
julia "I'd prefer if no one else saw it anyway."
julia "So to celebrate, we're going to..."
play sound swimming_1 volume 0.7
show ep5 fratparty_086 with hpunch
julia "Go for a swim in the pool!"
show ep5 fratparty_087 with d
simon "What was that for, Julia?"
show ep5 fratparty_088 with d
julia "You needed to cool off a little."
show ep5 fratparty_089 with d
simon "How about you?"
simon "Are you coming or what?"
show ep5 fratparty_090 with d
julia "No, thank you."
julia "Chlorine is bad for my hair."
show ep5 fratparty_091 with d
dylan "Hey, [name]! I was looking for you!" (what_bold=True)
show ep5 fratparty_092 with d
simon "Hey, Dylan!"
play sound swimming_getting_out_of_pool volume 0.5
show ep5 fratparty_093 with d
dylan "Swimming is for losers, man! Get out." (what_bold=True)
show ep5 fratparty_094 with d
dylan "*Whispers.* What are you wearing, dude?"
show ep5 fratparty_095 with d
simon "Ask Chloe."
simon "She's the one who gave them to me."
show ep5 fratparty_096 with d
dylan "*Whispers.* I have a pair of swim trunks in the car. I'll go get them for you."
dylan "*Whispers.* Then we can play beer pong. I want to challenge you to a match."
show ep5 fratparty_097 with d
simon "Give me a second..."
stop sound_3
call ask_for_review from _call_ask_for_review
jump ep5_20_beerpong