label ep5_24_nextday:
play music morning_birds volume 0.3
scene black with longer_fade
""
show ep5 nextday_001 with longer_fade
simon "Ugh..."
show ep5 nextday_002 with d
simon "What the fuck...?"
show ep5 nextday_003 with d
simon "(My head is killing me...)"
play music kingston_blues fadein 10 volume 0.4
show ep5 nextday_004 with d
simon "(Wait, am I still at the frat house?)"
simon "(Where is everyone?)"
show ep5 nextday_005 with d
simon "(Ugh...)"
simon "(I'm such a mess.)"
simon "(I have to clean up and start getting ready for the ball.)"
show ep5 nextday_006 with d
simon "(My phone's dead.)"
simon "(There should still be plenty of time to figure everything out.)"
show ep5 nextday_007 with d
simon "(Oh, there's someone over there.)"
show ep5 nextday_008 with d
simon "Hey, um... Bruce, right?"
show ep5 nextday_009 with d
bruce "Dance Dance Supreme guy."
bruce "What are you doing here? Did you leave something here last night?"
show ep5 nextday_010 with d
simon "No. I just woke up a second ago, and I'm looking for a place to charge my phone."
show ep5 nextday_011 with d
bruce "You just woke up?"
simon "Yeah. I must have blacked out..."
show ep5 nextday_012 with d
bruce "Are you kidding? Everyone else left hours ago."
bruce "You can charge your phone here if you want."
show ep5 nextday_013 with d
simon "Thanks, Bruce."
simon "(I was not supposed to sleep here.)"
show ep5 nextday_014 with wiperight
simon "(I should check my texts. Better make sure I didn't worry anyone.)"
show ep5 nextday_015 with d
simon "Ninety-seven unread messages?!"
show ep5 nextday_016 with d
simon "Goddamn. It's already three in the afternoon!"
show ep5 nextday_017 with d
bruce "Hey, could you quiet down over there?"
bruce "But... Holy shit, dude. Ninety-seven messages."
bruce "Jealous girlfriend?"
show ep5 nextday_018 with d
simon "No... Most are just random texts from Dylan."
if chose("ep4_susanhome_accept_the_job"):
    simon "There are texts from my boss though."
    simon "I'm late meeting up with her..."
    show ep5 nextday_019 with d
    bruce "Someone's about to get fired..."
$ debug_other_path()
if chose("ep3_07_cafe2_agree_to_help"):
    show ep5 nextday_021 with d
    simon "There are also texts from my dance group."
    simon "I have to meet up with them before the ball."
    show ep5 nextday_020 with d
    bruce "You must be really serious about dance."
$ debug_other_path()
if chose("ep5_angels_accept_devillas_job"):
    show ep5 nextday_021 with d
    simon "(Shit. There's even a text from Devilla reminding me of our deal.)"
$ debug_other_path()
show ep5 nextday_021 with d
simon "There are a few people asking where I am."
simon "Maybe Dylan's right. I have a whole group of people surrounding me right now."
show ep5 nextday_022 with d
bruce "Honestly, dude, yesterday I saw you with a whole bunch of people having fun and enjoying the party."
bruce "It's been a while since I saw a freshman pull out all the stops."
bruce "Yet you seem a bit frazzled. What's going down?"
show ep5 nextday_023 with d
simon "I have a charity ball to go to tonight."
simon "It's really important."
show ep5 nextday_024 with d
simon "(What am I doing, telling all this to a complete stranger?)"
simon "You know, never mind."
show ep5 nextday_025 with d
bruce "No, wait. What's your deal?"
show ep5 nextday_023 with d
simon "It's just going to be hard getting in. And I don't know if I'm ready."
show ep5 nextday_026 with d
bruce "I don't know about any balls but mine. However..."
simon "However...?"
bruce "I can tell you one thing: It sounds like this is real important to you."
show ep5 nextday_027 with d
bruce "And if it's important to you, it's like how my balls are to me."
bruce "They're real important."
bruce "I once found a smudge on them and just about went crazy. Didn't know what to do."
show ep5 nextday_028 with d
simon "What?!"
show ep5 nextday_027 with d
bruce "The doctor I usually go to had no time to see me that day."
bruce "But I was going there one way or another."
bruce "So that's just what I did."
show ep5 nextday_029 with d
bruce "I went straight in the front door and demanded he see me."
show ep5 nextday_030 with d
simon "But wasn't that kind of... wrong?"
simon "You took someone else's spot."
show ep5 nextday_031 with d
bruce "Dude, that's what I'm telling you."
bruce "It wasn't wrong because, in the end, he did see me, and then he saw everyone else right after."
bruce "What I'm trying to say is, there's always a way."
show ep5 nextday_032 with d
bruce "Even if you have to kick down the front door and roar like a lion or something."
bruce "Yesterday, I saw your determination."
bruce "Today, I see your soul."
bruce "There isn't a thing you can't do, man!"
show ep5 nextday_033 with d
simon "Wow... That was... kind of inspirational at the end there."
simon "Thank you, Bruce."
show ep5 nextday_034 with d
simon "What was wrong with your balls in the end?"
show ep5 nextday_035 with d
bruce "Oh, it was nothing. Just a smudge after all."
show ep5 nextday_036 with d
simon "Hmm."
bruce "Now go kick some ass, tiger."
stop music fadeout 5
show ep5 nextday_037 with wiperight
simon "Thanks, Bruce."
jump ep5_25_preball