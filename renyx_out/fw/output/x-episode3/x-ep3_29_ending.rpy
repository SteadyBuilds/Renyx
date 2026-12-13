label ep3_29_ending:
    show ep3 sun_ending_001 with fade
    simon "(Finally. Show time hai.)"
    play music taurus volume 0.3 fadein 3
    show ep3 sun_ending_002 with fade
    play sound hit_reverb_dark_4 volume 0.33
    simon "(Hmm... Kitna ajeeb hai... Gate normalmente aise khula nahi rehta.)"
    show ep3 sun_ending_003 with fade
    simon "(Actually ye achha hi hua. Main intercom ko chhod kar seedha door pe chalta hu...)"
    show ep3 sun_ending_004 with fade
    simon "(Isse use pata nahi chalega ki kya hone wala hai.)"
    play sound hit_reverb_dark_4 volume 0.66
    show ep3 sun_ending_005 with fade
    simon "(Waqt aa gaya hai.)"
    play sound knock_knock volume 0.7
    show ep3 sun_ending_006 with d
    simon "Lily?"
    show ep3 sun_ending_007 with fade
    play sound hit_reverb_dark_4 volume 0.7
    lily "Bas aa rahi hu!" (what_italic=True)
    simon "(Sahi hai. Use pata bhi nahi chala ki main tha.)"
    show ep3 sun_ending_009 with d
    simon "(Ye toh socha tha usse bhi zyada achha chal raha hai.)"
    play sound steps_wood volume 0.7
    lily "Bas ek second!" (what_italic=True)
    show ep3 sun_ending_008 with d
    simon "(Abhi mauka hai!)"
    stop music
    play sound door volume 0.7
    show ep3 sun_ending_010 with hpunch
    play sound_2 heartbeat_slow loop volume 0.3
    simon "Aah!"
    show ep3 sun_ending_011 with fade
    simon "(Ye nahi ho sakta...)"
    show black as ep3 with fade
    pause 0.9
    play sound horror_hit_dark volume 0.5
    show ep3 sun_ending_012 with Dissolve(0.3)
    mr_alderson "Haan? Main kuch madad kar sakta hu?"
    show ep3 sun_ending_013 with Dissolve(0.5)
    pause 1.5
    jump ep3_30_finale