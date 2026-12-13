label ep5_20_beerpong:
play music the_comeback fadein 3 volume 0.4
show ep5 beerpong_001 with wipeleft
dylan "Now you don't look like a little lost freshman anymore."
show ep5 beerpong_002 with d
dylan "Come on. Beer pong's probably already started, and I'm ready to kick your ass!"
simon "We'll see about that!"
show ep5 beerpong_003 with d
simon "But, hold on. Who are our partners going to be?"
show ep5 beerpong_004 with d
dylan "Huh?"
show ep5 beerpong_005 with d
simon "Partners. Don't you play in teams of two?"
show ep5 beerpong_006 with d
dylan "I met up with Chloe before. She can play with me."
dylan "Now it's up to you to find a partner."
dylan "How about Julia?"
show ep5 beerpong_007 with vpunch
simon "Julia?!"
simon "Right! I left her alone at the pool!"
show ep5 beerpong_008 with d
simon "Hey! Where are you?"
simon "I need a professional beer pong partner."
show ep5 beerpong_009 with d
julia "I'm by the pool."
simon "Want to come play with me?" (what_italic=True)
julia "Are you trying to get me drunk, Twinkle Toes? I'm only nineteen."
show ep5 beerpong_003 with d
simon "(True. Better not risk it...)"
simon "Julia's out."
show ep5 beerpong_002 with d
dylan "I'll tell Chloe to bring a friend then."
show ep5 beerpong_010 with d
dylan "The beer pong challenge is about to begin! We need a referee!" (what_bold=True)
show ep5 beerpong_011 with d
sue "I'll be the ref."
show ep5 beerpong_012 with d
simon "Sue, what are you doing here?"
if chose("ep4_susanhome_suespy1") or chose("ep4_susanhome_suespy2"):
    show ep5 beerpong_013 with d
    sue "I'm not talking to you, fuckface."
    show ep5 beerpong_014 with d
    simon "Sue, are you still mad at me?"
    simon "Can't we move past this?"
    show ep5 beerpong_013 with d
    sue "Well, I am stuck at this university with you."
    sue "So we'll see."
    sue "Who knows? Maybe your situation will improve if you win."
else:
    show ep5 beerpong_015 with d
    sue "Remember when I said I was still deciding which college to attend?"
    sue "In the end, I decided to stay in Minerva Bay."
$ debug_other_path()
show ep5 beerpong_016 with d
simon "Glad you're staying."
simon "We'll end up seeing a whole lot more of each other."
show ep5 beerpong_017 with d
sue "Believe me, I hope that's not the case."
sue "In fact, if you see me in the hallways, you'd better pretend you don't even know me."
sue "The last thing I need is to have a sad little puppy dog following me around."
if chose("ep2_sue_stop"):
    show ep5 beerpong_018 with d
    simon "All right. We can keep meeting in secret if you want."
show ep5 beerpong_015 with d
sue "Just get over yourself."
show ep5 beerpong_018_1 with d
simon "So, why are you here anyway?"
show ep5 beerpong_019 with d
sue "It's a party. Everyone's here."
sue "Including your stupid friends."
show ep5 beerpong_020 with d
chloe "We're here!"
show ep5 beerpong_021 with d
alyssa "Hey, [name]!"
alyssa "I can't believe the three of us are finally able to do something together!"
show ep5 beerpong_022 with d
sue "The match will now begin!"
sue "I'll pour the beer."
if not chose("ep2_sue_stop") and chose("ep3_sat_chloesex_remove_clothes") and chose("ep4_alyssasex_take_the_step"):
    show ep5 beerpong_023 with d
    simon "(What the fuck...)"
    simon "(They're all here... at the same time!)"
    show ep5 beerpong_024 with d
    dylan "Dude, what's going on?"
    dylan "Did you just see a ghost?"
    show ep5 beerpong_025 with d
    simon "How do they all know each other?"
    show ep5 beerpong_024 with d
    dylan "I don't know, man. It's a party. The whole city's here."
    show ep5 beerpong_026 with d
    dylan "Relax. It's not like you've fucked them all or something."
    simon "About that..."
    show ep5 beerpong_027 with d
    dylan "Have you fucked every one of them?!"
    simon "Keep your voice down, Dylan!"
    dylan "Dude, teach me your secrets."
else:
    show ep5 beerpong_028 with d
    simon "(They're all here... at the same time!)"
    show ep5 beerpong_029 with d
    dylan "Dude, what's going on?"
    dylan "Did you just see a ghost?"
    show ep5 beerpong_025 with d
    simon "How do they all know each other?"
    show ep5 beerpong_029 with d
    dylan "I don't know, man. It's a party. The whole city's here."
$ debug_other_path()
show ep5 beerpong_030 with d
sue "Are we going to play? Or are we going to stand around and gossip all night?"
show ep5 beerpong_031 with d
dylan "Hmm..."
show ep5 beerpong_032 with d
alyssa "Partners then?"
simon "Let's bring it to them!"
show ep5 beerpong_033 with d
sue "Let the game begin!"
play music anything_you_want fadein 2 volume 0.37
show ep5 beerpong_034 with vpunch
pause 1.0
show ep5 beerpong_035 with d
chloe "What's going on, Dylan?"
chloe "Are you okay?"
dylan "[name] thinks he's the king." (what_bold=True)
dylan "Let's kick his ass." (what_bold=True)
show ep5 beerpong_036 with d
chloe "You've got the right person on your team."
chloe "Beer pong is all about math."
chloe "No one beats me at that."
show ep5 beerpong_037 with d
pause 1.0
show ep5 beerpong_038 with d
pause 1.0
show ep5 beerpong_039 with d
pause 1.0
show ep5 beerpong_040 with d
pause 1.0
show ep5 beerpong_041 with d
pause 1.0
show ep5 beerpong_042 with d
simon "I figured you didn't drink."
alyssa "I do a little, just because it's a party."
play sound ball_bouncing_1
show ep5 beerpong_043 with d
alyssa "Oh no!"
show ep5 beerpong_044 with d
simon "Don't worry, we'll bounce right back."
show ep5 beerpong_045 with d
dylan "That's what they say, right?" (what_bold=True)
dylan "Bad luck in the game, good luck in love." (what_bold=True)
show ep5 beerpong_046 with d
chloe "I think you've got that backward."
dylan "Which side are you on?" (what_bold=True)
show ep5 beerpong_047 with d
chloe "On the winning side!"
show ep5 beerpong_038 with d
pause
show ep5 beerpong_048 with d
pause 0.75
show ep5 beerpong_048_1 with d
pause 0.75
show ep5 beerpong_048_2 with d
pause 0.75
show ep5 beerpong_048_3 with d
pause 1.0
show ep5 beerpong_049 with d
simon "And here I am, thinking you didn't know how to play, Dylan!"
simon "You sure are good at faking stuff!"
show ep5 beerpong_050 with d
dylan "I'm not the only one faking things at this table." (what_bold=True)
show ep5 beerpong_051 with d
simon "Dude, what are you talking about?"
show ep5 beerpong_052 with d
dylan "I had no idea you were Mr. Popular." (what_bold=True)
dylan "From the looks of things, it seems like you never needed my help fitting in." (what_bold=True)
play sound ball_bouncing_2 volume 0.7
show ep5 beerpong_053 with d
chloe "Dylan! They're going to catch up with us if you keep that up!"
stop sound fadeout 2
show ep5 beerpong_054 with d
chloe "What's going on between the two of you?"
show ep5 beerpong_055 with d
dylan "Nothing, Chloe..." (what_bold=True)
show ep5 beerpong_056 with d
alyssa "What's going on between you and Dylan?"
show ep5 beerpong_057 with d
simon "I don't know."
simon "Let's just focus on the game. We're losing."
show ep5 beerpong_058 with d
pause 1.0
show ep5 beerpong_059 with d
pause 1.0
show ep5 beerpong_060 with d
dylan "How are things between you and [name]?" (what_bold=True)
play sound ball_bouncing_3 volume 0.7
show ep5 beerpong_061 with d
chloe "Look at what you made me do, Dylan!"
dylan "How is that my fault?" (what_bold=True)
stop sound fadeout 2
show ep5 beerpong_062 with d
pause 1.0
show ep5 beerpong_040_1 with d
pause 1.0
show ep5 beerpong_063 with d
alyssa "We're all tied up."
simon "Dylan needs to miss this one."
show ep5 beerpong_064 with d
dylan "I won't miss. I can't." (what_bold=True)
chloe "Calm your nerves, Dylan. You can do this!"
play sound ball_bouncing_4 volume 0.7
show ep5 beerpong_065 with d
dylan "Shit! Now we're going to lose!" (what_bold=True)
stop sound fadeout 2
show ep5 beerpong_066 with d
chloe "But [name] could still miss."
show ep5 beerpong_067 with d
simon "(I should let Dylan win this one...)"
simon "(He would be happy to get all that attention.)"
simon "(But I would also like to win.)"
menu:
    "Miss on purpose"(True):
        $ save("ep5_beerpong_miss_the_ball_on_purpose")
        $ points_dylan += 1
        play sound ball_bouncing_1 volume 0.7
        show ep5 beerpong_068 with d
        alyssa "Oh no!"
        show ep5 beerpong_069 with d
        dylan "Please don't miss." (what_bold=True)
        show ep5 beerpong_070 with d
        chloe "Just let me concentrate."
        show ep5 beerpong_071 with vpunch
        pause 1.0
        show ep5 beerpong_072 with d
        sue "The winners are: Dylan and Chloe!"
        sue "What's the punishment for the losers?"
        dylan "Body shots for the both of them!" (what_bold=True)
        show ep5 beerpong_073 with d
        simon "Is that okay with you?"
        alyssa "I... umm..."
        alyssa "Is there another punishment we can do?"
        show ep5 beerpong_074 with vpunch
        dylan "A punishment is a punishment!" (what_bold=True)
        chloe "Dylan, leave her alone!"
        show ep5 beerpong_075 with d
        alyssa "Sorry, guys. I think I should go..."
        show ep5 beerpong_076 with d
        sue "If she doesn't want to, [name] has to drink both shots."
        show ep5 beerpong_077 with d
        pause 0.75
        show ep5 beerpong_078 with d
        dylan "Just don't drink too much, yeah?" (what_bold=True)
        dylan "It didn't go too well last time." (what_bold=True)
        show ep5 beerpong_079 with d
        simon "Look who's talking."
        show ep5 beerpong_080 with d
        pause 1.0
    "Try to win":
        $ save("ep5_beerpong_hit_the_ball")
        show ep5 beerpong_081 with vpunch
        alyssa "We won! Great job, [name]!"
        show ep5 beerpong_082 with d
        pause 1.0
        show ep5 beerpong_083 with d
        sue "The winners are: [name] and Alyssa."
        sue "What's the punishment for the losers?"
        show ep5 beerpong_084 with d
        simon "They have to... umm..."
        simon "They, uh..."
        show ep5 beerpong_083 with d
        sue "Since you can't choose, I'll pick the punishment!"
        show ep5 beerpong_085 with vpunch
        sue "They have to kiss!"
        sue "... Or they'll have to take two shots."
        show ep5 beerpong_086 with d
        dylan "What do you want to do, Chloe?" (what_bold=True)
        chloe "Sorry, Dylan."
        show ep5 beerpong_087 with d
        pause 1.0
        show ep5 beerpong_082 with d
        pause 1.0
        show ep5 beerpong_088 with d
        pause 1.0
$ debug_other_path()
stop music fadeout 3
jump ep5_21_maddylan