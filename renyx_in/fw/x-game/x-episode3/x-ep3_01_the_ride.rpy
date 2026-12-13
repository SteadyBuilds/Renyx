label ep3_01_the_ride:
    $ validate_mods()
    play music late_at_night fadein 5 volume 0.2
    scene ep3 fri_storage_sue_onherway with long_fade
    hide ep2
    sue "She says she's on her way."
    show ep3 fri_storage_sue_sleepy with d
    sue "I'm so sleepy."
    sue "I can hardly wait to cuddle up in my nice, warm bed."
    show ep3 fri_storage_sue_goodbed with d
    sue "Even though you're pretty squishy where it counts, nothing beats my own bed."
    sue "Maybe one day you can drop by and —"
    show ep3 fri_storage_simon_accident with d
    simon "What happened the night your uncle got in that accident?"
    show ep3 fri_storage_sue_night with d
    sue "Night? How did you know it happened at night?"
    show ep3 fri_storage_simon_i with d
    simon "I —"
    play sound door_key volume 0.8
    show ep3 fri_storage_keys with d
    pause 1.9
    play sound door_opening volume 0.7
    show ep3 fri_storage_susan_enters with vpunch
    susan "Here I am!"
    show ep3 fri_storage_susan_enters2 with d
    sue "Auntie!"
    show ep3 fri_storage_sue_hug with d
    sue "I'm so glad you came back for us, auntie!"
    show ep3 fri_storage_sue_hug2 with d
    pause
    show ep3 fri_storage_sue_aunt with d
    sue "I mean, Aunt Susan."
    show ep3 fri_storage_susan_youok with d
    susan "Are you two okay?"
    susan "I was so distracted with work, I didn't even realize I left you back here."
    show ep3 fri_storage_sue_werefine with d
    sue "It's okay, auntie."
    sue "We're fine!"
    show ep3 fri_storage_simon_complaining with d
    simon "(She was complaining just a minute ago...)"
    show ep3 fri_storage_simon_doesntmatter with d
    simon "(But who cares?)"
    play sound door_opening volume 0.7
    show ep3 fri_storage_simon_onlything with d
    simon "(The only thing that matters now is...)"
    show ep3 fri_storage_susan_shallwe with d
    susan "Shall we, [name]?"
    show ep3 fri_storage_simon_allthatmatters with d
    simon "(... Susan.)"
    play sound car_interior_1 volume 0.2 loop
    show ep3 fri_car_susan_first with medium_fade
    susan "So who should I drop off first?"
    show ep3 fri_car_simon_sue with d
    simon "Sue."
    simon "My house is further away, so you should take Sue home first."
    show ep3 fri_car_susan_notexactly with d
    susan "It's not all that far... but, okay, Sue first."
    show ep3 fri_car_susan_gettoknow with d
    susan "So..."
    susan "I hope my absent-mindedness gave you two a chance to get better acquainted at least."
    show ep3 fri_car_simon_nothing with d
    simon "Yeah, it was really nothing."
    show ep3 fri_car_susan_heresue with fade
    pause    
    play sound car_engine_off volume 0.3
    show ep3 fri_car_sue_thanksauntie2 with d
    susan "We're here, Sue."
    play sound car_door_open volume 0.5
    show ep3 fri_car_sue_thanksauntie with fast_fade
    sue "Thank you, auntie."
    show ep3 fri_car_sue_useful with d
    sue "You were a great help, [name]."
    sue "Thanks."
    show ep3 fri_car_susan_front with d
    susan "Why don't you take the front seat, [name]?"
    play sound car_interior_1 loop volume 0.2
    stop music fadeout 5
    show ep3 fri_car_susan_closer with fade
    susan "Looks like you and Sue worked a few things out."
    susan "Is there something you wanted to talk about?"
    show ep3 fri_car_simon_youdo with d
    simon "I think there are a few things you need to open up about."
    show ep3 fri_car_susan_howso with d
    susan "What things?"
    show ep3 fri_car_simon_charlie with d
    play music the_old_house volume 0.15
    simon "Charlie!"
    show ep3 fri_car_susan_isee with d
    susan "I see..."
    stop sound fadeout 1.5
    show ep3 fri_car_susan_youremember with d
    susan "Then you remember."
    susan "Your mother said this might happen."
    show ep3 fri_car_simon_expected with d
    simon "(That's not the reaction I expected.)"
    show ep3 fri_car_susan_alright with d
    susan "All right. I promised your mother I'd look after you."
    show ep3 fri_car_susan_yourfather with d
    susan "I think telling you the truth is part of that."
    show ep3 fri_car_simon_finally with d
    simon "Finally."
    show ep3 fri_car_susan_yourfather with d
    susan "Your father..."
    show ep3 fri_office_architecture with white_fade
    susan "His architecture firm had their office in the mall near my store."
    show ep3 fri_office_advisor with d
    susan "I used to act as his fashion advisor."
    susan "That's how he met Charlie."
    show ep3 fri_office_along_well with d
    susan "They hit it off at once."
    susan "Soon, they started working on projects together."
    show ep3 fri_car_question with white_fade
    simon "What about Mr. Alderson?"
    simon "Did he work with them too?"
    show ep3 fri_office_lilyshusband with white_fade
    susan "Ah, yes, Lily's husband."
    show ep3 fri_office_worked_close with d
    susan "He worked very closely with your father."
    susan "But I don't know him very well."
    show ep3 fri_office_influence with d
    susan "All I know is that he seemed to have a great influence on your father."
    susan "Lily might be able to tell you more about that."
    simon "(I doubt Lily wants to open up about her husband.)"
    show ep3 fri_car_question with white_fade
    simon "Tell me about the accident. What happened?"
    show ep3 fri_car_susan_whatsthis with d
    susan "What is this about, [name]?"
    show ep3 fri_car_explains with d
    simon "Well, if Charlie worked with my dad, that explains how I might have met him."
    show ep3 fri_car_husband with d
    susan "You met my husband?"
    show ep3 fri_car_simon_sheknew with d
    simon "(Shit. I thought she knew!)"
    simon "(She should know.)"
    simon "(Unless our meeting was a secret...)"
    show ep3 fri_car_simon_remembered with d
    simon "I remembered something about him."
    show ep3 fri_car_susan_whatsthis with d
    susan "What did you remember?"
    menu:
        "Tell her the truth"(True):
            $ ep3_the_ride_tell_her_the_truth = True
            $ player_choice("ep3_the_ride_tell_her_the_truth:true")
            show ep3 fri_car_night_accident with d
            simon "I remember talking to him the night of the accident."
            show ep3 fri_car_simon_sayless with d
            simon "(I'd better stop with that though.)"
            show ep3 fri_car_susan_thatnight with d
            susan "That night..."
            susan "That was the night of your accident too, wasn't it?"
            show ep3 fri_car_susan_whatsthis with d
            susan "There's no way you could have known Charlie."
            susan "It's probably just your mind playing tricks on you."
        "Lie":
            $ ep3_the_ride_tell_her_the_truth = False
            $ player_choice("ep3_the_ride_tell_her_the_truth:false")
            show ep3 fri_car_simon_flash with d
            simon "I just caught this flash of him."
            simon "I didn't think much of it. He was just in this memory I recalled."
            show ep3 fri_car_susan_thatit with d
    susan "Is that it?"
    susan "Are you sure there was nothing else?"
    show ep3 fri_car_simon_sayless with d
    simon "(I think I've shared enough information.)"
    stop music fadeout 4
    play sound door_car volume 0.7
    show ep3 fri_car_simon_shouldgo with d
    simon "That was it."
    simon "And it's getting really late. I should go."
    play sound door_car2 volume 0.7
    show ep3 fri_car_susan_sure with d
    susan "Oh, right."
    susan "Let me know if you remember anything else."
    show ep3 fri_car_susan_night with d
    susan "Have a nice weekend, [name]."
    susan "See you Monday."
    play sound engine volume 0.5
    play music circularity volume 0.3 fadein 2 
    show ep3 fri_home_understand with fade
    simon "Damn. The more I find out, the less sense it all makes."
    show ep3 fri_home_huh with d
    simon "Huh?"
    simon "So many texts."
    show ep3 fri_home_next with d
    if choice_made('ep2_dictionarygirl'):
        chloe "Hey, [name]! Can we meet up on Sunday? I have some news for you. XOXO, Dictionary Girl." (what_italic=True)
    else:
        chloe "Hey, [name]! Can we meet up on Sunday? I have some news for you." (what_italic=True)
    simon "(Meeting up with Chloe couldn't hurt.)"
    simon "(Besides all this investigation stuff, she might be able to give me a few tips about college life.)"
    simon "(Next text.)"
    alyssa "Hey, [name]! How are you? I'm just texting to let you know Tyler's okay. I thought you might like to know." (what_italic=True)
    if choice_made('ep2_alyssa_kiss'):
        alyssa "P.S. I hope to see you again soon."
    simon "(Tyler's the guy who rolled his ankle at dance practice.)"
    simon "(Good to know he's okay.)"
    simon "(Alyssa's not involved in any of this stuff regarding my past.)"
    simon "(It would be great to spend time with her and get away from all this.)"
    show ep3 fri_home_dylan with d
    simon "(The last text is from Dylan.)"
    dylan "Bro! Where are you???" (what_italic=True)
    play sound dress volume 0.3 
    show ep3 fri_home_reply with d
    simon "I'll reply to you tomorrow, Dylan."
    show ep3 fri_home_tomorrow with d
    simon "I'm in no shape to deal with you right now."
    jump ep3_02_dylan_call