label ep4_04_julialunch:
    play music ido_mainman fadein 4.0 volume 0.45
    show ep4 julialunch_001 with wipeleft
    simon "(Oh, yeh toh pehle hi aa gayi hai.)"
    show ep4 julialunch_002 with d
    simon "Hi, Julia."
    if choice_made('ep2_julia_kiss'):
        show ep4 julialunch_003 with d
        julia "Twinkle Toes!!"
        show ep4 julialunch_004 with d
        simon "(Oh...)"
        menu:
            "Kiss Julia"(True):
                $ ep4_julialunch_kiss_julia = True
                $ player_choice("ep4_julialunch_kiss_julia:true")
                $ points_julia += 1
                show ep4 julialunch_005 with d
                pause
                show ep4 julialunch_006 with d
                julia "Oh..."
                show ep4 julialunch_007 with d
                julia "Hello, hello."
            "Julia ko gale lagaya":
                $ ep4_julialunch_hug_julia = True
                $ player_choice("ep4_julialunch_hug_julia:true")
                show ep4 julialunch_008 with d
                julia "Oh..."
                show ep4 julialunch_009 with d
                julia "Arre, hello there."
    else:
        show ep4 julialunch_010 with d
        julia "Hi, [name]!"
    julia "Tumhare call ne mujhe surprise kar diya."
    show ep4 julialunch_012 with d
    julia "Par mujhe kehna padega, ye jagah us purani badboodaar arcade se hazaar guna behtar hai!"
    show ep4 julialunch_013 with d
    simon "Tumne bilkul theek kaha!"
    show ep4 julialunch_014 with d
    simon "Lagta hai us din ke liye abhi bhi tumhara udhaar chukana baaki hai."
    show ep4 julialunch_015 with d
    julia "Umm... Tum kuch ajeeb behave kar rahe ho."
    show ep4 julialunch_016 with d
    julia "Kya chal raha hai?"
    show ep4 julialunch_017 with d
    simon "Andar chalte hain, sab bataunga."
    play sound door_open3 volume 0.5
    play sound_2 restaurant_ambience1 fadein 2 volume 0.1
    show ep4 julialunch_018 with fade
    simon "(Obviously, main use sab kuch toh nahi bata sakta tha.)"
    show ep4 julialunch_019 with d
    simon "(Maine use sirf wahi bataya jo meri situation samajhne ke liye zaroori tha.)"
    stop sound fadeout 3.0
    show ep4 julialunch_020 with d
    simon "(End mein, lunch socha tha usse zyada mazedaar raha.)"
    play sound plate_set_down_3 volume 0.3
    show ep4 julialunch_021 with d
    julia "Toh matlab agar main sahi samajh rahi hu, tum abhi be-ghar ho chuke ho, right?"
    julia "Ya phir ye tumhara koi naya pickup line hai...?"
    show ep4 julialunch_022 with d
    julia "Jaise: Hey, pretty little thing, main be-ghar hu, toh kya main tumhare bed ko share kar sakti hu?"
    show ep4 julialunch_023 with d
    simon "Main is tarah se toh nahi kahunga..."
    simon "...Par haan, sach mein abhi mera koi thikana nahi hai."
    show ep4 julialunch_024 with d
    simon "Tum tension mat lo. Ye koi sasta pickup line nahi hai."
    simon "Aur main sambhal lunga."
    show ep4 julialunch_025 with d
    simon "Mujhe toh is baat ki fikar hai ki itna saara meetha khane ke baad tumhara kya haal hoga."
    show ep4 julialunch_026 with d
    julia "Mujhe calories ki tension lene ki koi zaroorat nahi hai."
    julia "Ye sab seedha mere genius dimaag mein jata hai."
    show ep4 julialunch_027 with d
    simon "Achha, toh ab tum genius ban gayi ho, hain na?"
    simon "Kya baat hai."
    show ep4 julialunch_028 with d
    julia "Obviously hu!"
    julia "Bas ek example dene ke liye, mujhe pehle hi pata tha ki woh Lily ek number ki dard-e-sar banne wali hai."
    show ep4 julialunch_029 with d
    if chose("ep4_lunch2_i_fucked_your_wife"):
        julia "Par bina kisi galti ke tumhe ghar se nikal dena..."
        julia "Ye bohot cheap harkat thi."
        show ep4 julialunch_030 with d
        simon "(Wese, maine uske husband ko bol diya tha ki maine uski biwi ke sath sex kiya hai.)"
    else:
        julia "Par uska husband toh aur bhi bada pain hai."
        julia "Mujhe lagta hai wo bas is baat se pareshan hai ki uske building mein ek handsome college guy reh raha tha."
        show ep4 julialunch_030 with d
        simon "(Ye aur ye bhi ki mera uske husband ke sath almost ladaai hi ho gayi thi.)"
    show ep4 julialunch_031 with d
    simon "(Aur ye baat toh chodo hi ki main Lily ko spy kar raha tha.)"
    simon "(Aur ye bhi ki hamne sex kiya tha.)"
    simon "(Par ye sab tumhe janne ki zaroorat nahi hai, Julia.)"
    show ep4 julialunch_032 with d
    julia "Aur toh aur..."
    simon "Huh?"
    show ep4 julialunch_033 with d
    julia "...yehi mere genius hone ka akela saboot nahi hai."
    show ep4 julialunch_034 with d
    simon "Oh haan? Aur kya hai?"
    play sound fork_scrapeplate_3 volume 0.3
    show ep4 julialunch_035 with d
    julia "Yaad hai maine tumhe bataya tha ki main college ki waiting list mein hu?"
    show ep4 julialunch_036 with d
    simon "Haan, kuch aisa yaad hai mujhe."
    show ep4 julialunch_035 with d
    julia "Toh baat ye hai, maine wo sab sort out kar liya, aur ab mera admission ho gaya hai."
    show ep4 julialunch_037 with d
    simon "Wow, Julia. Ye toh amazing hai!"
    show ep4 julialunch_038 with d
    julia "Aur bas itna hi nahi."
    show ep4 julialunch_039 with d
    julia "Guess karo main kaunse college ja rahi hu?"
    show ep4 julialunch_040 with d
    simon "Matlab kuch bhi. Sach mein?!"
    show ep4 julialunch_041 with d
    julia "Haan bilkul!"
    show ep4 julialunch_042 with d
    julia "Toh mujhe lagta hai tumhe kal phir se mujhse milna padega."
    show ep4 julialunch_043 with d
    simon "Umm... Kal...?"
    show ep4 julialunch_044 with d
    julia "Haan. Tum kal aa rahe ho na?"
    julia "Class ke pehle din?"
    show ep4 julialunch_045 with d
    julia "Ruko... Tum aa toh rahe ho na?"
    show ep4 julialunch_046 with d
    simon "Sach kahun toh, mujhe khud kuch pakka nahi pata..."
    show ep4 julialunch_047 with d
    simon "Mere paas toh rehne ke liye thik se room bhi nahi hai."
    simon "Kya mere liye abhi class jaana theek rahega?"
    simon "Kya yeh behtar nahi hoga ki main pehle baaki cheezein set kar lu?"
    play sound wood_hit volume 0.5 
    show ep4 julialunch_048 with vpunch
    julia "Meri baat suno, [name]!"
    show ep4 julialunch_049 with d
    julia "Tumhe pata hai kitne log tumhari jagah hone ke liye kuch bhi karne ko taiyar hain?"
    julia "Ki tumhe aage padhne ka mauka mil raha hai?"
    show ep4 julialunch_050 with d
    julia "Aur upar se tumhe job bhi mil gayi hai, toh tum sambhal hi loge."
    show ep4 julialunch_051 with d
    julia "Aur toh aur..."
    if choice_made('ep1_win_arcade'):
        julia "Tum poori duniya ke sabse best Dance Dance Supreme player ho!"
        julia "Mujhe maanna padega, tum mujhse bhi zyada achhe ho."
        show ep4 julialunch_052 with d
        julia "Kya tumne kabhi professional khelne ke baare mein socha hai?"
    else:
        julia "Dance Dance Supreme mein tum bohot achhe ho, yeh toh manna padega."
        show ep4 julialunch_053 with d
        julia "Par obviously, tum mahan Julia ke saamne kuch nahi ho!"
    $ debug_other_path()
    show ep4 julialunch_054 with d
    julia "Khair, apne saare kaam khatam karo aur kal campus mein mujhse milne ke liye ready ho jao."
    show ep4 julialunch_055 with d
    julia "Aur behtar hoga ki tum iske liye excited ho."
    julia "Tum is sab ke haqdaar ho."
    show ep4 julialunch_056 with d
    simon "Wow..."
    show ep4 julialunch_057 with d
    simon "(Mujhe lagta hai ye theek keh rahi hai.)"
    show ep4 julialunch_058 with d
    simon "(Julia jis tarah chilla rahi thi, mujhe laga humein bahar nikal denge.)"
    show ep4 julialunch_059 with d
    simon "(Achha hua unhe zyada farak nahi pada.)"
    show ep4 julialunch_060 with d
    simon "(Main aaj pehle hi ek baar baahar nikal chuka hu. Ek baar aur sahi.)"
    play sound bottlewine_set_down volume 0.5
    stop sound_2 fadeout 3
    show ep4 julialunch_061 with d
    simon "(Ab un cheezon ke baare mein sochne ka time aa gaya hai jo sach mein matter karti hain.)"
    stop music fadeout 4
    show ep4 julialunch_062 with fade
    simon "(Ab ghar chalne ka time hai - jab tak mere paas ek hai.)"
    jump ep4_05_emilyvisit