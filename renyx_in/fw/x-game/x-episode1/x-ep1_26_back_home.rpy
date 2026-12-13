label ep1_26_back_home:
    show ep1 wed_suecar_simon_rideback with wipeleft
    play music iguana_americana volume 0.35
    simon "(The ride back sure is quiet.)"
    simon "(I should text Dylan the location of The Beach House.)"
    if chose('ep1_agree_help_sue'):
        simon "(If I'm going to help Sue, he might be able to lend a hand.)"
    else:
        simon "(Just because I didn't agree to help Sue, that doesn't mean I'm not curious about her aunt.)"
    show ep1 wed_suecar_befriends with d
    simon "(I think her and I could be friends.)"
    show ep1 wed_suecar_sue_mad with d
    sue "What are you smiling at, fucktard?"
    show ep1 wed_suecar_befriends with d
    simon "(Or maybe not.)"
    show ep1 wed_suecar_simon_go with wipeleft
    simon "Well, I'll just be going then."
    show ep1 wed_suecar_sue_hey with d
    sue "Hey."
    show ep1 wed_suecar_simon_whatnow with d
    simon "What now?"
    show ep1 wed_suecar_sue_thanks with d
    sue "Thanks."
    simon "Oh."
    show ep1 wed_suecar_simon_welcome with d
    simon "You're welcome."
    stop music fadeout 2
    simon "I guess."
    show ep1 mon_simonhome_afternoon with long_fade
    simon "Wow, it's already after noon."
    jump ep1_27_julia_call