#######################################################################################################
#                                                                                                     #
#                                             IMAGEMAPS                                               #
#                                                                                                     #
#######################################################################################################
image bedmap_hover:
    Image("images/imagemaps/bg bed hover 01.png")
    pause .75
    Image("images/imagemaps/bg bed hover 02.png")
    pause .75
    Image("images/imagemaps/bg bed hover 03.png")
    pause .75
    repeat

image pcmap_hover:
    Image("images/imagemaps/bg pc hover 1.png")
    pause .75
    Image("images/imagemaps/bg pc hover 2.png")
    pause .75
    Image("images/imagemaps/bg pc hover 3.png")
    pause .75
    repeat    

image bed_hover:
    Image("images/couch_hover_1.png")
    pause .75
    Image("images/couch_hover_2.png")
    pause .75
    Image("images/couch_hover_3.png")
    pause .75
    repeat    

image id_hover:
    Image("images/id_hover_01.png")
    pause .75
    Image("images/id_hover_02.png")
    pause .75
    Image("images/id_hover_03.png")
    pause .75
    repeat    

image oatmeal_hover:
    Image("images/oatmeal_hover_1.png")
    pause .75
    Image("images/oatmeal_hover_2.png")
    pause .75
    Image("images/oatmeal_hover_3.png")
    pause .75
    repeat    

image books_hover:
    Image("images/books_hover_1.png")
    pause .75
    Image("images/books_hover_2.png")
    pause .75
    Image("images/books_hover_3.png")
    pause .75
    repeat    

screen dust():
    modal False

    add "dust_background"
    add "dust_midground"
    add "dust_foreground"

screen bedmap:

    imagemap: 
        ground "images/bg_bed_ground.png"
        idle "images/bed_bg_idle.png"
        hover "bedmap_hover"

        hotspot(290,195,75,100) action Jump("keys")
        hotspot(0,460,240,335) action Jump("planttwo")
        hotspot(390,127,280,447) action Jump("mirror")
        #hotspot(819,485,151,83) action Jump("oatmeal")
        hotspot(1521,509,93,45) action Jump("phone") 
        # hotspot(1340,653,556,266) action Jump("books")
        hotspot(1617,315,240,240) action Jump("plantone")          

    imagebutton auto "images/couch_%s.png" focus_mask True action Jump("bed")
    
    imagebutton:
        idle "images/oatmeal_idle.png"
        hover "oatmeal_hover"
        focus_mask True
        action Jump("oatmeal")

    imagebutton:
        idle "images/books_idle.png"
        hover "books_hover"
        focus_mask True
        action Jump("books")

    imagebutton:
        idle "images/id_idle.png"
        hover "id_hover" 
        focus_mask True 
        action Jump("id")
    imagebutton auto "images/turn_%s.png" focus_mask True action Jump("pcmapScene")

    add "dust_background"
    add "dust_midground"
    add "dust_foreground"

screen pcmap:

    imagemap: 
        ground "images/bg_pc_ground.png"
        idle "images/bed_pc_idle.png"
        hover "pcmap_hover"

        hotspot(713,360,387,261) action Jump("pc")
        hotspot(1190,699,284,355) action Jump("laundry")
        hotspot(1102,520,83,94) action Jump("meds")
 
        #only accessible in scenario 3
        if persistent.playthroughNumber >= 3:
            hotspot(30,309,322,671) focus_mask True action Jump("guitar") 
            hotspot(1378,221,214,187) action Jump("picture")
            imagebutton auto "images/camellia_%s.png" focus_mask True action Jump("camellia")
            imagebutton auto "images/alyssum_%s.png" focus_mask True action Jump("alyssum")

    imagebutton auto "images/turn_%s.png" focus_mask True action Jump("bedmapScene")

screen scen3pcmap:

    imagemap: 
        auto "images/bg_pc_%s.png"

        #only accessible in scenario 3, in order
        if itemsInteracted == 0:
            hotspot(1378,221,214,187) action Jump("picture")
        if itemsInteracted == 1:
            imagebutton auto "images/camellia_%s.png" focus_mask True action Jump("camellia")
        if itemsInteracted == 2:
            hotspot(30,309,322,671) focus_mask True action Jump("guitar") 
        if itemsInteracted == 3:            
            imagebutton auto "images/alyssum_%s.png" focus_mask True action Jump("alyssum")