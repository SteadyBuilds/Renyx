label ep1_17_college_library:
    show ep1 tue_library_lib with long_fade
    dylan "Welcome to the library."
    dylan "And..."
    dylan "Oh! There she is!"
    show ep1 tue_library_dylan_hichloe with d
    play music horizon volume 0.25
    chloe "Hey, Dylan!"
    show ep1 tue_library_chloe_hidylan with d
    dylan "Hello, Chloe!" (what_bold=True)
    show ep1 tue_library_chloe_hisimon with d
    chloe "And — oh, [name]! I'm so glad to see you made it!"
    show ep1 tue_library_chloe_question1 with d
    chloe "Are you here for our club?"
    if chose('join_bookclub'):
        menu:
            "Yep, that's right"(True):
                show ep1 tue_library_simon_looksnice with d
                simon "Yeah. This place sure looks nice."
            "Not exactly":
                show ep1 tue_library_simon_dylanfoundme with d
                simon "Dylan found me wandering around and brought me this way."
        if chose('let_dylan_help'):
            show ep1 tue_library_dylan_helpsimon with d
            dylan "I'm pretty sure he came here to see you too, Chloe."
            show ep1 tue_library_chloe_ohcute with d
            chloe "Oh? Isn't that adorable."
            $ points_chloe += 1
    else:
        show ep1 tue_library_simon_lookatdylan with d
        simon "You know what? Yeah, I think I'll join you guys."
        show ep1 tue_library_chloe_great with d
        chloe "That's great!"
    show ep1 tue_library_chloe_tour1 with d
    chloe "Come on! Let me give you a tour."
    show ep1 tue_library_chloe_tour2 with d
    chloe "We usually have our meetings here."
    chloe "As you can see, there aren't many people around."
    show ep1 tue_library_chloe_tour3 with d
    chloe "This section is filled with old books that no one cares about."
    menu:
        "Not even you?"(True):
            $ points_chloe += 1
            show ep1 tue_library_chloe_mything with d
            chloe "They're not really my cup of tea."
            chloe "However, there are some interesting stories among them."
            show ep1 tue_library_chloe_maycare with d
            chloe "So, maybe I do care?"
        "What are they about?":
            pass
    show ep1 tue_library_chloe_skimming with d
    chloe "I tried skimming through a few of them."
    show ep1 tue_library_chloe_grabsbook with d
    chloe "One of them caught my attention. It's about this town."
    chloe "Most are just some old history books."
    show ep1 tue_library_simon_mybook with d
    stop music fadeout 4
    simon "By the way, you said you had some light reading for me."
    show ep1 tue_library_chloe_goget with d
    chloe "Oh, yeah! Let me go get it for you."
    show ep1 tue_library_simon_lookold with long_fade
    simon "These sure look old."
    show ep1 tue_library_simon_wait with d
    play music sprawling volume 0.25
    simon "Wait, what's this?"
    show ep1 tue_library_simon_magazine with d
    simon "This is my boss."
    dylan "Mmm... She's a total milf, dude!"
    simon "What's she doing on the cover of a magazine?"
    show ep1 tue_library_simon_businessmag with d
    simon "Must be about her business if I had to guess."
    simon "Got to check out the main article."
    show ep1 tue_library_chloe_foundit with d
    chloe "Found it!"
    show ep1 tue_library_chloe_huh with d
    chloe "Huh?"
    show ep1 tue_library_chloe_imback with d
    chloe "Hey, I'm back with your book!"
    chloe "Did you find something interesting over here?"
    show ep1 tue_library_simon_myboss with d
    simon "Yeah. My boss is on the cover of this old magazine."
    simon "But the article doesn't say much about her."
    show ep1 tue_library_simon_garbage with d
    chloe "Oh, that magazine's garbage."
    chloe "It's just a way for the rich and powerful people of this town to stroke their egos."
    show ep1 tue_library_chloe_yourboss with d
    chloe "I guess your boss is among their ranks."
    show ep1 tue_library_simon_dontknowmuch with d
    stop music fadeout 4
    simon "I don't know much about her, only that she's friends with my mom."
    simon "She doesn't like talking much about her past. At least, that's how it felt."
    show ep1 tue_library_dylan_jobforchloe with d
    play music coffee volume 0.25
    dylan "Sounds like a job for Chloe." (what_bold=True)
    show ep1 tue_library_chloe_dylan with d
    chloe "Dylan!"
    show ep1 tue_library_dylan_chloepi with d
    dylan "What? You're like a professional private investigator." (what_bold=True)
    dylan "If we were back in the motherland, she'd be KGB for sure." (what_bold=True)
    dylan "Chloe can find out anything about anyone." (what_bold=True)
    show ep1 tue_library_simon_doubts with d
    simon "(Really? Anyone, Dylan?!)"
    show ep1 tue_library_chloe_humble with d
    chloe "Honestly, it's not all that hard."
    chloe "People share way too much about themselves online."
    show ep1 tue_library_chloe_looking with d
    chloe "Are you looking into someone?"
    show ep1 tue_library_simon_mydad with d
    simon "You know what, I am."
    simon "My dad went missing when I was six."
    simon "I wanted to find out what happened to him."
    simon "I think he was involved with some bad people."
    show ep1 tue_library_chloe_tricky with d
    chloe "That's going to be a bit more tricky."
    chloe "I can't use the library's Wi-Fi to search all that. Text me what you know about him, and I'll see what I can find."
    show ep1 tue_library_simon_donthave with d
    simon "I mean, you don't have to."
    show ep1 tue_library_chloe_exciting with d
    chloe "Are you kidding? It sounds so interesting!"
    show ep1 tue_library_dylan_shecan with d
    dylan "Told you! She's your girl." (what_bold=True)
    dylan "I bet she could dig up some dirt on your boss as well if you're interested!" (what_bold=True)
    simon "My boss and my landlady seem very well acquainted."
    simon "That's kind of weird, right?"
    if chose('connections_mraldersonsusan'):
        simon "Apparently, my landlady's husband used to work with my boss, Susan."
        show ep1 tue_library_chloe_exciting with d
        chloe "The plot thickens."
    show ep1 tue_library_dylan_shecan with d
    dylan "Well, do you want Chloe to look into her?" (what_bold=True)
    menu:
        "Do it"(True):
            show ep1 tue_library_simon_letsdoit with d
            simon "Okay. Let's do it!"
            $ points_chloe += 1
            $ ep1_chloe_susan = True
        "Don't do it":
            show ep1 tue_library_simon_notnow with d
            simon "Not quite yet."
            $ ep1_chloe_susan = False
    show ep1 tue_library_simon_gowork with d
    simon "And speaking of Susan, I've got to get to work."
    show ep1 tue_library_chloe_textyou with d
    chloe "I'll text you what I find."
    dylan "I'll walk you out." (what_bold=True)
    stop music fadeout 3
    show ep1 tue_library_simon_how with d
    simon "How? Just how does she not know the truth about you?"
    show ep1 tue_library_dylan_secret with d
    dylan "Come on, dude. I've got more than one secret!"
    show ep1 tue_library_simon_how with d
    simon "All right. Well, I should get going."
    simon "Thanks for today, Dylan. You're a real lifesaver."
    show ep1 tue_library_dylan_secret with d
    dylan "No worries, bro."
    jump ep1_18_tue_susan