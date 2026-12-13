label ep4_04_julialunch:
    play music ido_mainman fadein 4.0 volume 0.45
    show ep4 julialunch_001 with wipeleft
    simon "(Oh, she's already here.)"
    show ep4 julialunch_002 with d
    simon "Hi, Julia."
    if choice_made('ep2_julia_kiss'):
        show ep4 julialunch_003 with d
        julia "Twinkle Toes!!"
        show ep4 julialunch_004 with d
        simon "(Oh...)"
        menu:
            "Kiss Julia"(True):
                $ ep4_julialunch_kiss_julia = True
                $ player_choice("ep4_julialunch_kiss_julia:true")
                $ points_julia += 1
                show ep4 julialunch_005 with d
                pause
                show ep4 julialunch_006 with d
                julia "Oh..."
                show ep4 julialunch_007 with d
                julia "Hello, hello."
            "Hug Julia":
                $ ep4_julialunch_hug_julia = True
                $ player_choice("ep4_julialunch_hug_julia:true")
                show ep4 julialunch_008 with d
                julia "Oh..."
                show ep4 julialunch_009 with d
                julia "Well, hello there."
    else:
        show ep4 julialunch_010 with d
        julia "Hi, [name]!"
    julia "Your call caught me by surprise."
    show ep4 julialunch_012 with d
    julia "But I do have to say, this place is one hell of an improvement over that smelly old arcade!"
    show ep4 julialunch_013 with d
    simon "You got that right!"
    show ep4 julialunch_014 with d
    simon "Guess I still owe you for that day."
    show ep4 julialunch_015 with d
    julia "Umm... You're acting weird."
    show ep4 julialunch_016 with d
    julia "What's going on?"
    show ep4 julialunch_017 with d
    simon "I'll tell you everything once we're inside."
    play sound door_open3 volume 0.5
    play sound_2 restaurant_ambience1 fadein 2 volume 0.1
    show ep4 julialunch_018 with fade
    simon "(Of course, I couldn't tell her \"everything.\")"
    show ep4 julialunch_019 with d
    simon "(I only told her the parts she needed to understand my situation.)"
    stop sound fadeout 3.0
    show ep4 julialunch_020 with d
    simon "(In the end, lunch was a lot more fun than I expected.)"
    play sound plate_set_down_3 volume 0.3
    show ep4 julialunch_021 with d
    julia "So, if I've got this straight, you're basically homeless now, huh?"
    julia "Or is this your idea of a new pickup line...?"
    show ep4 julialunch_022 with d
    julia "Like: Hey, pretty little thing, I'm homeless, so could I share your bed?"
    show ep4 julialunch_023 with d
    simon "That's not quite how I'd word it..."
    simon "... But, yeah, I'm basically homeless now."
    show ep4 julialunch_024 with d
    simon "Don't worry though. This isn't my attempt at a cheap pickup line."
    simon "And I'll be fine."
    show ep4 julialunch_025 with d
    simon "What I'm most concerned about is what'll become of you after scarfing down all that dessert."
    show ep4 julialunch_026 with d
    julia "I don't have to worry myself with calories."
    julia "It all goes to my big genius brain."
    show ep4 julialunch_027 with d
    simon "Ah, so you're a genius now, are you?"
    simon "That's fresh."
    show ep4 julialunch_028 with d
    julia "Of course I am!"
    julia "Just to give an example of my genius, I knew that Lily woman was going to be a pain in the ass."
    show ep4 julialunch_029 with d
    if chose("ep4_lunch2_i_fucked_your_wife"):
        julia "But kicking you out when you did nothing wrong..."
        julia "That's low."
        show ep4 julialunch_030 with d
        simon "(Well, I did tell her husband I fucked his wife.)"
    else:
        julia "But her husband is even more of a pain."
        julia "I bet he's just insecure about the fact she had a good-looking college guy living in her building."
        show ep4 julialunch_030 with d
        simon "(That, and me almost getting into a fist fight with her husband.)"
    show ep4 julialunch_031 with d
    simon "(Not to mention the fact that I was spying on Lily.)"
    simon "(And that we had sex.)"
    simon "(But you don't need to know all that, Julia.)"
    show ep4 julialunch_032 with d
    julia "Furthermore..."
    simon "Huh?"
    show ep4 julialunch_033 with d
    julia "... That's not the only proof I've got of my genius."
    show ep4 julialunch_034 with d
    simon "Oh yeah? What else you got?"
    play sound fork_scrapeplate_3 volume 0.3
    show ep4 julialunch_035 with d
    julia "Remember when I told you I was on the college's waiting list?"
    show ep4 julialunch_036 with d
    simon "Yeah, I remember something like that."
    show ep4 julialunch_035 with d
    julia "Well, the thing is, I figured all that out, and now I'm in."
    show ep4 julialunch_037 with d
    simon "Wow, Julia. That's awesome!"
    show ep4 julialunch_038 with d
    julia "And that's not all."
    show ep4 julialunch_039 with d
    julia "Guess which college I'm going to?"
    show ep4 julialunch_040 with d
    simon "No way. Really?!"
    show ep4 julialunch_041 with d
    julia "YEP!"
    show ep4 julialunch_042 with d
    julia "So I guess you'll just have to see me again tomorrow."
    show ep4 julialunch_043 with d
    simon "Umm... Tomorrow...?"
    show ep4 julialunch_044 with d
    julia "Yeah. You're coming tomorrow, right?"
    julia "To the first day of class?"
    show ep4 julialunch_045 with d
    julia "Wait... You're coming, right?"
    show ep4 julialunch_046 with d
    simon "Honestly, I'm not really sure..."
    show ep4 julialunch_047 with d
    simon "I don't even have a place to stay."
    simon "Does it still make sense for me to go to class?"
    simon "Wouldn't it be better to take care of everything else first?"
    play sound wood_hit volume 0.5 
    show ep4 julialunch_048 with vpunch
    julia "Listen here, [name]!"
    show ep4 julialunch_049 with d
    julia "Do you know how many people would kill to be in your shoes?"
    julia "Being able to get an education?"
    show ep4 julialunch_050 with d
    julia "You've also got a job, so you'll land on your feet."
    show ep4 julialunch_051 with d
    julia "And what's more..."
    if choice_made('ep1_win_arcade'):
        julia "You're the best Dance Dance Supreme player in the whole wide world!"
        julia "Even better than me, I must admit."
        show ep4 julialunch_052 with d
        julia "Have you ever thought about going pro?"
    else:
        julia "You're not too shabby at Dance Dance Supreme, I must admit."
        show ep4 julialunch_053 with d
        julia "But of course, you're no match for the great Julia!"
    $ debug_other_path()
    show ep4 julialunch_054 with d
    julia "Anyway. Do what you gotta do and get ready to see me on campus tomorrow."
    show ep4 julialunch_055 with d
    julia "And you'd better be excited about it."
    julia "You deserve this."
    show ep4 julialunch_056 with d
    simon "Wow..."
    show ep4 julialunch_057 with d
    simon "(I think she's right.)"
    show ep4 julialunch_058 with d
    simon "(With all of Julia's yelling, I thought we were going to get kicked out.)"
    show ep4 julialunch_059 with d
    simon "(Thankfully, they didn't really seem to care.)"
    show ep4 julialunch_060 with d
    simon "(I've already been kicked to the curb once today. Once more wouldn't hurt.)"
    play sound bottlewine_set_down volume 0.5
    stop sound_2 fadeout 3
    show ep4 julialunch_061 with d
    simon "(It's time to start thinking about what really matters.)"
    stop music fadeout 4
    show ep4 julialunch_062 with fade
    simon "(Time to head home — while I still have one.)"
    jump ep4_05_emilyvisit