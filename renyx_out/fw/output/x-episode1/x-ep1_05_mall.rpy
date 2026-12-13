label ep1_05_mall:
    simon "(Toh mujhe kuch samaan khareedna hai, aur apne naye boss se milne clothing store jana hai.)"
    simon "(Par usse pehle, mujhe lagta hai thoda time apne liye bhi nikalna chahiye.)"
    scene mall_day with fade
    simon "(Wahan ek coffee shop hai. Wahan ek drink lena accha rahega.)"
    simon "(Wahan ek bookstore bhi hai, aur mujhe yaad hai ki mujhe ek book chahiye thi.)"
    simon "(Aur haan, second floor par ek arcade bhi hai. Wahan jaana mazeedaar rahega.)"
    show tutorial_text_bar with d
    show black_fade with d
    "Game ke kuch points par, tumhein freely ghumne ka mauka milega."
    "Interesting cheezon par tap karke explore karne ke liye thoda time lo."
    hide tutorial_text_bar with d
    hide black_fade with d
    call screen FR2_Mall
return
label ep1_05_mall_fr:
    scene mall_day with long_fade
    if chose_skip_debug('went_games') and chose_skip_debug('went_bookstore') and chose_skip_debug('went_cafe'):
        simon "(Mujhe lagta hai ab Susan ke clothing store chalna chahiye.)"
    call screen FR2_Mall
return
screen FR2_Mall():
    imagemap:
        idle img_root + "ep1/fr/mall_day_idle.webp"
        ground img_root + "ep1/fr/mall_day.webp"
        hover img_root + "ep1/fr/mall_day_hover.webp"
        if not chose_skip_debug('went_games'):
            hotspot (221, 43, 371, 325) action Jump('ep1_08_mall_games')
        if not chose_skip_debug('went_bookstore'):
            hotspot (1159, 62, 399, 391) action Jump('ep1_06_bookstore')
        if not chose_skip_debug('went_cafe'):
            hotspot (1059, 463, 493, 463) action Jump('ep1_07_cafe')
        if chose_skip_debug('went_games') and chose_skip_debug('went_bookstore') and chose_skip_debug('went_cafe'):
            hotspot (386, 470, 435, 344) action Jump('ep1_09_clothestore')