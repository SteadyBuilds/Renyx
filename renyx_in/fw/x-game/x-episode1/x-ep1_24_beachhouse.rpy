label ep1_24_bhfr:
    show ep1 wed_beach_sue_here with long_fade
    sue "We're here."
    play sound open_car_door volume 0.6
    show ep1 wed_beach_sue_the_beach_house with d
    sue "The Beach House."
    play sound keys_jangling volume 0.6
    show ep1 wed_beach_sue_takethese with d
    play music boom volume 0.15
    sue "Here."
    sue "Take these."
    simon "You aren't coming in?"
    show ep1 wed_beach_sue_keepeye with d
    sue "I'll stay here and keep an eye out."
    show ep1 wed_beach_simon_behere with d
    simon "Keep an eye out? Are we not supposed to be in there?"
    show ep1 wed_beach_sue_suitcase with d
    sue "We're fine. She asked me to get her suitcase for her."
    sue "You'll see it as soon as you go inside."
    simon "Then why don't you do it?"
    show ep1 wed_beach_sue_bitching with d
    sue "Quit your bitching."
    sue "I don't want auntie to find me snooping around her place."
    show ep1 wed_beach_simon_getcaught with d
    simon "What if I get caught?"
    show ep1 wed_beach_sue_younew with d
    sue "Then you can just say you got lost since it's your first time inside."
    simon "Fine."
    show ep1 wed_beach_simon_betterbe with d
    simon "But there'd better be something in it for me."
    show ep1 wed_beach_sue_justgo with d
    sue "Shut up and go inside."
    simon "Jesus, fine."
    if renpy.emscripten:
        jump ep1_25_sue_beach
    else:
        jump ep1_fr_bh