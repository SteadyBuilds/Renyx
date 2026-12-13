label ep5_27_chase:
    play music mystical_tension volume 0.35 if_changed
    show ep5 chase_001 with wiperight
    simon "(I think Susan is on to me.)"
    simon "(Got to be smart about this.)"
    show ep5 chase_002 with d
    simon "(The mask helps a little, but if she gets too close, she'll recognize me.)"
    simon "(I have to be careful not to —)"
    play sound hitting_leather volume 0.7
    show ep5 chase_003 with hpunch
    simon "Ouch!"
    simon "Sorry!"
    show ep5 chase_004 with d
    woman_customer "No, I'm the one who should apologize. Don't worry about it."
    woman_customer "Wow, you're so tense!"
    woman_customer "Relax. It's really no big deal!"
    show ep5 chase_005 with d
    simon "(Tense...? Oh no.)"
    show ep5 chase_006 with d
    customer "What's wrong? You look like you just saw a ghost."
    show ep5 chase_007 with d
    simon "(Shit, is that Mae? She's that client of Susan's I made a delivery to way back when, huh?)"
    show ep5 chase_006 with d
    customer "[name], is that you?"
    show ep5 chase_007 with d
    simon "(She remembers my name!)"
    show ep5 chase_008 with d
    customer "I thought I recognized those strong arms from somewhere!"
    customer "I didn't think I'd see you here."
    customer "What a pleasant surprise."
    show ep5 chase_009 with d
    simon "Look, Mae. It's nice running into you, but I have some errands to —"
    show ep5 chase_010 with d
    customer "Errands? Those don't look like work clothes to me."
    customer "Speaking of work, after our last run-in, I asked Susan about you."
    customer "She didn't mention anything about you being here."
    show ep5 chase_011 with d
    customer "You wouldn't, by chance, have snuck in without her knowing, would you?"
    show ep5 chase_012 with d
    simon "Of course not."
    show ep5 chase_011 with d
    customer "That's what I thought."
    show ep5 chase_013 with d
    customer "So you wouldn't mind joining me for a drink over there in front of god and everyone."
    show ep5 chase_014 with d
    customer "Or, of course, we could go somewhere more private."
    show ep5 chase_015 with d
    simon "(Manipulative bitch!)"
    show ep5 chase_014 with d
    customer "It's up to you."
    menu:
        "Go with Mae":
            $ save("ep5_chase_go_with_mom")
            show ep5 chase_016 with d
            simon "Fine. Let's go somewhere more private."
            show ep5 chase_017 with d
            customer "Ah, this party just keeps getting better and better!"
            customer "Let's go."
            show ep5 chase_018 with d
            sam "Excuse me, Mae?"
            simon "(Holy shit.)"
            simon "(Not him.)"
            show ep5 chase_019 with d
            customer "Oh, Sam! I didn't see you over there."
            show ep5 chase_020 with d
            sam "Susan was looking for you. It seems urgent."
            customer "I see..."
            show ep5 chase_021 with d
            customer "I think our conversation will have to wait, [name]."
            customer "I'll find you later on."
            play sound high_heels_walk_on_wooden_floor volume 0.7
        "Don't go with her":
            $ save("ep5_chase_dont_go_with_mae")
            show ep5 chase_022 with d
            simon "I won't do either."
            simon "Do what you want with that. I don't really care."
            show ep5 chase_023 with d
            customer "Wow. So feisty."
            customer "I like it."
            show ep5 chase_024 with d
            customer "Let's see how long you can keep that up."
            show ep5 chase_025 with d
            sam "I don't think your pick-up line worked very well."
            show ep5 chase_026 with d
            simon "Fuck! Sam?!"
            simon "How long have you been there?"
            show ep5 chase_027 with d
            sam "Just got here."
    $ debug_other_path()
    stop sound fadeout 5
    show ep5 chase_028 with d
    sam "It seems you have a type."
    sam "Married women."
    show ep5 chase_029 with d
    simon "Is Mae married?"
    show ep5 chase_030 with d
    sam "No."
    sam "But from your answer I can tell you didn't know that."
    sam "And you didn't even care."
    show ep5 chase_031 with d
    sam "Scum."
    show ep5 chase_032 with d
    simon "Sam, what are you doing here?"
    show ep5 chase_033 with d
    sam "What am I doing here? I organized this event with Susan."
    sam "And right now, I'm supervising a delivery."
    sam "So I'm not going to fuck you up right here, but only because we're in public."
    show ep5 chase_034 with d
    sam "But I'd suggest you scram because my patience is running thin."
    show ep5 chase_035 with d
    simon "(A delivery? Why is Sam overseeing a delivery?)"
    simon "(It must be something extremely important. I should check it out.)"
    show ep5 chase_032 with d
    simon "Sam, I don't want any trouble."
    show ep5 chase_036 with d
    sam "Oh, but I do. Just not right this second in front of everyone."
    show ep5 chase_037 with d
    emily "Boys!"
    emily "No fighting!"
    show ep5 chase_038 with d
    simon "What? Emily?!"
    emily "Hello, [name]!"
    show ep5 chase_039 with d
    emily "Sam."
    show ep5 chase_040 with d
    simon "Emily, what are you doing here?"
    show ep5 chase_041 with d
    sam "Are you that dumb? She works for Susan, you little shit."
    show ep5 chase_042 with d
    emily "Sam! Don't talk to him like that."
    show ep5 chase_043 with d
    emily "Wow, there's so much negative energy between the two of you."
    emily "What happened, huh?"
    show ep5 chase_044 with d
    sam "This is neither the time nor the place to talk about it, Emily."
    show ep5 chase_045 with d
    simon "Yeah, Emily, don't even get me started..."
    show ep5 chase_043 with d
    emily "I thought you two would be such good friends!"
    show ep5 chase_046 with d
    emily "After all, wasn't it your wife, Lily, who gave [name] a room?"
    show ep5 chase_047 with d
    sam "My wife..."
    show ep5 chase_048 with d
    simon "(Their marriage is in shambles!)"
    show ep5 chase_049 with d
    emily "And you, [name]? Wasn't your father a good friend of Sam's?"
    show ep5 chase_050 with d
    simon "Friend?"
    show ep5 chase_051 with d
    emily "You think Emily here doesn't know a thing about this."
    emily "But she knows a whole lot."
    show ep5 chase_052 with d
    sam "What are you talking about?"
    play sound glasses_clink_toasting_thick volume 0.7
    show ep5 chase_053 with d
    emily "Wow, you two are so tense."
    emily "You could both use a drink."
    show ep5 chase_054 with d
    emily "Ta-da."
    emily "Here you go."
    show ep5 chase_055 with d
    simon "Oh, what the hell..."
    show ep5 chase_056 with d
    sam "Mmm..."
    show ep5 chase_057 with d
    sam "I really needed that."
    show ep5 chase_058 with d
    emily "Wow, you both slammed those!"
    show ep5 chase_057 with d
    sam "It's the only way I can put up with looking at that dumb face of his."
    play sound door_heavy volume 0.5
    show ep5 chase_059 with d
    sam "Now, I need to get back to work. The delivery man should be here by now."
    show ep5 chase_060 with d
    simon "I'm coming with you!"
    sam "What are you talking about?"
    stop music
    play sound tinnitus loop volume 0.05
    show ep5 chase_061 with vpunch
    sam "Ugh... My head."
    play sound_2 heartbeat_distant volume 0.7 loop
    show ep5 chase_063 with d
    simon "Something feels... off..."
    show ep5 chase_062 with d
    emily "You two don't look so hot."
    emily "Why don't you come with me and take a load off?"
    stop music fadeout 5
    scene black with long_dissolve
    play sound_2 body_fall_mat8 volume 0.7
    pause 0.5
    play sound_2 body_fall volume 0.7
    pause 1
    stop sound fadeout 2
jump ep5_28_blackout