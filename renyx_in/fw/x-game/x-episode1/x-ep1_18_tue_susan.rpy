label ep1_18_tue_susan:
    show ep1 tue_mall_entrance with long_fade
    simon "(Thanks to Dylan's help back there, I'm still on time for my meeting with Susan.)"
    show ep1 tue_mall_susan with fade
    play music lessons_learned fadein 2 volume 0.25
    menu:
        "Hi, Susan":
            pass
        "Hey, boss"(True):
            show ep1 tue_mall_hiboss with d
            susan "Hello, [name]."
            $ points_susan += 1
    show ep1 tue_mall_susanearly with d
    susan "Good. You're early."
    show ep1 tue_mall_susandelivery with d
    susan "I need you to deliver this package to this address."
    show ep1 tue_mall_susanearly with d
    susan "Get over there, ring the doorbell, deliver the box, and head back home."
    susan "Simple as that."
    susan "There's a bicycle you can use in the parking lot."
    susan "Any questions?"
    show ep1 tue_mall_susansilent with d
    menu:
        "What am I delivering?"(True):
            show ep1 tue_mall_susananswer with d
            susan "We sell clothes here, [name]. What else would you be delivering?"
            simon "(I guess I asked for that.)"
        "Who's the customer?":
            show ep1 tue_mall_susananswer with d
            susan "Her name's on the box, right above the address."
            simon "Oh, right."
        "Nope":
            pass
    show ep1 tue_mall_susanearly with d
    susan "You can keep the bike, as long as you remember to bring it to work whenever there's a delivery."
    simon "Thanks."
    stop music fadeout 2
    show ep1 tue_mall_simonbike_wonder with fade
    simon "(Delivery boy, huh?)"
    simon "(I wonder if the customer's hot.)"
    jump ep1_19_sexy_customer