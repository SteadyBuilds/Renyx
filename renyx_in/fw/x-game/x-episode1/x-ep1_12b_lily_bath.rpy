label ep1_12b_lily_bath:
    hide screen FR2_Mall
    scene ep1 mon_lilyhome_bathroom_big with long_fade
    simon "(This bathroom is bigger than my studio!)"
    simon "(I could live in here.)"
    play sound bathtub_filling volume 0.1 fadein 2 loop
    show ep1 mon_lilyhome_bathroom_shower with wipeup
    simon "(But for now, I guess I'll just enjoy a hot bath.)"
    show ep1 mon_lilyhome_bathroom_simonwonder with d
    simon "(Lily seems lonely...)"
    simon "(... I wonder if she sometimes comes in here for a little fun...)"
    play music sexy_time volume 0.5 fadein 4
    show ep1 mon_lilyhome_bathroom_lily3 with long_fade
    simon "(She could be a full ten years older than me...)"
    show ep1 mon_lilyhome_bathroom_lily4 with long_fade
    simon "(... But her beautiful skin still glows with youthful radiance...)"
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_03_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_03_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_03 with long_fade
    simon "(... So soft and supple...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_02_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_02_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_02 with long_fade
    simon "(... She probably rubs a whole line of beauty products all over her body...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_02_var1_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_02_var1_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_02_var1 with long_fade
    simon "(... Lily is so gorgeous...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_01_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_01_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_01 with long_fade
    simon "(... She really knows how to take care of herself and stay in shape...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_01_var1_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_01_var1_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_01_var1 with long_fade
    simon "(She might be a little cold at times, but I can tell she has a warm soul...)"
    pause
    stop foley
    stop voicefx
    show ep1 mon_lilyhome_bathroom_lily7 with long_fade
    simon "(... And most of all...)"
    simon "(...She knows how to...)"
    stop music
    stop sound
    show ep1 mon_lilyhome_lily_knockingdoor with None
    play sound knock_door_4_times
    lily "*Knock, knock.* [name], are you almost done in there?"
    show ep1 mon_lilyhome_lily_knockingdoor_listens with d
    simon "Yes! I'm coming! Shit! I mean... Yeah, I'll just be another minute or two!"
    show ep1 mon_lilyhome_lily_knockingdoor_leaves with d
    lily "Don't take too long, all right?"
    $ renpy.end_replay()
    show ep1 mon_lilyhome_bathroom_end with fade
    simon "(Well, that was a nice bath.)"
    jump ep1_12c_lily_kitchen