label ep3_26_decision:
    show ep3 sat_decision_002 with wiperight
    simon "(Susan's words are stuck in my mind...)"
    show ep3 sat_susankitchen2_006 as overlay:
        alpha 0
        ease 0.5 alpha 0.5
    susan "I don't know if the boy would ever forgive us if he found out what we did to his father." (what_italic=True)
    show ep3 sat_susankitchen2_006 as overlay:
        alpha 0.5
        ease 0.5 alpha 0
    show ep3 sat_decision_001 with d
    hide overlay with None
    simon "(And worst of all... they pointed out the biggest culprit in all of this...)"
    show ep3 sat_decision_003 with fast_white_fade
    simon "(Mr. Alderson. Lily's husband.)"
    show ep3 sat_decision_002 with fast_white_fade
    simon "(Lily knew everything. She could have told me.)"
    show ep3 sat_decision_004 with d
    simon "(No. She will tell me.)"
    show ep3 sat_decision_005 with d
    simon "(She has to.)"
    play sound wood_stairs_up volume 0.5
    show ep3 sat_decision_006 with long_fade
    chloe "[name]?"
    chloe "[name], the sun is up."
    chloe "Didn't you get any sleep?"
    show ep3 sat_decision_007 with d
    simon "I didn't even notice the time pass!"
    simon "I stayed here thinking about what I was going to do all night..."
    show ep3 sat_decision_008 with d
    chloe "And have you reached a conclusion?"
    show ep3 sat_decision_009 with d
    simon "Yes. I'm going to Lily's house right this second."
    show ep3 sat_decision_010 with d
    chloe "Right now? Are you sure?"
    show ep3 sat_decision_009 with d
    simon "I don't want to put this off one more day."
    simon "Classes start tomorrow, and I want a fresh start — without all this drama."
    simon "Today's the last day for me to fix this."
    play sound open_drawer volume 0.7
    show ep3 sat_decision_012 with fast_fade
    chloe "Well, if that's the case..."
    show ep3 sat_decision_013 with d
    chloe "I think you should take this."
    show ep3 sat_decision_014 with d
    chloe "I compiled all the information I've gathered about your father."
    chloe "There might be something useful in there that slipped past me."
    show ep3 sat_decision_015 with d
    simon "Thanks, Chloe."
    show ep3 sat_decision_016 with fade
    chloe "Good luck, [name]!"
    play sound door_opening volume 0.7
    show ep3 sat_decision_017 with d
    simon "Oh..."
    show ep3 sat_decision_018 with d
    simon "How can I even get home from here?"
    show ep3 sat_decision_019 with d
    chloe "Oh, you can take the bus right over there."
    show ep3 sat_decision_020 with d
    simon "Thanks, Chloe."
    stop music fadeout 6
    show ep3 sat_decision_021 with d
    chloe "And don't forget, stay focused!"
    jump ep3_27_dylanbus