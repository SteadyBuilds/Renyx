label ep1_12b_lily_bath:
    hide screen FR2_Mall
    scene ep1 mon_lilyhome_bathroom_big with long_fade
    simon "(Ye bathroom mere room se bhi bada hai!)"
    simon "(Main toh yahin reh sakta hu.)"
    play sound bathtub_filling volume 0.1 fadein 2 loop
    show ep1 mon_lilyhome_bathroom_shower with wipeup
    simon "(Par abhi ke liye, ek hot bath enjoy karta hu.)"
    show ep1 mon_lilyhome_bathroom_simonwonder with d
    simon "(Lily thodi akeli lagti hai...)"
    simon "(...Pata nahi kya woh kabhi thodi masti ke liye yahan aati hai...)"
    play music sexy_time volume 0.5 fadein 4
    show ep1 mon_lilyhome_bathroom_lily3 with long_fade
    simon "(Woh shayad mujhse poore 10 saal badi hogi...)"
    show ep1 mon_lilyhome_bathroom_lily4 with long_fade
    simon "(...Par uski khubsurat skin aaj bhi kitni chamakti aur jawaan lagti hai...)"
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_03_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_03_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_03 with long_fade
    simon "(...Kitni soft aur smooth...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_02_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_02_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_02 with long_fade
    simon "(...Woh pakka apni puri body par tarah-tarah ke skincare items lagati hogi...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_02_var1_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_02_var1_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_02_var1 with long_fade
    simon "(...Lily kitni gorgeous hai...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_01_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_01_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_01 with long_fade
    simon "(...Woh sach mein jaanti hai ki khud ka khayal kaise rakhte hain aur fit kaise rehte hain...)"
    pause
    $ allow_voicefx = False
    if is_voice_installed:
        play voicefx ep1_anim_lily_01_var1_voicefx fadein 0.5 fadeout 0.5
        play foley ep1_anim_lily_01_var1_foley fadein 0.5 fadeout 0.5
    show ep1 anim_lily_01_var1 with long_fade
    simon "(Chahe woh bahar se thodi cold ho, par main samajh sakta hu ki uska dil kitna warm hai...)"
    pause
    stop foley
    stop voicefx
    show ep1 mon_lilyhome_bathroom_lily7 with long_fade
    simon "(...Aur sabse badhakar...)"
    simon "(...Woh jaanti hai ki kaise...)"
    stop music
    stop sound
    show ep1 mon_lilyhome_lily_knockingdoor with None
    play sound knock_door_4_times
    lily "*Khat, khat.* [name], tumhara ho gaya kya andar?"
    show ep1 mon_lilyhome_lily_knockingdoor_listens with d
    simon "Haan! Bas aa raha hu! Shit! Matlab... Haan, bas 1-2 minute aur!"
    show ep1 mon_lilyhome_lily_knockingdoor_leaves with d
    lily "Zyada time mat lagana, theek hai?"
    $ renpy.end_replay()
    show ep1 mon_lilyhome_bathroom_end with fade
    simon "(Khair, mast bath tha.)"
    jump ep1_12c_lily_kitchen