label ep5_21_maddylan:
if chose("ep5_beerpong_hit_the_ball"):
    play music muddy_up_the_dirt fadein 5 volume 0.37
    show ep5 maddylan_001 with d
    simon "Dylan! Hold up, man. What's going on?"
    dylan "You could've gone easy on me."
    dylan "Could've acted like a real bro."
    show ep5 maddylan_002 with d
    simon "But I am your bro."
else:
    show ep5 maddylan_003 with d
    play music muddy_up_the_dirt fadein 5 volume 0.37
    dylan "[name]! Wait a minute, man. What's going on?"
    simon "You crossed the line, Dylan."
    show ep5 maddylan_004 with d
    dylan "What'd I do?"
    show ep5 maddylan_005 with d
    simon "You embarrassed Alyssa in front of the whole party."
    simon "I just hope she doesn't get mad at me too."
    show ep5 maddylan_004 with d
    dylan "Sorry, dude. I just wanted to help a bro out, like I always do."
    show ep5 maddylan_005 with d
    simon "Do you think that was you being my bro back there?"
    show ep5 maddylan_004 with d
    dylan "But I am your bro."
$ debug_other_path()
if chose("let_dylan_help"):
    show ep5 maddylan_006 with d
    dylan "I helped you with Chloe when you asked me to."
    dylan "And I'm still waiting for you to return the favor."
    simon "Return the favor? I joined the book club for you."
    dylan "I mean helping out with girls in general."
    show ep5 maddylan_007 with d
    simon "Then pick one! Do it now! Right here at this party."
    simon "Pick a girl. I'll be your wingman."
    dylan "I'm not going to just pick someone."
    dylan "You think this is all about having sex?"
$ debug_other_path()
show ep5 maddylan_007_1 with d
simon "I don't understand why you're so angry."
show ep5 maddylan_006 with d
dylan "Of course you don't. Because you only think about yourself."
simon "Damn it, Dylan. Can you just cut this out and tell me what I did wrong?"
dylan "I asked you to help me fit in with these girls, but you're only helping yourself."
dylan "I met you at that café, and you rushed me straight out of there."
show ep5 maddylan_007_1 with d
simon "Dylan, this is the drinks talking."
simon "Plus, you're the one who started talking about the bear!"
show ep5 maddylan_006 with d
dylan "Maybe I wanted to tell your friend a cool story!"
show ep5 maddylan_008 with d
dylan "Speaking of which, how did you even meet all of those girls?"
dylan "I was supposed to be your wingman."
if chose("ep5_universityclass_apologize"):
    show ep5 maddylan_016 with d
    dylan "And you even agreed with the professor when she said those things about me!"
    show ep5 maddylan_009 with d
    simon "She wasn't exactly lying."
    show ep5 maddylan_016 with d
    dylan "Is that what you really think?"
else:
    show ep5 maddylan_007_1 with d
    simon "You're my wingman, dude. But sometimes you take things too far."
    simon "That's what the professor said about you."
    simon "Even then, I stood up for you."
    show ep5 maddylan_008 with d
    dylan "It's the least you could have done."
$ debug_other_path()
show ep5 maddylan_010 with d
simon "It's not like I planned all of this. Things just sort of happened..."
show ep5 maddylan_011 with d
dylan "Come on, man. You know what I'm talking about."
show ep5 maddylan_007 with d
simon "Dude, when I was meeting those girls, I wasn't going to be thinking about you."
simon "That would have been weird, to say the least."
if chose("ep3_04_challenge_won"):
    show ep5 maddylan_012 with d
    simon "I had to make a huge effort to win all three challenges and get you out of that jail cell."
    simon "Doesn't that count for something?"
    show ep5 maddylan_008_1 with d
    dylan "You've got me there."
else:
    show ep5 maddylan_008 with d
    dylan "I should have realized who you really were after all that happened at The Station."
    show ep5 maddylan_013 with d
    simon "Man, that challenge is insane. It's impossible to win."
    simon "You would know if you'd have been in there."
    show ep5 maddylan_008 with d
    dylan "Fuck you, [name]."
    show ep5 maddylan_015 with d
    simon "Fuck you too."
$ debug_other_path()
show ep5 maddylan_007_1 with d
simon "I don't get what you want."
dylan "I already told you."
show ep5 maddylan_014 with d
simon "What? You want me to grab a girl, strip you both naked, and lock the two of you in a room?"
dylan "That wouldn't be a horrible idea."
simon "The thing is, you're not even trying!"
show ep5 maddylan_007_1 with d
dylan "What do you mean?"
simon "You're running around behind that stupid mask of a foreign accent you wear to make yourself seem cool."
show ep5 maddylan_008 with d
dylan "My accent isn't stupid."
show ep5 maddylan_015 with d
simon "I've never even seen you approach a girl."
show ep5 maddylan_016 with d
dylan "I talk to girls."
show ep5 maddylan_015 with d
simon "You and Chloe have been friends for a while. I bet she would have given you a chance."
show ep5 maddylan_017 with d
dylan "I don't want your sloppy seconds, [name]."
dylan "You know what? Never mind."
show ep5 maddylan_018 with d
simon "(Where in the hell is all this coming from?)"
simon "(Maybe he's right. I could have helped him out a little more.)"
show ep5 maddylan_019 with d
simon "(I hope he calms down by tomorrow.)"
simon "(Then we can talk this through.)"
simon "(I should look for Julia. I shouldn't have left her alone.)"
stop music fadeout 8
show ep5 maddylan_020 with d
simon "(Where could she be?)"
show ep5 maddylan_021 with d
simon "(I hope she isn't mad at me too.)"
show ep5 maddylan_022 with d
simon "Where are you?"
julia "On the balcony."
show ep5 maddylan_023 with d
simon "The balcony?"
show ep5 maddylan_024 with d
julia "The view from up here is incredible. Come have a look!"
show ep5 maddylan_025 with wipeup
pause
jump ep5_22_juliaroof