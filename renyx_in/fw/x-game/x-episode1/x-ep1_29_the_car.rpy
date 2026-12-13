label ep1_29_the_car:
    show ep1 wed_lilyhome_simon_leaving with d
    simon "Fuck."
    show ep1 wed_lilyhome_simon_corner with d
    simon "(Man, that was so close!)"
    show ep1 wed_thecar_whistle with d
    simon "*Whistles.*" (what_italic=True)
    show ep1 wed_thecar_carclose with d
    play sound drama3 volume 0.4
    pause 0.5
    show ep1 wed_thecar_flashlight with d
    simon "What the — ?"
    show ep1 wed_thecar_badge with d
    cop "Get in the car, now!"
    show ep1 wed_thecar_smile with d
    simon "Thanks, but I think I'll walk."
    play sound open_car_door
    show ep1 wed_thecar_out with d
    cop "I wasn't asking."
    cop "You were just seen trespassing on private property."
    show ep1 wed_thecar_door with d
    cop "I'm taking you down to the station."
    cop "We have a few questions we'd like to ask."
    play sound punch
    show ep1 wed_thecar_shoulder with vpunch
    simon "Ouch!"
    play sound car_door_close
    show ep1 wed_lilyhome_simon_car_light with d
    pause 0.5
    play sound car_drive_away volume 1
    jump ep1_30_finale