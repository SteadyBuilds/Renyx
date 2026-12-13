label ep2_05_simon_lost:
    play music the_south fadein 3 volume 0.15
    show ep2 fri_game_lost_empty with fade
    simon "I'm so glad there's no one out here."
    julia "Where's the fun in that?!"
    show ep2 fri_game_lost_where with long_dissolve
    simon "Where was that vending machine again?"
    julia "Lucky for you, it's downstairs."
    show ep2 fri_game_lost_shit with fade
    simon "(Oh, shit!)"
    show ep2 fri_game_lost_safe with None
    simon "Let me know when the coast is clear."
    show ep2 fri_game_lost_gone with long_dissolve
    julia "Okay, the girl's gone."
    show ep2 fri_game_lost_have with fade
    simon "So, what do you want?"
    show ep2 fri_game_lost_wonder with d
    julia "Hmm... I wonder what I'll have..."
    show ep2 fri_game_lost_faster with d
    simon "Could you think any slower?"
    simon "We've got to be quick getting back!"
    show ep2 fri_game_lost_soda with d
    julia "All right! Just a soda then."
    show ep2 fri_game_lost_comeon with d
    simon "Come on, come on!"
    simon "Before Emily gets back!"
    play sound vending_machine volume 0.5
    show ep2 fri_game_lost_there with long_dissolve
    simon "Finally!"
    play sound photo volume 0.5
    show ep2 fri_game_lost_what with flash
    simon "What the...?"
    stop music fadeout 4
    show ep2 fri_game_lost_moment with d
    julia "I want to remember this moment."
    show ep2 fri_game_lost_deal with wiperight
    simon "That definitely wasn't part of our deal."
    play music swamp_shack fadein 3 volume 0.15
    show ep2 fri_game_lost_no with d
    $ ep2_lily_no_pants = True
    lily "[name]? Is that you?"
    show ep2 fri_game_lost_tense with d
    simon "(Oh, no. Oh, no. Oh, shit. Oh, no.)"
    show ep2 fri_game_lost_heylily with d
    simon "Hey, Lily."
    simon "What are you doing here?"
    show ep2 fri_game_lost_here with d
    lily "I own this building. I'm here to check on my tenants."
    lily "But, umm, why are you coming out into the halls like that?"
    show ep2 fri_game_lost_justsoda with d
    simon "I just..."
    simon "..."
    simon "I just ran out to grab a soda!"
    show ep2 fri_game_lost_simon_talks with d
    simon "Am I one of the tenants who needs checking in on?"
    show ep2 fri_game_lost_lily_talks with d
    lily "Why? Do you have a problem with your apartment?"
    show ep2 fri_game_lost_simon_talks with d
    simon "Nope, no problems."
    show ep2 fri_game_lost_lily_talks with d
    lily "Then, no, we have nothing we need to discuss."
    show ep2 fri_game_lost_dressed with wiperight
    lily "Oh, and please put on some clothes before leaving your apartment next time."
    lily "Neighbors might start complaining if this becomes a habit."
    show ep2 fri_game_lost_dontlike with d
    julia "Who was that woman?"
    show ep2 fri_game_lost_landlady with d
    simon "She's my landlady."
    show ep2 fri_game_lost_dontlike with d
    julia "I don't like her."
    stop music fadeout 7
    show ep2 fri_game_lost_letsgo with None
    julia "Anyway, let's head back! I want to play more!"
    show ep2 fri_game_lost_match with long_fade
    simon "You want to play another match?"
    show ep2 fri_game_lost_okay with d
    julia "Sure, but are you going to be okay after all that?"
    show ep2 fri_game_lost_sure with d
    simon "I'll be fine. Don't worry about me."
    show ep2 fri_game_lost_sithere with long_dissolve
    julia "Actually, I'm cool with the idea of hanging around and having a chat or watching a movie."
    show ep2 fri_game_lost_movie with long_dissolve
    simon "A movie sounds fun."
    show ep2 fri_game_lost_corset with long_dissolve
    julia "This outfit sucks to wear after a while."
    julia "Do you have anything else I could wear?"
    simon "I might have something."
    show ep2 fri_game_lost_huge with medium_fade:
        yalign 1.0
        ease 10.0 yalign 0.0
    julia "It looks huge on me!"
    julia "Yet surprisingly comfortable."
    jump ep2_05_ending
label ep2_05_simon_wins:
    show ep2 fri_game_wins_machine with fade
    simon "So, where's that vending machine exactly?"
    show ep2 fri_game_wins_downstairs with long_dissolve
    julia "It's right downstairs, thankfully."
    show ep2 fri_game_wins_someone with fade
    julia "There's someone down there."
    julia "Let's wait her out."
    show ep2 fri_game_wins_courage with fade
    simon "Where'd all that moxy you had before go?"
    show ep2 fri_game_wins_flasher with d
    julia "I don't want people thinking I'm an exhibitionist!"
    julia "Come on. She's gone."
    show ep2 fri_game_wins_way with d
    simon "Lead the way."
    stop music fadeout 4
    show ep2 fri_game_wins_worthit with d
    simon "(So worth it.)"
    show ep2 fri_game_wins_left with fade
    julia "What should I have...?"
    simon "(Nice.)"
    play music swamp_shack fadein 3 volume 0.15
    show ep2 fri_game_wins_lily with medium_fade
    $ ep2_lily_no_pants = False
    lily "[name], is that you?"
    simon "(Shit...)"
    show ep2 fri_game_wins_snack with d
    simon "Oh. Hi, Lily."
    simon "We just came down for a snack."
    show ep2 fri_game_wins_isee with d
    lily "I can see that."
    show ep2 fri_game_wins_business with d
    lily "Not that it's any of my business."
    show ep2 fri_game_wins_talk with d
    simon "Umm... Could we talk soon?"
    show ep2 fri_game_wins_apartment with d
    lily "If you have a problem with your apartment, you can text me."
    show ep2 fri_game_wins_nothing with d
    lily "If not, we have nothing that needs talking about."
    show ep2 fri_game_wins_who with medium_dissolve
    julia "Jeez. Who was that?"
    show ep2 fri_game_wins_who2 with d
    simon "She's my landlady."
    show ep2 fri_game_wins_dontlike with d
    julia "I don't like her."
    stop music fadeout 4
    show ep2 fri_game_wins_alright with long_dissolve
    julia "Is everything going to be all right with her?"
    show ep2 fri_game_wins_alright2 with d
    simon "Yeah. It'll be fine."
    show ep2 fri_game_wins_letsgo with None
    julia "Anyway, let's get going."
    julia "I want to keep playing!"
    show ep2 fri_game_wins_movie with medium_fade
    stop music fadeout 4
    julia "Actually, we could just watch a movie if you'd like."
    show ep2 fri_game_wins_good with d
    simon "A movie sounds like a great idea!"
    jump ep2_05_ending