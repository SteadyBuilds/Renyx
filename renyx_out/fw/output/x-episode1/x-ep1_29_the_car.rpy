label ep1_29_the_car:
    show ep1 wed_lilyhome_simon_leaving with d
    simon "Fuck."
    show ep1 wed_lilyhome_simon_corner with d
    simon "(Yaar, ye toh bahut kareeb tha!)"
    show ep1 wed_thecar_whistle with d
    simon "*Seeti bajata hai.*" (what_italic=True)
    show ep1 wed_thecar_carclose with d
    play sound drama3 volume 0.4
    pause 0.5
    show ep1 wed_thecar_flashlight with d
    simon "Ye kya -?"
    show ep1 wed_thecar_badge with d
    cop "Gadi mein baitho, abhi!"
    show ep1 wed_thecar_smile with d
    simon "Thanks, par mujhe lagta hai main chal ke chala jaunga."
    play sound open_car_door
    show ep1 wed_thecar_out with d
    cop "Main pooch nahi rahi thi."
    cop "Tumhe abhi private property par bina permission andar jaate hue dekha gaya hai."
    show ep1 wed_thecar_door with d
    cop "Main tumhe police station le ja rahi hu."
    cop "Humein tumse kuch sawaal poochne hain."
    play sound punch
    show ep1 wed_thecar_shoulder with vpunch
    simon "Ouch!"
    play sound car_door_close
    show ep1 wed_lilyhome_simon_car_light with d
    pause 0.5
    play sound car_drive_away volume 1
    jump ep1_30_finale