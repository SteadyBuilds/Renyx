label ep1_06_bookstore:
    stop music fadeout 4
    hide screen cellphone
    play sound door_shop_bell
    show ep1 mon_bookstore_entrance_surprise with fade
    simon "Wow, this place looks even nicer on the inside."
    unknown_chloe "Don't you even mean \"bigger\" on the inside?"
    play music horizon volume 0.25
    simon "Huh?"
    show ep1 anim_chloe_pan with d
    $ pause(13)
    unknown_chloe "That's how the line is supposed to go."
    scene ep1 mon_bookstore_ent_chloe_reg with d
    unknown_chloe "They usually say it's bigger on the inside."
    unknown_chloe "You know... from Doctor Who..."
    simon "..."
    show ep1 mon_bookstore_ent_chloesad with d
    unknown_chloe "Sorry..."
    show ep1 mon_bookstore_ent_simon_work with d
    simon "Umm, do you work here?"
    unknown_chloe "Nope, But can I help you with anything?"
    show ep1 mon_bookstore_ent_simon_speaks with d
    simon "Well, classes start next week, and I do have a couple books I need to grab."
    show ep1 mon_bookstore_ent_chloe_reg_fresh with d
    unknown_chloe "You a freshman?"
    show ep1 mon_bookstore_ent_simon_freshman with d
    simon "What gave it away?"
    show ep1 mon_bookstore_ent_chloe_smiles with d
    unknown_chloe "Just a guess. We all have this lost look about us at times."
    unknown_chloe "Wait. Don't tell me you go to Minerva Bay College too?"
    show ep1 mon_bookstore_ent_chloe_intrigued with d
    simon "Are you a student there as well?"
    show ep1 mon_bookstore_ent_chloe_too with d
    unknown_chloe "I started last semester, so I guess you could say I'm a freshwoman."
    show ep1 mon_bookstore_ent_simon_reg with d
    simon "Got ya. Well, I haven't visited the campus yet. I'm planning to do that tomorrow."
    show ep1 mon_bookstore_ent_chloe_chloe with d
    unknown_chloe "Oh, I see! I'm Chloe by the way."
    show ep1 mon_bookstore_ent_simon_reg with d
    simon "[name]."
    show ep1 mon_bookstore_chloe_help with d
    chloe "So, what can I help you with?"
    show ep1 mon_bookstore_chloe_help_s with d
    simon "I thought you said you didn't work here."
    show ep1 mon_bookstore_chloe_help_smile with d
    chloe "I don't. But I know this place better than anyone."
    show ep1 mon_bookstore_chloe_followme with d
    chloe "Follow me. I'll show you where to get started."
    show ep1 mon_bookstore_chloe_back_letssee with d
    chloe "Let's see..."
    chloe "Ah! There you are!"
    show ep1 mon_bookstore_chloe_back_down with d
    chloe "You'll need this one."
    show ep1 mon_bookstore_chloe_back_up1 with d
    chloe "And that one."
    menu:
        "Grab the book"(True):
            play sound pulling_book_from_bookshelf
            show ep1 mon_bookstore_simon_back_book with d
            simon "I'll get it."
            $ ep1_bookshelf_you = True
            $ points_chloe += 1
        "Let her get it":
            show ep1 mon_bookstore_chloe_back_book with d
            chloe "Let me get that for you."
            show ep1 mon_bookstore_chloe_back_service with d
            chloe "These shelves sure are high!"
            play sound pulling_book_from_bookshelf
            show ep1 mon_bookstore_chloe_back_book_you with d
            $ ep1_bookshelf_you = False
            chloe "Here you go."
    show ep1 mon_bookstore_simon_ent_all with d
    simon "Are these all I need?"
    show ep1 mon_bookstore_chloe_ent_light with d
    chloe "They'll do, but I could recommend some extra light reading if you'd like."
    show ep1 mon_bookstore_chloe_simon_ent_books with d
    simon "You sure do like books."
    show ep1 mon_bookstore_ent_chloe_bookclub with d
    chloe "I run a book club at the college library."
    show ep1 mon_bookstore_ent_chloe_reg_asks with d
    chloe "Are you into books?"
    show ep1 mon_bookstore_ent_chloe_reg_silent with d
    menu:
        "Of course"(True):
            $ ep1_you_like_books = True
            simon "Of course I am! I love books."
            show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
            chloe "Really?!"
            chloe "That's great!"
            show ep1 mon_bookstore_ent_chloe_reg_silent with d
            $ points_chloe += 1
            chloe "What do you like to read?"
            menu:
                "Fiction"(True):
                    $ you_like_fiction = True
                    $ player_choice("you_like_fiction:true")
                    simon "I'm more into fiction."
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_veryhappy with d
                    chloe "Really? Science fiction? Fantasy? Epics?"
                    simon "Well, I..."
                    chloe "You know what? You should join our book club!"
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
                    $ points_chloe += 1
                    simon "(She's practically overflowing with excitement!)"
                "Non-fiction":
                    simon "I mostly read non-fiction."
                    $ player_choice("you_like_fiction:false")
                    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
                    chloe "Self-help books and the like?"
                    chloe "I guess those have their merit..."
                    show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
                    chloe "Still, I think you should drop by our book club."
        "Nah":
            $ ep1_you_like_books = False
            simon "I prefer movies and TV shows."
            show ep1 mon_bookstore_ent_chloe_reg_speaks with d
            chloe "Not Doctor Who apparently..."
            show ep1 mon_bookstore_ent_chloe_reg_speaks_happy with d
            chloe "I also enjoy movies and shows, but most of the good ones are based on books anyway."
            chloe "All the more reason why you should stop by our book club."
    show ep1 mon_bookstore_ent_chloe_reg_speaks_veryhappy with d
    chloe "Let me tell you more about it."
    chloe "It's not the most popular club on campus, but we have fun."
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "Honestly, I wish life were more like books sometimes."
    show ep1 mon_bookstore_ent_chloe_reg_silent with d
    simon "How so?"
    show ep1 mon_bookstore_ent_chloe_deepthought1 with d
    chloe "You know, it's just that in some books you can see the world through every character's eyes."
    chloe "That way, you get to know the whole truth."
    show ep1 mon_bookstore_ent_chloe_deepthought2 with d
    chloe "In real life, you never know who you can trust."
    chloe "That's why I like our book club. I can figure out the whole story there."
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "We pick a book, and then we decide how many chapters to read per week."
    show ep1 mon_bookstore_chloe_points with d
    chloe "This month we're reading this one."
    show ep1 mon_bookstore_chloe_excitement with d
    chloe "The story is actually pretty good!"
    show ep1 mon_bookstore_ent_chloe_reg_speaks with d
    chloe "This one was Dylan's suggestion."
    chloe "He even gave me a version of it in Russian."
    chloe "Dylan's a member of our club."
    chloe "Right now, we only have three members."
    stop music fadeout 2
    chloe "Me, another girl from my class, and Dylan. He's a foreign exchange student."
    show ep1 mon_bookstore_simon_fromrussia with d
    simon "From Russia, I presume?"
    show ep1 mon_bookstore_enters_dylan with d
    play music one_last_breath volume 0.2
    dy "Precisely." (what_bold=True)
    simon "(He snuck up behind me. That guy's got a very strong accent.)"
    show ep1 mon_bookstore_chloe_dylan with d
    chloe "Dylan! Speak of the devil!"
    show ep1 mon_bookstore_dylan_book with d
    dylan "Hello, Chloe. I see you're reading the book I suggested." (what_bold=True)
    chloe "Yep. You chose a good one!"
    show ep1 mon_bookstore_theyseat with d
    chloe "Let's all have a seat!"
    show ep1 mon_bookstore_sit_chloe_introduces_you with d
    chloe "By the way, this is [name]. I was just trying to convince him to join our club!"
    show ep1 mon_bookstore_sit_chloe_introduces_dylan with d
    chloe "[name], this is Dylan, the foreign exchange student I was telling you about."
    show ep1 mon_bookstore_sit_simonthink with d
    simon "(Oh, wow! This guy's good-looking and an exchange student. The girls must go crazy about him!)"
    simon "(Maybe we can be friends. Then some of his popularity might rub off on me!)"
    show ep1 mon_bookstore_sit_simon_talks_dylan with d
    simon "Hello! Nice to meet you!"
    show ep1 mon_bookstore_chloe_goeat with d
    chloe "Since Dylan's here, how about I grab us some coffee?"
    chloe "I'll be right back."
    show ep1 mon_bookstore_chloe_dylan_book with d
    chloe "Dylan can tell you more about our college and the book club while I'm gone!"
    show ep1 mon_bookstore_dylan_talks with d
    dylan "So..." (what_bold=True)
    play sound door_shop_bell volume 0.5
    dylan "Are you going to join the book club?" (what_bold=True)
    show ep1 mon_bookstore_dylan with d
    menu:
        "Sure"(True):
            simon "Sure. I mean, why not?"
            $ points_dylan += 1
            $ join_bookclub = True
            $ player_choice("join_bookclub:true")
        "Maybe":
            simon "I guess I could stop by... We'll see."
            $ player_choice("join_bookclub:false")
    show ep1 mon_bookstore_dylan_looksaround1 with d
    pause
    show ep1 mon_bookstore_dylan_looksaround2 with d
    pause
    stop music
    show ep1 mon_bookstore_realdylan_talks with None
    if chose('join_bookclub'):
        dylan "Dude! It's going to be awesome to have you!"
    else:
        dylan "Dude! Please join the club. Help a bro out!"
    show ep1 mon_bookstore_simondylan_surprise with None
    simon "(What the... fuck?!)"
    simon "(Where'd his accent go?!)"
    play music coffee volume 0.2
    show ep1 mon_bookstore_realdylan_hehe with d
    dylan "I just pretend to be a foreign guy to get the girls to notice me!"
    dylan "... And, oh boy, does it work!"
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "But things are getting a little out of hand..."
    show ep1 mon_bookstore_simondylan_what with d
    simon "Wait, so you're not from Russia?"
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "Naw, man! I'm from a small farming town!"
    show ep1 mon_bookstore_realdylan_hair with d
    dylan "I even dyed my hair to make me look more exotic."
    show ep1 mon_bookstore_realdylan_talks with d
    dylan "And, of course, there's the fucking accent!"
    dylan "But I mean, my name's Dylan, bro!"
    show ep1 mon_bookstore_realdylan_asks with d
    dylan "Does that sound like a Russian name to you?"
    show ep1 mon_bookstore_simondylan_dontknow with d
    simon "I'm... not really sure..."
    show ep1 mon_bookstore_realdylan_confused with d
    dylan "Me neither!"
    dylan "I don't know how these people don't figure out I'm not from Russia though!"
    show ep1 mon_bookstore_simondylan_loosescrew with d
    simon "(I think this guy's got a screw loose...)"
    show ep1 mon_bookstore_simondylan_what with d
    simon "But why do all this in the first place?"
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "You wouldn't understand..."
    dylan "You don't know what it's like, man..."
    show ep1 mon_bookstore_darkdylan_drama_sad with d
    dylan "Sure, the girls look at me, but looks don't cut it after a while."
    dylan "I don't even know how to carry on a conversation, bro."
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "All girls want to talk about is their emotions and shit."
    dylan "I'm not good at that."
    show ep1 mon_bookstore_darkdylan_drama_sad with d
    dylan "And also..."
    dylan "I'm about as interesting as drying paint."
    dylan "That's why I pretend to be Russian."
    dylan "... It's even why I joined the book club."
    show ep1 mon_bookstore_darkdylan_drama with d
    dylan "I was about to tell Chloe the truth..."
    dylan "... But then I saw you, and you seem like a guy with your fair share of secrets."
    show ep1 mon_bookstore_darkdylan_drama_bro with d
    dylan "So, now you know my secret, bro."
    dylan "Please, help a bro out!"
    show ep1 mon_bookstore_darkdylan_drama_silent with d
    simon "You seem like a guy with a lot of trauma..."
    show ep1 mon_bookstore_darkdylan_drama_bro with d
    dylan "Does that mean you'll help me out, bro?"
    menu:
        "Okay"(True):
            show ep1 mon_bookstore_realdylan_happy with d
            $ points_dylan += 1
            simon "All right. I'll see what I can do."
            dylan "Thanks, bro!"
            dylan "You're my hero!"
            show ep1 mon_bookstore_realdylan_talks with d
            dylan "I'll try to repay the favor whenever I can."
        "I'm not sure...":
            show ep1 mon_bookstore_realdylan_sad with d
            simon "I'm not sure. It sounds like you're taking a big risk."
            show ep1 mon_bookstore_realdylan_talks with d
            dylan "Bro, I can help you out too."
    dylan "If you want girls, I can get you girls."
    dylan "You'll be more popular if you're seen hanging out with the foreign guy."
    show ep1 mon_bookstore_realdylan_talks_sad with d
    dylan "I don't have any friends because I don't want anyone else to find out the truth."
    show ep1 mon_bookstore_realdylan_talks_happy with d
    dylan "But now, you know my secret!"
    dylan "So we can be friends!"
    show ep1 mon_bookstore_simondylan_deal with d
    simon "I better not regret this."
    stop music fadeout 2
    show ep1 mon_bookstore_realdylan_talks_happy with d
    play sound door_shop_bell volume 0.3
    dylan "You won't, bro! I promise!"
    play music horizon volume 0.25
    show ep1 mon_bookstore_chloe_isback with d
    chloe "I'm back!"
    show ep1 mon_bookstore_sit_dylan with d
    dylan "Hey. Welcome back, Chloe." (what_bold=True)
    simon "(There he goes with the accent again.)"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "What have you two been talking about?"
    show ep1 mon_bookstore_sit_dylan_nervous with d
    dylan "Oh... *Ahem.*"
    show ep1 mon_bookstore_sit_dylan_relief with d
    simon "Dylan here just convinced me to join the book club."
    show ep1 mon_bookstore_sit_dylan_happy with d
    dylan "Thanks, br — Uh..."
    show ep1 mon_bookstore_sit_dylan with d
    dylan "I mean... I appreciate it, friend." (what_bold=True)
    show ep1 mon_bookstore_sit_chloe_happy with d
    chloe "Yay! That's great!"
    chloe "Come join us after classes start."
    chloe "We meet at the library every Tuesday!"
    simon "Will do!"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "Oh, and if you happen to need more books..."
    show ep1 mon_bookstore_sit_chloe_whispers with d
    chloe "*Whispers.* Come to the library on campus, and I'll get them for you." (what_italic=True)
    simon "Oh, thanks!"
    show ep1 mon_bookstore_sit_chloe with d
    chloe "Well, I should get going."
    chloe "It was nice meeting you, [name]."
    show ep1 mon_bookstore_sit_chloe_leave_bookclub with d
    chloe "I hope to see you again at the book club."
    show ep1 mon_bookstore_simon_bye with d
    simon "All right. See you later, guys!"
    show ep1 mon_bookstore_sit_leaving_chloe with d
    stop music fadeout 2
    chloe "Bye!"
    show ep1 mon_bookstore_sit_leaving_dylan with d
    dylan "Thanks again, friend! This will be a real adventure!" (what_bold=True)
    play music fly_that_kite volume 0.7
    show ep1 mon_bookstore_sit_theyleft with d
    simon "I guess we'll see about that."
    $ went_bookstore = True
    jump ep1_05_mall_fr