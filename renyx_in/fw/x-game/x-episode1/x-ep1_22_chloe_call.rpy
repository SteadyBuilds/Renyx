label ep1_22_chloe_call:
    play sound phone_vibrating volume 0.4
    show ep1 wed_simonhome_phone_ringing with d
    phone "*Bzzzt.*"
    stop sound fadeout 0.5
    show ep1 wed_simonhome_phone_hello with d
    play music happy_before_we_get_old volume 0.25
    simon "Hello?"
    show ep1 wed_chloeroom_chloe_hey with d
    chloe "Hey, [name]!"
    chloe "Sorry for calling this early."
    show ep1 wed_chloeroom_chloe_question with d
    chloe "Did I wake you?"
    menu:
        "No, you didn't"(True):
            show ep1 wed_chloeroom_chloe_silent with d
            simon "Nope. Don't worry."
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "Oh, that's a relief!"
            $ points_chloe += 1
        "No, some other girl did":
            show ep1 wed_chloeroom_chloe_silent with d
            simon "You didn't."
            simon "But someone else did."
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "A roommate?"
            show ep1 wed_chloeroom_chloe_silent with d
            simon "No. Just this girl from work."
            show ep1 wed_chloeroom_chloe_sad_speaks with d
            chloe "Oh..."
            show ep1 wed_chloeroom_chloe_silent with d
            simon "It's not like that. I —"
            show ep1 wed_chloeroom_chloe_speaks with d
            chloe "No worries."
            $ ep1_chloe_sue = True
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "So, hey. I wanted to talk to you about something."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Yeah?"
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "I was just about to do some digging, but I thought we should talk about it first."
    chloe "You wanted me to find your father, right?"
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Yeah!"
    show ep1 wed_chloeroom_chloe_concerned_speaks with d
    chloe "From my calculations, he's been missing for about thirteen years..."
    chloe "I want to help, but I also want you to know that —"
    show ep1 wed_simonhome_phone_iknow with d
    simon "I know."
    simon "We don't have a great chance of finding him."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "I just want to know what happened."
    simon "But if you're not up to the task anymore, I understand."
    show ep1 wed_chloeroom_chloe_happy_speaks with d
    chloe "What? Of course I am."
    chloe "Don't worry about that. I'm on the case."
    chloe "I'll have more information for you soon."
    show ep1 wed_chloeroom_chloe_silent with d
    simon "Thanks, Chloe."
    stop music fadeout 3
    show ep1 wed_chloeroom_chloe_speaks with d
    chloe "Talk to you later, [name]."
    jump ep1_23_roadtrip_sue