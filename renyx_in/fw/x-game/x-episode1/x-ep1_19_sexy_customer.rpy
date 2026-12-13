label ep1_19_sexy_customer:
    show ep1 tue_delivery_mae_cake with long_fade
    play sound prepare_cake volume 0.5
    pause
    show ep1 tue_delivery_mae_bake with d
    stop sound fadeout 1
    play sound kitchen_oven volume 0.5
    pause
    show ep1 tue_delivery_simon_hello with fade
    stop sound fadeout 1
    play sound door_bell volume 0.4
    simon "Hello! Delivery from Susan's Clothing Store for a Miss Mae!"
    play sound opening_door_1
    show ep1 tue_delivery_mae_opendoor with wiperight
    play music strange_behaviour volume 0.25
    customer "Oh, it's here. Thank you!"
    show ep1 tue_delivery_mae_analyzing with d
    customer "(Wow! This delivery boy's much more handsome than her previous one...)"
    show ep1 tue_delivery_mae_opendoor with d
    customer "Honey, that's a bit too heavy for me. Could you bring it inside?"
    show ep1 tue_delivery_mae_thisway with d
    customer "Come on in! Right this way."
    simon "Okay."
    show ep1 tue_delivery_simon_boxdown with fade
    simon "That's a load off! That package was pretty heavy."
    show ep1 tue_delivery_mae_thankyou with d
    customer "Thank you so much."
    show ep1 tue_delivery_mae_tense_shoulders with d
    customer "Honey, your shoulders are so tense!"
    customer "You're going to be in a lot of pain tomorrow if you don't relieve some of that tension."
    show ep1 tue_delivery_mae_masseuse with d
    customer "And you're just in luck! I'm a professional masseuse, so I know just what you need."
    show ep1 tue_delivery_mae_sithere with d
    customer "Just have a seat for one minute. You can leave whenever if you don't enjoy the massage."
    simon "I've got some time to spare today, so I don't see a problem giving it a try."
    show ep1 tue_delivery_simon_noproblem with wipeup
    customer "There! I found a muscle knot already."
    simon "(Wow... She's fantastic. And her hands are so soft...)"
    show ep1 tue_delivery_simon_shoulder_thinks with d
    customer "(He has such strong, firm shoulders...)"
    show ep1 tue_delivery_mae_shoulder_talks with d
    customer "Is that to your liking? Ah, I didn't get your name."
    show ep1 tue_delivery_simon_shoulder_talks with d
    simon "I'm [name], and it's great! I feel so much better already, ma'am!"
    show ep1 tue_delivery_mae_biceps_talks with d
    customer "Call me Mae, all right?"
    customer "You need to fully stretch out your arms after lugging around that heavy box."
    show ep1 tue_delivery_simon_biceps_yeah with d
    simon "Yeah... It sure feels like it..."
    customer "Take off your shirt. I'll rub down your arms."
    show ep1 tue_delivery_mae_shirt_off with d
    simon "Okay. I can't turn down a free massage from a professional, can I?"
    show ep1 tue_delivery_simon_feeling with d
    simon "(That feeling... Are those her...?)"
    show ep1 tue_delivery_simon_feeling_tits with d
    simon "(Nice...)"
    show ep1 tue_delivery_mae_takecare with d
    customer "A handsome young boy like you needs to take care of himself, or he'll end up getting hurt..."
    show ep1 tue_delivery_simon_mae_gentle with d
    simon "(What a wonderful feeling... She's so gentle...)"
    show ep1 tue_delivery_mae_takecare with d
    customer "Are you a student at Minerva Bay College?"
    show ep1 tue_delivery_simon_mae_breasts with d
    simon "(Is she doing that on purpose?)"
    simon "(Her tits are so soft...)"
    show ep1 tue_delivery_simon_mae_breasts2 with d
    simon "I am! I just got here, and classes start next week."
    show ep1 tue_delivery_mae_liedown with d
    customer "That's wonderful!"
    customer "[name], I'd like you to lie down so I can give you a special scalp massage to stimulate blood flow to the brain..."
    customer "... But I'll need you to take off your pants so I can keep my massage table clean."
    customer "Also, those heavy jeans are probably absolutely stifling."
    simon "(I think I know where this is going...)"
    menu:
        "Take the jeans off"(True):
            $ player_choice('ep1_mae_sex:true')
            stop music fadeout 2
            simon "(... And I'm all in.)"
            simon "All right then."
            play sound taking_pants_off volume 0.6
            show ep1 tue_delivery_simon_pantsoff with medium_wipedown
            play music la_nuit_est_longue_instrumental volume 0.25
            simon "My legs could use a breather..."
            stop sound fadeout 1
        "Don't take them off" if not _in_replay:
            $ player_choice('ep1_mae_sex:false')
            stop music fadeout 4
            show ep1 tue_delivery_simon_shouldgo with d
            simon "Sorry, but I think I should go."
            simon "Thank you for the massage though."
            show ep1 tue_delivery_simon_go with d
            simon "My work here is done!"
            jump ep1_20_alyssa_streets
    show ep1 tue_delivery_simon_mae_headmassage with wipeup
    customer "This massage will help relax your mind so you can study better."
    show ep1 tue_delivery_simon_mae_nipple_pov with d
    simon "(Damn... I can see one of her nipples...)"
    show ep1 tue_delivery_simon_mae_nipple with d
    customer "(Wow... Check the other package he's carrying in his underwear... He must be huge...)"
    show ep1 tue_delivery_simon_mae_headmassage with d
    customer "You know what? You deserve one of my most special massages..."
    simon "And what are those like?"
    show ep1 tue_delivery_mae_explains with d
    customer "Very simple... I'm going to relieve all the tension in your pulmonary chakra. You're going to breathe a whole lot easier."
    customer "But since you're such a strong boy, I'm going to need to use all my weight."
    simon "Does that mean that...?"
    show ep1 tue_delivery_mae_over with d
    simon "!!!"
    customer "Stay still, okay?"
    customer "If you move, this massage may not have the desired effect."
    customer "Let me work my magic."
    show ep1 tue_delivery_mae_rubbing with d
    simon "(Wow... She's dry humping me... What a wonderful feeling...)"
    simon "(She knows what she wants, and she has no problem taking it...)"
    show ep1 tue_delivery_mae_moans with d
    customer "*Moans softly.*"
    customer "I can feel is... Your chakra is so blocked up... It's just asking for release..."
    simon "(Hmmmm... I'm feeling something wet down there...)"
    show ep1 tue_delivery_mae_wet with d
    simon "(Is she...?)"
    customer "*Breathes heavily.*"
    show ep1 tue_delivery_mae_nopanties with d
    simon "(Mmm... She's not wearing any panties...)"
    show ep1 tue_delivery_mae_gettinghot with d
    customer "It's getting so hot in here."
    show ep1 tue_delivery_mae_takeoff with d
    customer "I'd better take this off."
    show ep1 tue_delivery_mae_woman with d
    customer "Could you check my heart rate?"
    simon "(I love her attitude...)"
    show ep1 tue_delivery_simon_wonderful with d
    simon "Your heart rate seems perfect."
    show ep1 tue_delivery_mae_hug with d
    customer "Let me hold you, [name]!"
    show ep1 tue_delivery_simon_control with d
    simon "(She's really taking control of the situation...)"
    simon "*Muffled* Hmmph..."
    show ep1 tue_delivery_mae_closeeyes with d
    customer "Close your eyes, [name]..."
    stop music fadeout 4
    simon "Okay."
    scene black with d
    customer "Are they closed?"
    simon "Yes..."
    customer "Keep them closed..."
    play sound underwear_off volume 0.2
    simon "(She's taking off my underwear...)"
    customer "Wow..."
    customer "I've never seen one this big!"
    play music the_release volume 0.25
    show ep1 tue_delivery_simon_tip with d
    customer "It's time for you to pay me back for the massage, [name]. From the inside..."
    customer "(Will it fit?)"
    show ep1 tue_delivery_simon_omg with d
    simon "Oh my god..."
    simon "You're so tight."
    show ep1 tue_delivery_mae_bigger with d
    customer "WOW!! IT FEELS SO MUCH BIGGER WHEN YOU'RE INSIDE ME!"
    show ep1 tue_delivery_mae_howisit with d
    customer "How does it feel for you, [name]?"
    simon "It feels so fucking good."
    show ep1 tue_delivery_mae_faster with d
    customer "Mmmm..."
    simon "(She's picking up the pace...)"
    show ep1 tue_delivery_mae_faster_even with d
    customer "Yes..."
    simon "That's great..."
    show ep1 tue_delivery_mae_having_fun with d
    customer "It's been so long since I've had someone to have fun with."
    show ep1 tue_delivery_mae_hands with d
    simon "(She's going too fast...)"
    simon "Is everything okay?"
    simon "(She's so tight. It feels like she's going to crush my dick.)"
    show ep1 tue_delivery_mae_imgonna with d
    customer "[name]..."
    customer "I'm gonna..."
    show ep1 tue_delivery_mae_cum with vpunch
    customer "CUM!!"
    show ep1 tue_delivery_mae_phew with d
    customer "That's it... *Phew.*"
    customer "Haha... Wow..."
    simon "How was it?"
    show ep1 tue_delivery_mae_allineeded with d
    customer "It was exactly what I needed."
    customer "I'm impressed. That's not how I expected that to go..."
    show ep1 tue_delivery_simon_meneither with d
    simon "Me neither..."
    show ep1 tue_delivery_mae_smell with d
    customer "What's that smell?"
    stop music
    show ep1 tue_delivery_mae_mycake_smoke with None
    play sound beeps_fire_alarm volume 0.4
    customer "MY CAKE!!!"
    show ep1 tue_delivery_mae_mycake with None
    simon "Shit..."
    stop sound fadeout 2
    customer "I'm sorry, but you have to go now, delivery boy."
    show ep1 tue_delivery_mae_havetogo with d
    customer "I'll walk you to the door."
    simon "All right."
    show ep1 tue_delivery_mae_door with d
    customer "I appreciate the service."
    $ renpy.end_replay()
    show ep1 tue_delivery_old_rest with None
    old_customer "After all that, my lower back is going to be out of commission for a few days."
    show ep1 tue_delivery_simon_wait with d
    simon "(Wait, what?! She looked decades younger before!)"
    simon "(Was I daydreaming?)"
    show ep1 tue_delivery_old_thanks with d
    old_customer "You're the best delivery I ever received from Susan's store."
    show ep1 tue_delivery_simon_go with d
    simon "Whatever. My work here is done."
    jump ep1_20_alyssa_streets