label ep5_25_preball:
play music taking_my_time fadein 10 volume 0.4
show ep5 preball_001 with fast_fade
simon "(Party mein jaane se pehle mujhe kam se kam kapde toh change kar hi lene chahiye.)"
if chose("ep3_07_cafe2_agree_to_help"):
    simon "(Lagta hai Alyssa ne mera dance uniform ready rakha hoga.)"
$ debug_other_path()
show ep5 preball_002 with fast_fade
simon "(Dekhte hain Emily ke paas mere liye aur kya surprises hain.)"
show ep5 preball_003 with wipeup
simon "(Aaram karne ki jagah aur ek garam shower. Yahan tak ki kuch clean kapde bhi mil jayenge.)"
play sound shower volume 0.4
show ep5 preball_004 with d
simon "(Agar Emily poori tarah pagal nahi hoti, toh ek acchi wife banti.)"
show ep5 preball_005 with d
simon "(Main kya bakwas soch raha hu?)"
simon "(Main sach mein pagal hi hu jo yahan wapas aa gaya.)"
stop sound
show ep5 preball_006 with d
simon "(Mujhe yahan se jitni jaldi ho sake nikalna hoga.)"
if chose("ep5_angels_accept_devillas_job"):
    show ep5 preball_007 with wiperight
    simon "(Mujhe apni new boss se baat karni chahiye.)"
    show ep5 preball_008 with d
    simon "Arre, Dev."
    show ep5 preball_009 with d
    devilla "Kya? Kaun hai ye?"
    show ep5 preball_010 with d
    simon "Main hu, [name]." (what_italic=True)
    show ep5 preball_011 with d
    devilla "Oh, mera handsome boy."
    devilla "Mujhe laga hi nahi tha ki tum sach mein call karoge."
    devilla "Kya tum kaam shuru karne ke liye ready ho?"
    show ep5 preball_012 with d
    simon "Main ready hu." (what_italic=True)
    show ep5 preball_013 with d
    devilla "Sure ho na? Ye tough job hai."
    show ep5 preball_014 with d
    simon "Main sure hu. Ye mere liye bahut important hai."
    show ep5 preball_011 with d
    devilla "Badhiya! Phir tumne mera test paas kar liya."
    devilla "Main tumhe party ka pass de dungi."
    show ep5 preball_012 with d
    simon "Seriously? Ye sab bas ek test tha?"
    show ep5 preball_011 with d
    devilla "Bilkul nahi. Tum sach mein mere liye kaam karne wale ho."
    devilla "Isse bas advance payment samajh lo."
    devilla "Gate par aana aur password bol dena."
    show ep5 preball_012 with d
    simon "Password kya hai?" (what_italic=True)
    show ep5 preball_015 with d
    devilla "Hell's Angels hi rule karte hain!"
    show ep5 preball_016 with d
    simon "Tum sach mein wahi ho."
    devilla "Humein pata hai." (what_italic=True)
$ debug_other_path()
stop music fadeout 7
jump ep5_26_theball