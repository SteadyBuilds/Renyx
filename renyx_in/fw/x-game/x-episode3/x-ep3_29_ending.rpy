label ep3_29_ending:
    show ep3 sun_ending_001 with fade
    simon "(Finally. It's show time.)"
    play music taurus volume 0.3 fadein 3
    show ep3 sun_ending_002 with fade
    play sound hit_reverb_dark_4 volume 0.33
    simon "(Hmm... How strange... The gate's not normally wide open.)"
    show ep3 sun_ending_003 with fade
    simon "(Actually that might be a good thing. I'll skip the intercom and head straight for the door...)"
    show ep3 sun_ending_004 with fade
    simon "(That way, she won't know what's coming.)"
    play sound hit_reverb_dark_4 volume 0.66
    show ep3 sun_ending_005 with fade
    simon "(The time has come.)"
    play sound knock_knock volume 0.7
    show ep3 sun_ending_006 with d
    simon "Lily?"
    show ep3 sun_ending_007 with fade
    play sound hit_reverb_dark_4 volume 0.7
    lily "Coming!" (what_italic=True)
    simon "(Excellent. She didn't even recognize it was me.)"
    show ep3 sun_ending_009 with d
    simon "(This is going to go better than I imagined it might.)"
    play sound steps_wood volume 0.7
    lily "Just a second!" (what_italic=True)
    show ep3 sun_ending_008 with d
    simon "(Now's my chance!)"
    stop music
    play sound door volume 0.7
    show ep3 sun_ending_010 with hpunch
    play sound_2 heartbeat_slow loop volume 0.3
    simon "Ack!"
    show ep3 sun_ending_011 with fade
    simon "(It can't be...)"
    show black as ep3 with fade
    pause 0.9
    play sound horror_hit_dark volume 0.5
    show ep3 sun_ending_012 with Dissolve(0.3)
    mr_alderson "Yes? Can I help you?"
    show ep3 sun_ending_013 with Dissolve(0.5)
    pause 1.5
    jump ep3_30_finale