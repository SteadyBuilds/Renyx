label ep1_25_sue_beach:
    if not renpy.emscripten:
        $ renpy.block_rollback()
    hide screen ep1_fr_bh_multi_suitcaseroom
    hide screen cellphone
    scene ep1 wed_beach_simon_heavycase with d
    simon "(This is one heavy ass suitcase...)"
    simon "(I should bring it to Sue.)"
    show ep1 wed_beach_sue_beach with wipeleft
    play music cowboy_junkies volume 0.35
    simon "No fucking way."
    show ep1 wed_beach_sue_close with d
    menu:
        "Check her out a little"(True):
            show ep1 wed_beach_sue_beach_check with d
            pause
        "Compliment her":
            simon "Looking good, Sue."
        "Don't do anything":
            pass
    show ep1 wed_beach_sue_view with d
    sue "Enjoying the view?"
    show ep1 wed_beach_simon_shethere with d
    simon "You didn't tell me your aunt was going to be in there!"
    show ep1 wed_beach_sue_what with d
    sue "What?"
    sue "Did she catch you?!"
    show ep1 wed_beach_simon_youdknow with d
    simon "You would know the answer to that if you were actually keeping an eye out."
    show ep1 wed_beach_sue_intown with d
    sue "I thought she was at her place in town."
    show ep1 wed_beach_sue_gotcase with d
    sue "At least you got the suitcase."
    simon "Yeah. No thanks to you."
    simon "And no, she didn't see me."
    show ep1 wed_beach_sue_badass with d
    sue "Really?"
    sue "That's kind of badass."
    show ep1 wed_beach_sue_findout with d
    sue "So, what did you find out?"
    show ep1 wed_beach_simon_sue_nothing with d
    simon "Nothing. She's completely clean."
    simon "I mean... maybe too clean."
    simon "There was a picture frame with no picture in it though."
    stop music fadeout 4
    show ep1 wed_beach_simon_hiding with d
    simon "It does seem... like she's hiding something..."
    show ep1 wed_beach_sue_getit with d
    sue "Now you're feeling me."
    simon "Anyway, what now?"
    show ep1 wed_beach_sue_leave with d
    sue "Now we'll get you home."
    sue "But this is far from over."
    show ep1 wed_beach_sue_eyeonher with d
    sue "Will you keep an eye on her for me?"
    menu:
        "Fine, I'll keep an eye on her"(True):
            simon "Sure."
            $ ep1_agree_help_sue = True
            $ player_choice("ep1_agree_help_sue:true")
            sue "Good."
        "No, I won't":
            $ player_choice("ep1_agree_help_sue:false")
            simon "I don't think so, Sue. Sounds risky."
            sue "Don't be a pussy."
            sue "I'll give you some time to think it over."
        "Maybe":
            $ player_choice("ep1_agree_help_sue:false")
            simon "Let me think about it, okay?"
            sue "Fine. But don't take too long."
    jump ep1_26_back_home