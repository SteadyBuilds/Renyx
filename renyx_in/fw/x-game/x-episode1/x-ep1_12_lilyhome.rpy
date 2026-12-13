label ep1_12_lilyhome:
    show ep1 mon_lilyhome_house with long_fade
    simon "Whoa! Her house is huge!"
    show ep1 mon_lilyhome_simonthinks with d
    simon "I hope her husband isn't home."
    simon "He might not be in a good mood, based on how Lily was talking before."
    show ep1 mon_lilyhome_lightson with d
    simon "The lights are on, so she's probably still up."
    show ep1 mon_lilyhome_doorbell with d
    play sound intercom_ring
    pause
    play sound phone_receive_unhook
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "Hello?"
    show ep1 mon_lilyhome_intercomm_simon with d
    if chose('callsher_lily'):
        simon "Hey, Lily. It's me, [name]."
    else:
        simon "Hello, Mrs. Alderson. It's me, [name]."
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "[name]? Is something the matter?"
    show ep1 mon_lilyhome_intercomm_simon with d
    simon "May I come in?"
    show ep1 mon_lilyhome_intercomm_lily with d
    lily "Do you know what time it is?"
    simon "..."
    lily "Well, can't just leave you out there in the cold."
    play sound gate_open volume 0.8
    show ep1 mon_lilyhome_entrance_opengate with d
    lily "Come in."
    show ep1 mon_lilyhome_entrance_entering with d
    pause
    play sound opening_door_1 volume 0.8
    show ep1 mon_lilyhome_entrance_lily_opensdoor with fade
    play music stunned_man volume 0.25
    lily "So? Is there something wrong with your room?"
    show ep1 mon_lilyhome_entrance_lily_silent with d
    simon "No, it's nothing like that. I just realized I forgot to buy a towel."
    simon "And I was wondering if I could borrow one from you."
    menu:
        "Joke"(True):
            simon "You'll get it back. It's not like you don't know where I live."
            $ points_lily += 1
        "Don't joke":
            pass
    show ep1 mon_lilyhome_ent_simontowel with d
    simon "I'll make sure to wash it and bring it back tomorrow."
    show ep1 mon_lilyhome_ent_nope with d
    lily "I can't let you just walk off with one of my nice towels."
    show ep1 mon_lilyhome_entrance_lily_thinks with d
    lily "But I guess I did promise Susan I'd look out for you, so..."
    show ep1 mon_lilyhome_entrance_lily_deepbreath with d
    lily "You may use my bathroom."
    show ep1 mon_lilyhome_entrance_lily_borrow with d
    lily "I also wouldn't mind letting you borrow some of my husband's clothes if you need them."
    show ep1 mon_lilyhome_entrance_simonask with d
    if chose('lily_husband'):
        simon "Are you sure that's okay?"
        simon "I couldn't help but notice you didn't seem too happy talking about him earlier."
        show ep1 mon_lilyhome_entrance_lily_deepbreath with d
        lily "Don't worry. He's not even home."
        simon "Sorry about that by the way. I tend to ask too many questions."
        show ep1 mon_lilyhome_entrance_lily_borrow with d
        lily "It's okay."
        lily "Susan warned me you'd be like that."
        simon "Are you two friends?"
        lily "She used to work with my husband."
        lily "But enough talk."
        $ connections_mraldersonsusan = True
        $ player_choice("connections_mraldersonsusan:true")
    else:
        $ player_choice("connections_mraldersonsusan:false")
        simon "Will he be okay with that?"
        show ep1 mon_lilyhome_entrance_lily_scoffs with d
        lily "Who cares? He isn't even home."
        lily "You can keep them for all I care."
        show ep1 mon_lilyhome_entrance_simonask with d
        simon "..."
        show ep1 mon_lilyhome_entrance_lily_wontknow with d
        lily "Stop worrying. He won't even notice."
        if chose('callsher_lily'):
            simon "Thanks. I appreciate it, Lily."
        else:
            simon "Thanks. I appreciate it, Mrs. Alderson."
            lily "It's Lily."
    show ep1 mon_lilyhome_enter with d
    lily "Come. The bathroom's upstairs. I'll go get you some clothes."
    show ep1 mon_lilyhome_enter2 with d
    stop music fadeout 4
    lily "You'll find everything you need in there."
    lily "I'll finish my yoga session while you're doing you're thing."
    jump ep1_12b_lily_bath