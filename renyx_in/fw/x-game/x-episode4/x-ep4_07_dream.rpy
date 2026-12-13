label ep4_07_dream:
    play music dreamland fadein 3 volume 0.4
    show ep4 dream_001 with long_fade
    simon "(I have to go see Susan.)"
    simon "(She said she wants to \"have a talk\" with me.)"
    simon "(Wait. How did I get here?)"
    show ep4 dream_002 with d
    simon "(Oh, I'm dreaming.)"
    simon "(Will I see Emily again?)"
    if not choice_made('red_drink'):
        play sound coming_angel volume 0.25
        show ep4 dream_002_1 with d
        simon "..."
        pause 0.5
        show ep4 dream_003_1 with d
        pause 0.5
        show ep4 dream_003 with d
        angela "Emily? Who's Emily?"
        show ep4 dream_004 with d
        simon "Oh! Hi, Angela."
        show ep4 dream_005 with d
        simon "Wait, Angela?! What are you doing in my dream?"
        show ep4 dream_006 with d
        angela "It was you who called me here."
        show ep4 dream_007 with d
        simon "How so?"
        show ep4 dream_006_1 with d
        angela "Back when you chose the blue drink..."
        angela "That was your subconscious saying you want me."
        show ep4 dream_008 with d
        simon "Right..."
        show ep4 dream_009 with d
        angela "Basically, I'm your consciousness manifest, and this is the shape I took."
        show ep4 dream_009_1 with d
        simon "I like this shape."
        show ep4 dream_010 with d
        simon "If we're in a dream, does that mean I can do..."
        show ep4 dream_011 with d
        simon "... whatever I want?"
        show ep4 dream_012 with d
        angela "Yes! So today we're going to face your fears!"
        angela "Your boss is waiting for you."
        show ep4 dream_008_1 with d
        simon "Are you serious?"
        show ep4 dream_006 with d
        angela "Absolutely! After all, your conscience is showing you the way."
        show ep4 dream_013 with d
        angela "Off you go!"
    else:
        play sound booom
        show ep4 dream_014 with vpunch
        devilla "And who the fuck is this Emily bitch?" (what_bold=True)
        show ep4 dream_015 with d
        simon "Huh? Devilla?"
        simon "What are you doing here?"
        show ep4 dream_016 with d
        devilla "Look around you, boy." (what_bold=True)
        devilla "You died and went to hell." (what_bold=True)
        show ep4 dream_017 with d
        simon "What?!"
        show ep4 dream_018 with d
        simon "Hmm... Hell doesn't look so bad."
        show ep4 dream_019 with d
        simon "But what did I do to end up here?"
        show ep4 dream_020 with d
        devilla "You drank the red drink. Remember?" (what_bold=True)
        show ep4 dream_021 with d
        devilla "Now, poof! Your conscience sent you straight to hell." (what_bold=True)
        show ep4 dream_022 with d
        simon "Right. Of course."
        simon "Now, if you don't mind, I'm going to wake up from this dream real quick."
        show ep4 dream_023 with d
        devilla "Wait. You're in hell." (what_bold=True)
        devilla "You have to suffer down here." (what_bold=True)
        show ep4 dream_024 with d
        devilla "Go talk to your boss." (what_bold=True)
    show ep4 dream_025 with Dissolve(1)
    simon "Shit. Let's get this over with then."
    show ep4 dream_026 with d
    simon "Hello, Susan. I..."
    show ep4 dream_027 with d
    susan "Hi, Charlie! It's a pity you couldn't make it today."
    show ep4 dream_028 with d
    simon "(Charlie?)"
    show ep4 dream_029 with d
    susan "I want you here tomorrow though, just as soon as I'm done talking with you-know-who."
    show ep4 dream_030 with d
    simon "(Is she talking about... my father?)"
    show ep4 dream_031 with d
    susan "[name]?"
    show ep4 dream_032 with d
    simon "Oh. Hey."
    show ep4 dream_033 with d
    susan "Why are you naked?"
    show ep4 dream_034 with vpunch
    simon "What?!"
    play sound evil_laugh volume 0.5
    show ep4 dream_035 with hpunch
    pause 2
    play sound impact
    stop music
    show ep4 dream_036 with vpunch
    simon "What?!"
    show ep4 dream_037 with d
    simon "Ah! It was just a dream."
    jump ep4_08_susanphone