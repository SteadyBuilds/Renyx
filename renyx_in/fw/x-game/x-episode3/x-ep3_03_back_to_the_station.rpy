define episode_3_name = _("Episode 3 - Spy Novels")
label ep3_03_back_to_the_station:
    show ep3 sun_stationout_mess with wipeleft
    simon "What kind of mess did you get yourself into this time, Dylan?"
    show ep3 sun_stationout_thatguy with d
    simon "(Oh, it's that guy from the other night.)"
    simon "Excuse me."
    simon "Do you know if my friend is here?"
    show ep3 sun_stationout_badsign with d
    simon "(That's not a good sign...)"
    play sound door volume 0.6
    show ep3 sun_stationout_mood with medium_dissolve
    stop music fadeout 7
    simon "Not in a talkative mood today, are we, Alfredo?"
    simon "That's fine."
    show ep3 sun_station_simon_hello with fast_fade
    simon "Um... Hello?"
    simon "Hmm... This is pretty weird."
    simon "(I wonder if Dylan's actually here...)"
    play music on_the_way volume 0.15
    show ep3 sun_station_simon_whatthe with d
    simon "What the...?"
    show ep3 sun_station_dylan_brobail with d
    dylan "Bro!"
    dylan "I knew I could count on you!"
    dylan "Post my bail, and let's get the hell out of here."
    show ep3 sun_station_simon_howitworks with d
    simon "Hold on."
    simon "How does this work?"
    simon "I mean, this isn't an actual police station!"
    simon "You could just walk away if you wanted to."
    show ep3 sun_station_angela_questioning with d
    angela "He's questioning The Station's authority, Devilla!"
    show ep3 sun_station_dylan_howitis with d
    dylan "You can see how this is going, right?"
    dylan "I can't leave."
    dylan "And it's all kind of your fault..."
    show ep3 sun_station_simon_confused with d
    simon "How is this my fault?"
    simon "I didn't do anything."
    simon "We just came here, had a few drinks, and had some fun. Then I left."
    show ep3 sun_station_dylan_wenthome with d
    dylan "And how do you think you got home?"
    show ep3 sun_station_simon_acab with d
    simon "I don't know. I must have taken a taxi or something."
    simon "I don't really remember."
    show ep3 sun_station_dylan_feelingcold with d
    dylan "Don't you remember feeling cold that night?"
    show ep3 sun_station_simon_thinking with d
    simon "No, I remember it being hot, and then..."
    show ep3 sun_station_simon_nowait with medium_dissolve
    simon "... No, wait..."
    simon "Yeah, I did feel cold!"
    simon "You said you'd let me wear your coat."
    show ep3 sun_station_dylan_feelingcold with d
    dylan "And do you remember what you said after that?"
    show ep3 sun_station_simon_thinking with d
    simon "I think I said something about Russians not feeling cold..."
    show ep3 sun_station_devilla_audacity with vpunch
    devilla "YOU HAVE THE AUDACITY TO SPEAK OF THE MOTHERLAND AGAIN?!" (what_bold=True)
    show ep3 sun_station_devilla_audacity1 with d
    simon "The what?"
    show ep3 sun_station_simon_whatnow with d
    angela "The nerve of this prick!"
    show ep3 sun_station_devilla_littlefriend with medium_dissolve
    devilla "I found out that your little friend here was pretending to be one of my countrymen." (what_bold=True)
    show ep3 sun_station_simon_actuallyrussian with d
    simon "(Oh, so she's actually Russian!)"
    simon "(Dylan's accent sounds especially bad after hearing the real thing.)"
    simon "(I honestly don't know how he managed to fool so many people.)"
    show ep3 sun_station_simon_igetit with d
    simon "I think I understand what happened now."
    simon "I might have let it slip that Dylan pretends to be Russian, and now you're offended."
    menu:
        "Defend Dylan"(True):
            $ ep3_station_defend_dylan = True
            $ player_choice("ep3_station_defend_dylan:true")
            $ points_dylan += 1
            show ep3 sun_station_simon_heslikethat with d
            simon "He's sort of like that though."
            simon "I swear he means well."
            simon "He's got a good heart."
            show ep3 sun_station_dylan_thanks with d
            dylan "Thanks, dude."
            dylan "You're a real bro."
            show ep3 sun_station_simon_heslikethat with d
            simon "Please, just take it easy on him."
            simon "It's not fair to leave the guy locked up over such a small offense."
        "Blame Dylan":
            $ ep3_station_defend_dylan = False
            $ player_choice("ep3_station_defend_dylan:false")
            show ep3 sun_station_simon_him with d
            simon "This is more his fault than mine though."
            simon "I had nothing to do with his decision to do that."
            show ep3 sun_station_simon_nobro with d
            dylan "Bro..."
            show ep3 sun_station_simon_him with d
            simon "But, still, isn't this taking everything a bit far?"
            simon "It's not fair to detain him over such a small offense."
    show ep3 sun_station_devilla_notwhole with d
    devilla "Oh, but that's not all." (what_bold=True)
    show ep3 sun_station_devilla_accent with d
    devilla "You think I got mad just because some silly boy faked an accent?" (what_bold=True)
    show ep3 sun_station_simon_madforless with d
    simon "(She seems to be the kind of person who would get mad over a lot less.)"
    simon "(She reminds me of...)"
    show ep3 sun_station_simon_lily with d
    simon "... Lily."
    play sound snap volume 0.7
    show ep3 sun_station_devilla_boy with d
    play sound snap volume 0.7
    devilla "Hey, kid." (what_bold=True)
    show ep3 sun_station_devilla_iwassaying with d
    devilla "As I was saying..." (what_bold=True)
    show ep3 sun_station_devilla_iwassaying_1 with d
    devilla "The problem is, the two of you gave our pet bear a drink." (what_bold=True)
    devilla "Then you let him loose." (what_bold=True)
    show ep3 sun_station_simon_weletloose with d
    simon "We let loose..."
    show ep3 sun_station_simon_petbear with d
    simon "YOUR PET BEAR?!"
    show ep3 sun_station_angela_hemattered with d
    angela "He means so much to us."
    angela "Who knows where he is right now?"
    angela "Out there on those cold, sad streets."
    show ep3 sun_station_simon_theresabear with d
    simon "Are you saying there's a bear on the loose in the city?!"
    show ep3 sun_station_simon_andyou with d
    simon "And your only concern is that it might feel cold?"
    simon "Isn't that why bears have fur?"
    show ep3 sun_station_devilla_timetopay with d
    devilla "That's quite disrespectful." (what_bold=True)
    devilla "After all, I do believe this is all your fault." (what_bold=True)
    devilla "And it's time you paid up." (what_bold=True)
    show ep3 sun_station_dylan_youleft with d
    dylan "Since you bailed on me, I was left to take the fall."
    show ep3 sun_station_simon_overwith with d
    simon "Fine, let's get this over with."
    simon "What do I have to do to set things right and get Dylan out of here?"
    show ep3 sun_station_devilla_wdym with d
    devilla "What do you mean?" (what_bold=True)
    devilla "He told you already. Just post the bail." (what_bold=True)
    show ep3 sun_station_simon_comeon with d
    simon "Come now... This isn't even a real police station!"
    show ep3 sun_station_angela_rules with d
    angela "Yes, but we still have rules to follow."
    show ep3 sun_station_angela_here with d
    angela "Here. The amount you should pay."
    show ep3 sun_station_simon_looking with d
    pause
    show ep3 sun_station_simon_allthis with vpunch
    simon "THIS IS OUTRAGEOUS!"
    show ep3 sun_station_simon_ajoke with d
    simon "You must be joking!"
    simon "I can't afford this."
    simon "There must be some other way..."
    show ep3 sun_station_angela_hecant with d
    angela "Devilla! He said he can't afford it!"
    angela "In that case, we'll just have to make him do it..."
    show ep3 sun_station_simon_that with d
    simon "What do you mean by \"it\" exactly?"
    show ep3 sun_station_devilla_withouthbear with d
    devilla "You know we can't do The Test without our bear!" (what_bold=True)
    show ep3 sun_station_dylan_wow with None
    dylan "Wow."
    dylan "Are they going to let you take The Test?"
    dylan "I've always wanted to take The Test!"
    show ep3 sun_station_devilla_quiet with hpunch
    devilla "Quiet, imposter!" (what_bold=True)
    show ep3 sun_station_simon_whattest with d
    simon "Wait. What is this test?"
    show ep3 sun_station_dylan_triathlon with d
    dylan "The Test is like an erotic triathlon where only the strongest reach the end."
    show ep3 sun_station_simon_notbad with d
    simon "That doesn't seem too bad to me."
    simon "But where does the bear fit into all of this?!"
    show ep3 sun_station_dylan_iwannaknow with d
    dylan "I've always wanted to know that!"
    show ep3 sun_station_devilla_improvise with d
    devilla "I think we can improvise and leave out the bear part." (what_bold=True)
    devilla "But then The Test would be almost impossible." (what_bold=True)
    show ep3 sun_station_angela_doit with d
    angela "We can do it, Devilla!"
    angela "Let him take The Test. Please!"
    show ep3 sun_station_devilla_fine with d
    devilla "Fine." (what_bold=True)
    devilla "If you pass test, I'll release your friend." (what_bold=True)
    show ep3 sun_station_simon_neversaid with hpunch
    simon "Wait a minute!"
    show ep3 sun_station_devilla_shh1 with d
    simon "I didn't even say I agreed yet!"
    play sound throw_bag volume 0.7
    show ep3 sun_station_devilla_shh with d
    pause 0.25
    show black_screen as ep3 with d
    stop music fadeout 1
    devilla "Shhh..." (what_bold=True)
    play music you_cant_stop_me fadein 4
    show oppaiman_presents with medium_fade
    pause 2
    scene black as ep3 with medium_fade
    show black_screen as ep3 with d
    show ep3 titlecard with None
    $ on_screen_translation(episode_3_name, interact=False)
    pause 4
    $ on_screen_translation(episode_3_name, interact=False)
    stop music fadeout 4
    $ on_screen_translation(episode_3_name, interact=False)
    pause 4
    simon "Come now, girls!"
    simon "You can't do this!"
    simon "Dylan?!"
    simon "Somebody? Anybody?!"
    jump ep3_04_challenge