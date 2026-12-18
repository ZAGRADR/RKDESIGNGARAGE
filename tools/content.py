# -*- coding: utf-8 -*-
"""
All site content lives here. Image paths are the part of the old URL that comes
after /wp-content/uploads/ (e.g. "2023/11/monkeypod.jpg"). The downloader saves
each one to images/<path> and a small copy to thumbs/<path-without-ext>.jpg.

To add new work later: drop a file into images/ (any name), then add a line to
the right list below in the form  path|caption  and run `python tools/build.py`.
"""

# ----------------------------------------------------------------------------
# Site settings -- edit these
# ----------------------------------------------------------------------------
SITE_NAME = "RK Design Garage"
SITE_URL = "https://rkdesigngarage.com/"   # custom domain (see the CNAME file); was https://zagradr.github.io/RKDESIGNGARAGE/
CONTACT_EMAIL = ""   # turned off for now (2026-12-17); put an email address here to bring back the Inquire buttons and contact section
SITE_TAGLINE = "Paintings, prints and handmade things"
SITE_DESCRIPTION = (
    "Watercolor, ink, linocut and encaustic paintings, plus furniture, carvings, "
    "garden structures and 3D-printed designs from the RK Design Garage."
)

LOGO_CREST = "2015/12/image.png"   # family crest carved above the brick oven door


def _lines(block):
    out = []
    for raw in block.strip().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        path, _, caption = raw.partition("|")
        out.append((path.strip(), caption.strip() or None))
    return out


# ----------------------------------------------------------------------------
# GALLERY, by year (newest first on the page; order inside each year as on old site)
# ----------------------------------------------------------------------------
GALLERY_INTRO = (
    "The gallery shows what I was working on, year by year. It is interesting to see how "
    "interests, subjects and technique changed over time. Filter by year, or show only the "
    "work that is still available."
)

GALLERY = {}

GALLERY[2016] = _lines("""
2016/01/image57.jpeg|Bear mask, still not finished
2015/12/fishclub3.jpg|Fish club
2016/01/dsc_5272.jpg|HMS Bounty model waiting for sails
2016/01/image67.jpeg|Coin rings
2016/01/bf12.jpg|Coin rings
2016/01/bf11.jpg|Coin rings
2015/12/image56.jpeg|Small box with spalted wood cover
2016/02/image11-1.jpeg|Grinch
2016/02/image1-1.jpg|Cutting board for Judy
2016/03/image6-2.jpeg|Cutting board with 3D design
2016/04/image3.jpeg|Cup with rings on the stem, made from a single piece of walnut
2016/04/image7.jpeg|Salmon carved in cedar bark
2016/06/image7.jpeg|Cutting board with 3D design
2016/10/image2.jpeg|“Through The Gate”, watercolor
2016/10/image.jpeg|“Over The Hills”, watercolor
2023/11/image-27.png|
2016/09/image5.jpeg|“On The Beach #1”, watercolor
2016/09/image2.jpeg|“On The Beach #2”, watercolor
2016/09/image3.jpeg|“First Flowers”, watercolor
2016/10/image3.jpeg|“Fountain”, watercolor
2023/11/image-28.png|“Hydrangea”, watercolor
2023/11/image-29.png|“Creation”, watercolor
2023/11/image-30.png|“Roman Bridge”, watercolor
2023/11/image-31.png|“Holly”, watercolor
2016/11/img_1992.jpg|
2016/11/img_1994.jpg|
2016/11/fullsizerender.jpg|
2023/11/image-32.png|“Lake K…”, watercolor, available
2023/11/image-33.png|“Lake K…”, watercolor, available
2016/12/img_2064.jpg|“Butmir #1”, watercolor
2016/12/img_2067.jpg|“Butmir #2”, watercolor
2016/12/img_2068.jpg|“Butmir #3”, watercolor
2016/12/img_20631.jpg|“Butmir #4”, watercolor
2023/11/image-34.png|“On The Edge”, watercolor
2023/11/image-35.png|“Crater Lake”, watercolor
2023/11/image-36.png|“Mt Rainier”, watercolor
""")

GALLERY[2017] = _lines("""
2023/11/image.png|“Mt Rainier”, watercolor, sold
2023/11/image-2.png|“Morning On the Painted Mountain”, watercolor, sold
2023/11/image-1.png|“Korčula”, watercolor, sold
2023/11/image-3.png|“Spalted”, watercolor, Renton Annual Art Show winner, purchased by City of Renton
2016/12/alifakovacprint.jpg|“Sarajevo, Alifakovac fountain”, watercolor
2023/11/image-4.png|“Crater Lake”, watercolor, sold
2016/12/stecakprint.jpg|Bosnian medieval tomb “Stećak”, watercolor, sold
2023/11/image-5.png|“Seahurst Sunset #1”, watercolor
2023/11/image-6.png|“Seahurst Sunset #2”, watercolor
2023/11/image-7.png|“Courtyard Gate”, watercolor, sold
2023/11/image-8.png|“Tukwila Community Center”, watercolor, donated to Community Center
2023/11/image-9.png|“Vela Luka”, watercolor study, sold
2016/12/selfportrait.png|“Self Portrait”, watercolor, gifted
2023/11/image-10.png|“Sea Snail Shells”, watercolor, sold
2016/12/img_0821.jpg|“Spalted #2”, watercolor, gifted
2016/02/img_0856.jpg|Self-designed and built pizza oven and gazebo
2017/06/img_1123.jpg|First exhibit at Tukwila Community Center
2017/07/deep-dive.jpg|“Deep Dive #1”, watercolor, gifted
2023/11/image-11.png|“Deep Dive #2”, watercolor, sold
2017/07/img_1540.jpg|“Salmon Run”, carved
2017/08/fullsizerender-4.jpg|“Henry”, watercolor, sold
2017/08/fullsizerender-5.jpg|“Home”, watercolor, traded
2023/11/image-12.png|“Summer 2017”, watercolor, available
2017/09/img_1798.jpg|“Lake Blanka Approach”, watercolor, sold
2017/09/img_2003.jpg|“Lake Blanka”, watercolor, sold
2017/09/img_2047.jpg|“Zion Park”, watercolor, gifted
2023/11/image-13.png|“Fun With Flowers”, watercolor, sold
2023/11/image-14.png|“View From Water Tower”, watercolor, painted two: one sold, one donated to charity auction
2017/10/0ccec85b-0825-4f08-863a-1d635263285c.jpeg|“Still Life”, watercolor, painting session with Tukwila Painters
2016/12/1-bday-03.jpg|“Little Prince”, wall installation, grandson’s first birthday
2023/11/image-15.png|“Goat Bridge”, watercolor
2023/11/image-16.png|“Sunflower Storm”, watercolor, sold
2017/12/f9071402-f6ee-403b-8d28-d3111f2868df.jpeg|“Blooming Holly”, watercolor, sold
2017/12/687b25ba-0163-4da0-941f-ff3474982f64.jpeg|“Lost In Time”, watercolor, sold
""")

GALLERY[2018] = _lines("""
2018/01/3cc81e15-b6fa-4ba6-b7db-c450b0a0e323.jpeg|“Buna River Arrival”, watercolor, available
2023/11/image-38.png|“Saltwater Rocks”, watercolor, prize winner at Renton Annual Art Show
2018/02/a9ad3196-9b99-47d6-9fc6-ab67bb16753d.jpeg|“Night Stack”, watercolor, sold
2023/11/image-37.png|“Calm Before the Storm”, watercolor, available
2018/03/233ee7f1-a833-476d-b8fc-cbaa27f5aafe.jpeg|
2018/03/5cc5c700-ebd8-415b-ab2a-62d1072e4269.jpeg|“Dune”, watercolor, available
2018/03/57e51f53-fc82-48db-8147-834827f30b02.jpeg|“In the Shade”, oil pastels, gifted
2018/03/f2119e78-aa94-48a2-9c7f-c19cace2bf92.jpeg|“Sunflowers”, oil pastels, donated
2018/03/fb6ba834-1d77-4625-bbf2-dea5626cf751-e1521999589497.jpeg|“Grapes”, watercolor
2018/03/5a57c103-9720-4258-a88f-902ca1360e54-e1521999522203.jpeg|“Grapes”, watercolor
2018/03/f9f9cf8f-a5fc-4d63-82d0-21737a2bb48b.jpeg|“Icelandscape”, watercolor, available
2018/03/ce325531-e2e6-4701-89b9-2f41e8168c44.jpeg|“Lewisia”, watercolor, available
2018/03/a8513e56-f089-401d-a1ed-f8661a302bec-e1522084844176.jpeg|“Grapes”, watercolor
2018/03/255a2afc-1b9c-4df3-86e3-3b6e81e45e33.jpeg|“Sunflowers”, oil pastels, sold
2018/03/d4c06157-75fe-4d03-aa6c-60b2aabe0634-e1522084345415.jpeg|“Sedimentation”, watercolor
2018/03/4c1e2f07-4b7a-4eb3-909d-5eb71d88e00a-e1522084826998.jpeg|“Grapes”, watercolor
2023/11/image-42.png|“Early Morning”, watercolor, available
2023/11/image-43.png|“Seahurst Heron”, watercolor, sold
2018/11/framefinal.jpg|Picture frame
2018/11/one-fish.jpg|“One Fish, Two Fish…”, watercolor, sold
2018/12/B485B4E8-49BE-481E-AAB5-936E67B8545E.jpeg|“Answering the Call”, watercolor, available
2018/12/08452C8A-8FA2-4E84-8FA8-4A29EADB0F81.jpeg|“Seahurst Heron”, watercolor, sold
""")

GALLERY[2019] = _lines("""
2019/02/alley14.jpg|“Sycamore Alley”, watercolor, sold
2023/11/image-39.png|“Monkeypod Tree”, watercolor, sold
2019/02/ribbon12.jpg|“Ribbon”, watercolor, available
2019/02/heronfinal22.jpg|“Seahurst Heron #1”, watercolor, sold
2019/02/heronfinal12-2.jpg|“Seahurst Heron #2”, watercolor
2019/05/9fca0f05-103b-4b59-bf6c-ea9895bdc28d.jpeg|Grape vine trellis
2019/07/win_20190702_20_51_40_pro.jpg|Still balls (golf balls, cue ball and baseball) in one piece of wood
2019/07/e9d4b3eb-8972-4250-a638-e21973f6e265.jpeg|Still balls (golf balls, cue ball and baseball) in one piece of wood
2020/07/greenhouse01.jpg|Shinto temple style greenhouse front
2020/07/digger02.jpg|Grandkids’ sandbox and digger with rotating base
2020/07/img_6729.jpg|Grandkids’ drill-powered go-kart
2020/07/img_6771.jpg|Wedding collapsible arch
2023/11/wedding-arch.jpg|Wedding collapsible arch
2020/07/img_6762-1.jpg|“Big Bang Kindling #1”, watercolor, gifted
""")

GALLERY[2020] = _lines("""
2023/11/image-46.png|Shinto temple style greenhouse
2023/11/2020b.jpg|Spinning mobile for granddaughters’ crib
2023/11/2020c.jpg|“Dancing Crow Pumpkins”, watercolor, available
2023/11/2020d.jpg|Jurassic Park installation for grandson’s birthday
2023/11/image-44.png|3D printed pumpkin
2023/11/2020f.jpg|CAD design for ping-pong ball launcher
2023/11/2020g.jpg|3D printed birds for spinning mobile
2023/11/image-45.png|3D printed flower
2023/11/2020k.jpg|3D printed ghosts
""")

GALLERY[2021] = _lines("""
2021/03/c2043a12-8227-4dd8-acbe-6b29a400a547.jpeg|“Courtyard Gate (Avlija)”, watercolor, available
2021/03/ed6e119b-1a37-490c-884c-6d120eac81ce.jpeg|“Seahurst Walk”, watercolor, available
2021/03/b4900e21-c6c2-4903-ba0c-859bfa075573.jpeg|“Road Trip”, watercolor, available
2021/05/64592558-ea3b-4635-8ea3-e3c425b4fda9.jpeg|Playhouse for grandkids
2021/12/bb1e0d7d-9848-4973-a891-811d83b81e81.jpeg|“Missing Leprechaun”, watercolor and ink, available
2021/12/e750622b-fc6a-47e3-96c6-8740361dc73a.jpeg|“Rialto Beach”, watercolor, gifted
2023/11/image-40.png|“Blue Jay”, watercolor and ink, sold
2021/12/bbac2f0f-584a-4edc-be53-a3dd9a3154a7.jpeg|“Leaf Season #1”, watercolor, available
2021/12/67eb51e9-53cf-48b8-861c-5a30d77cfba6.jpeg|“Leaf Season #2”, watercolor, available
2021/12/b288c001-1726-408a-991c-74d5f158871b.jpeg|“Leaf Season #3”, watercolor, available
2021/12/64b50268-953a-4c43-a8e5-936e649ccd43.jpeg|“Fall Colors”, watercolor, available
2021/12/8db02851-e8b0-428d-a625-e844bb240054.jpeg|“Crazy Daisy #1”, watercolor and ink
2021/12/f6f0ac2f-3752-4f17-8b7f-be7e7297f93d.jpeg|“Crazy Daisy #2”, watercolor and ink
2021/12/5d18dca9-ecb5-4c1a-8caa-642c78f05901.jpeg|“Crazy Daisy #3”, watercolor and ink
2021/12/1d4b3cb4-1993-458d-b54a-27a392958b81-edited.jpeg|Pirate ship for grandson’s 3rd birthday
2021/12/ae22ea6b-2789-4fcc-80bf-0bd9c678069b-edited.jpeg|Pirate ship for grandson’s 3rd birthday
2022/03/edeb0c1b-a6e3-4ecf-978e-d2c901507d3c.jpeg|“Blue Winter”, watercolor, sold
""")

GALLERY[2022] = _lines("""
2022/03/7ae6eb59-a90a-41c6-bab8-cd54b0adb115.jpeg|“Out From The Fog”, ink
2022/03/9735f16c-483b-4d3f-b7d4-cc6e15bf5ef5.jpeg|“Snoqualmie River Banks”, watercolor, gel medium and ink
2023/11/image-47.png|“Yaquina Head Lighthouse”, watercolor, shown on the Highline Heritage Museum Burien exhibit poster
2023/11/image-48.png|“Aztec Sun”, watercolor on polycarbonate paper, sold
2023/11/image-49.png|“Seasons On Tassili #1”, watercolor on polycarbonate paper
2023/11/image-50.png|“42.., Life, Universe And Everything”, watercolor on polycarbonate paper, available
2023/11/image-51.png|“Sycamore Alley”, watercolor, available
2022/11/e6babc1f-3e33-42ca-a912-42f642436dd5.jpeg|Panels for Vision 2023 (“Crazy Daisy”, “Blue Freeze”, “Third Moon Rising”), sold
2023/11/image-52.png|
2023/11/image-53.png|
2023/11/image-54.png|“Blue Freeze”, SeaTac Art Show winner, purchased by City of SeaTac
2023/11/image-55.png|“Bubble Trouble”, watercolor on polycarbonate paper, available
2023/03/a7493063-0573-41f5-b692-fc64b531c1d2.jpeg|“Out From the Fog”, ink, available
2023/11/image-56.png|“Night Patrol”, watercolor on polycarbonate paper
""")

GALLERY[2023] = _lines("""
2023/11/image-17.png|“Archer”, linocut print, available
2023/11/image-26.png|“Luna”, linocut print, available
2023/03/18751816-9364-4054-8b66-5123a03b8d65.jpeg|“No Clue”, monotype, sold
2023/03/d309441c-c8e0-4818-8255-0daae0d78f31.jpeg|“Valentine”, watercolor, gel medium, pressed flowers, batik printed heart, gifted
2023/03/28af65c2-fe87-4556-a929-33b9b667f35e.jpeg|“Looking Back”, watercolor, gifted
2023/11/image-18.png|“Courtyard Gate”, watercolor, available
2023/03/236e550a-eef4-42ed-b329-5b86711d6414.jpeg|“Courtyard Gate”, detail
2023/11/image-20.png|“Free Flowers”, watercolor on polycarbonate paper, available
2023/03/b47a5029-bc26-4a8d-a3a7-9081c22f09ca.jpeg|“Enjoying The Storm”, watercolor on polycarbonate paper, sold
2023/03/e03dffbf-dd99-412d-931e-c86799493003.jpeg|“Courtyard Gate”, watercolor, available
2023/03/fc516507-167e-491c-add7-88736d73bb23.jpeg|“End O The Run”, watercolor on polycarbonate paper, available
2023/03/38803b56-1f68-4927-8e68-4fc66c878a02.jpeg|“Rare Dance”, watercolor on polycarbonate paper, gifted
2023/11/image-21.png|“From The Deep”, watercolor on polycarbonate paper, gifted
2023/03/c9455dba-a284-4ee7-ae26-fbdd1cb3ed0a.jpeg|“3D watercolor”, photograph taken while creating a watercolor painting on polycarbonate paper, available
2023/11/image-22.png|“Hana”, photograph
2023/11/image-23.png|“Marinero”, monotype, sold
2023/11/img_3717.jpeg|“Morning Stroll With A Scrool”, monotype, sold
2023/11/img_3718.jpeg|“Conference Call”, monotype, available
2023/11/img_3754.jpeg|“Ink On Water #2”, sumi ink on rice paper, available
2023/11/img_3757.jpeg|“Ink On Water #3”, sumi ink on rice paper, available
2023/11/img_3755.jpeg|“Suminagashi Dream #4”, sumi ink on rice paper, available
2023/11/image-24.png|“Ink On Water”, sumi ink on rice paper, available
2023/11/img_3931.jpeg|“Unexpected Visit”, watercolor, available
2023/11/image-25.png|“Remember Charlie?”, printing ink, watercolor, iron and copper powders
2023/11/1684830268616063.jpeg|“Lining Up For Evening Race”, watercolor, available
2023/11/img_5051.jpeg|“Half Moon Bay”, encaustic, available
2023/11/img_5049.jpeg|“Steampunk”, encaustic, available
2023/11/img_5050.jpeg|“Steampunk”, encaustic, available
2023/11/img_5047.jpeg|“In The Shadows”, encaustic, available
2023/11/img_5046.jpeg|“Steampunk”, encaustic, available
""")

# ----------------------------------------------------------------------------
# HOME PAGE
# ----------------------------------------------------------------------------
HOME_INTRO = [
    "Thank you for visiting. This site shows some of the work I have completed over the "
    "years, and projects in progress. It is updated with new content as I go.",
    "Click or tap any picture to see it larger. If you like what you see, please share it.",
]

# (image, title, detail, link page)
HOME_FEATURED = [
    ("2023/11/hom-epage2-5.jpg", "Sycamore Alley", "Watercolor", "gallery.html#2019"),
    ("2023/11/homepage3-3.jpg", "Little Prince wall installation", "Made for a first birthday", "gallery.html#2017"),
    ("2023/11/homepage9-2.jpg", "Bubble Trouble", "Watercolor on polycarbonate paper", "gallery.html#2022"),
    ("2023/11/homepage96-2.jpg", "Shinto temple style greenhouse", "Garden structure", "yard.html"),
    ("2023/11/homepage4-1.jpg", "Bear mask", "Carving", "other.html"),
    ("2023/11/homepage5-2.jpg", "HMS Bounty", "Ship model", "other.html"),
    ("2023/11/homepage94-2.jpg", "Farm table", "Recycled 4×4 dining table", "woodworking.html"),
    ("2023/11/homepage6-2.jpg", "3D design cutting board", "Maple, walnut and cherry", "woodworking.html"),
    ("2023/11/homepage8-2.jpg", "Little box with spalted wood cover", "Woodworking", "woodworking.html"),
    ("2023/11/homepage95-2.jpg", "Fish club", "Hardwood carving", "woodworking.html"),
    ("2023/11/homepage97-3.jpg", "Reflexology path", "Garden", "yard.html"),
    ("2023/11/homepage91-2.jpg", "Coin ring", "Made from a silver coin", "other.html"),
    ("2023/11/homepage98-2.jpg", "Turned pens", "Woodturning", "other.html"),
    ("2023/11/homepage99-2.jpg", "Successful failure", "3D print", "3d-design.html"),
    ("2023/11/homepage7-1.jpg", "3D design cutting board", "Woodworking", "woodworking.html"),
    ("2023/11/homepage92-2.jpg", "Coin ring", "Made from a silver coin", "other.html"),
    ("2023/11/homepage93-2.jpg", "Coin ring", "Made from a silver coin", "other.html"),
]

HERO_IMAGES = [
    "2023/11/monkeypod.jpg",       # large tile
    "2023/11/hom-epage2-5.jpg",
    "2023/11/homepage9-2.jpg",
    "2023/11/homepage96-2.jpg",
]

# ----------------------------------------------------------------------------
# SECTION PAGES  (title, intro paragraphs, [images])
# Image tuples are (path, caption-or-None)
# ----------------------------------------------------------------------------
WOODWORKING = {
    "title": "Woodworking",
    "intro": ["Furniture, boxes, boards and carvings made in my garage shop."],
    "sections": [
        {
            "id": "farm-table", "title": "Farm style dining table",
            "text": [
                "This dining table was made with my nephew for a friend. It is built from recycled "
                "4×4 material. We ripped some and joined the halves to create boards for the top. "
                "The boards are not glued together. Instead they are joined with ½″ dowels, which lets "
                "the table expand and contract and keeps the surface aligned. The narrow sides are "
                "finished with beech trim, attached to the board ends with ⅜″ dowels, also to allow "
                "for temperature and moisture changes. The long sides are protected with oak trim and "
                "exotic hardwood block detail. I am not sure what type of wood it is, but it looks "
                "interesting.",
                "The legs are assembled with mortise and tenon joints and glued together, then connected "
                "with two beams. The beams are joined by three hardwood butterfly blocks and together "
                "they sandwich the leg cross beams, with a wood pin in the middle to keep them aligned. "
                "To improve stability we added two diagonals that slide into the long beam and connect "
                "to the legs with mortise and tenon joints, secured with wooden pins. Nothing is screwed "
                "or glued, to let the wood work.",
                "The tabletop attaches to the legs using dovetail style pins in the legs and keyholes in "
                "the tabletop. The whole table is protected with multiple coats of linseed oil, and the "
                "tabletop is finished with two coats of tung oil.",
            ],
            "images": _lines("""
2015/12/img_0215-3.jpg|Farm style dining table
2016/06/image8.jpeg|
2016/06/image10.jpeg|
2016/07/img_0207.jpg|
2016/07/img_0212.jpg|
2016/07/img_0217.jpg|
2016/07/img_0219.jpg|
2016/07/img_0214.jpg|
2016/07/img_0209.jpg|
2016/07/img_02071.jpg|
2015/12/img_0230.jpg|
2015/12/img_0220.jpg|
2015/12/img_0224.jpg|
2015/12/img_0223.jpg|
2015/12/img_0225.jpg|
2015/12/img_0226.jpg|
2015/12/img_0228.jpg|
2015/12/img_0227.jpg|
2015/12/img_0221.jpg|
2015/12/img_0229.jpg|
2015/12/img_0222.jpg|
"""),
        },
        {
            "id": "box-tray-board", "title": "Box, tray and cutting board",
            "text": [
                "The small box has a spalted maple top and bottom, with sides from an unknown hardwood "
                "I got from a friend. The tray is acacia with a maple frame. The board is maple with a "
                "natural edge, end grain maple and end grain acacia.",
            ],
            "images": _lines("""
2015/12/image56.jpeg|Small box with spalted maple top
2015/12/image57.jpeg|
2016/01/image53.jpeg|
2016/01/image66.jpeg|
2016/02/img_1622.jpg|
2016/02/image1-1.jpg|
"""),
        },
        {
            "id": "end-table", "title": "End table and night stand",
            "text": [
                "The top is hand scraped and has a copper inlay around the edge. A drawer sits at the "
                "bottom with a shelf above. The shelf has a rotating door that is not visible when "
                "open, and it slides to the end of the cabinet. The top can be removed to reveal "
                "another hidden storage area. It is made from recycled oak, finished with wiped-on "
                "black polystain.",
            ],
            "images": _lines("""
2016/01/img_15201.jpg|End table
2016/01/image51.jpeg|End table
2016/01/image.jpeg|Working on tenons
2016/01/image1.jpeg|Glue still drying
2016/01/image3.jpeg|Partially assembled
2016/01/image31.jpeg|Stained
2016/01/image41.jpeg|
2016/01/image43.jpeg|
2016/01/image441.jpeg|
2016/01/image45.jpeg|
2016/01/img_15211.jpg|
"""),
        },
        {
            "id": "closet", "title": "Closet",
            "text": [
                "This closet is in the new hallway addition. The top doors have the City of Sarajevo "
                "crest carved in. It is made from maple, except the center of the door panel, which is "
                "walnut plywood. The closet is shallow, so all the hangers are on pullout slides made "
                "from drawer slides. The tile work was done a few years earlier as part of a front "
                "porch upgrade.",
            ],
            "images": _lines("""
2015/12/img_08781.jpg|
2016/01/image122.jpeg|
2016/01/image13.jpeg|
2016/01/image12.jpeg|
2015/12/img_09191.jpg|
2015/12/img_09271.jpg|
2016/01/image101.jpeg|
2016/01/image9.jpeg|
2015/12/img_08841.jpg|
2015/12/img_08831.jpg|
2015/12/img_08931.jpg|
2015/12/img_08941.jpg|
"""),
        },
        {
            "id": "serving-tray", "title": "Serving tray",
            "text": [
                "A birthday present for my wife: maple, walnut and cherry in a 3D design with a "
                "Purple Heart frame. The 3D design idea is from mtmwood.com.",
            ],
            "images": _lines("""
2015/12/image22.jpeg|Serving tray
2015/12/image21.jpeg|
2015/12/image20.jpeg|
2015/12/image201.jpeg|
"""),
        },
        {
            "id": "fish-club", "title": "Fish club",
            "text": ["A hardwood carving inspired by Northwest native tribal art, with a seahawk look."],
            "images": _lines("""
2015/12/fishclub.jpg|Fish club
2015/12/fishclub1.jpg|
2015/12/fishclub2.jpg|
2015/12/fishclub3.jpg|
"""),
        },
        {
            "id": "wine-gift-box", "title": "Wine gift box",
            "text": ["Made from mahogany with a hand carved grape motif."],
            "images": _lines("""
2015/12/thumb_dsc_4490_1024.jpg|Wine bottle holder
2015/12/thumb_dsc_4503_1024.jpg|Wine bottle holder
2015/12/thumb_dsc_4492_1024-2.jpg|Wine bottle holder
"""),
        },
        {
            "id": "cutting-boards", "title": "Cutting boards",
            "text": [
                "Some of the cutting boards I made using maple, walnut and cherry. The 3D design "
                "ideas are from mtmwood.com.",
            ],
            "images": _lines("""
2015/12/image3.jpg|
2015/12/image9.jpeg|
2015/12/image7.jpeg|
2015/12/image8.jpeg|
2015/12/thumb_dsc_4511_1024.jpg|Cutting board
2015/12/thumb_dsc_4509_1024.jpg|Cutting board
2015/12/dsc_45132.jpg|Cutting board
2015/12/dsc_5245.jpg|
2015/12/dsc_5251.jpg|
2015/12/dsc_5254.jpg|
2015/12/dsc_5255.jpg|
2015/12/dsc_5258.jpg|
2015/12/dsc_5261.jpg|
2015/12/dsc_5265.jpg|
2015/12/dsc_5266.jpg|
2015/12/dsc_5267.jpg|
2015/12/dsc_5271.jpg|
"""),
        },
    ],
}

YARD = {
    "title": "Yard",
    "intro": ["Structures, ovens and gardens built around the house."],
    "sections": [
        {
            # the original playhouse build (2021), then its addition (2023), in one carousel
            "id": "playhouse", "title": "Playhouse", "text": [],
            "images": _lines("""
2021/04/cd331fa1-746b-49dd-9d86-9950076e7323.jpeg|
2023/11/image-65.png|
2021/04/a36e854c-4606-402a-9fb0-754dc7f3d176.jpeg|
2023/11/image-66.png|
2021/04/60a5fd65-52b9-4a25-ac6a-6d56b8356a32.jpeg|
2023/11/image-67.png|
2021/04/37b47873-a994-49dd-9506-7fc35bc11ad0.jpeg|
2021/05/d6fe00e6-bad5-4503-bc93-d0dc9051b541.jpeg|
2021/05/64592558-ea3b-4635-8ea3-e3c425b4fda9.jpeg|
2023/11/add1.jpg|
2023/11/add2.jpg|
2023/11/add3.jpg|
2023/11/add4.jpg|
2023/11/add5.jpg|
2023/11/add6.jpg|
2023/11/add7.jpg|
2023/11/add8.jpg|
"""),
        },
        {
            "id": "greenhouse", "title": "Greenhouse", "text": [
                "A Shinto temple style greenhouse, built in 2018.",
            ],
            "images": _lines("""
2018/03/5ac25faf-6999-4668-971e-25ca96141d27.jpeg|
2018/03/fb56f27c-51b3-44ca-a101-c497e2a9d94f.jpeg|
2018/03/b40ff461-112d-453d-b474-f2ccb0603303.jpeg|
2018/03/75bad9c0-5421-4602-8518-8e58c2b1098a.jpeg|
2018/03/1fce1e7e-0947-41ba-bdc8-775041f4785e.jpeg|
2018/03/f62c14d0-e17b-4513-b66c-5cb21aafc8ce.jpeg|
2018/03/1ddc3645-8c7a-48bf-908a-b70f2f77b3c1.jpeg|
2018/03/9f258339-0a5b-4d96-944d-1f8fa690571c.jpeg|
2018/04/5e08a6f6-a269-44fd-ab86-031f87891cc8.jpeg|
2018/04/9ce9d18b-7d12-4f56-8033-722f70fe681e.jpeg|
2018/04/212590e2-3d4e-4d2b-858c-3642cca225c2.jpeg|
2018/04/f89e9beb-ec04-486a-887c-3a4d96bbff3a.jpeg|
2018/04/178328fe-8571-4446-8d18-612f904b2159.jpeg|
2018/04/ceba1b9c-c2d5-4dd6-bf94-a31050fd04f5.jpeg|
2018/05/4cf83d17-382c-4578-9589-6605632363b6.jpeg|
2018/05/63aa92ba-fc2d-4f01-8448-5bced8d58811.jpeg|
2018/05/786f18e3-9ced-4c1d-b53a-122b5b77b008.jpeg|
"""),
        },
        {
            "id": "wind-sculpture", "title": "Garden wind sculpture",
            "text": [
                "This was a fun project that changed appearance a few times before it reached this "
                "final look. I will make a few more and maybe combine the elements in a different "
                "way, so the look might change again. It took a few tries to find good materials and "
                "I am still looking for improvements. All the hubs are made from wood, the rods are "
                "aluminum and fiberglass, and there are skateboard bearings pressed into the hubs. "
                "Some aluminum rod ends are threaded for easier adjustment, assembly and replacement.",
            ],
            "images": [],
        },
        {
            "id": "chimney-extension", "title": "Chimney extension for the brick oven", "text": [],
            "images": _lines("""
2015/12/image18.jpeg|
2015/12/image19.jpeg|
2015/12/image181.jpeg|
2015/12/image4.jpg|
"""),
        },
        {
            "id": "reflexology-path", "title": "Reflexology path", "text": [],
            "images": _lines("""
2015/12/img_01581.jpg|
2015/12/image6.jpeg|
"""),
        },
        {
            "id": "new-look", "title": "New look for old landscaping",
            "text": ["The first picture is before. The rest are after."],
            "images": _lines("""
2015/12/img_06271.jpg|Before
2015/12/img_063111.jpg|After
2015/12/img_06331.jpg|After
2015/12/img_06301.jpg|After
"""),
        },
        {
            "id": "brick-oven", "title": "Wood fired brick oven", "text": [],
            "images": _lines("""
2015/12/0241.jpg|The finished oven
2015/12/rkw11.jpg|Oven build
2015/12/rkw2.jpg|Oven build
2015/12/rkw3.jpg|Oven build
2015/12/rkw4.jpg|Oven build
2015/12/rkw5.jpg|Oven build
2015/12/rkw6.jpg|Oven build
2015/12/rkw7.jpg|Oven build
2015/12/rkw8.jpg|Oven build
2015/12/rkw10.jpg|Oven build
2015/12/rkw9.jpg|Oven build
2015/12/rkw111.jpg|Oven build
2015/12/rkw12.jpg|Oven build
2015/12/rkw13.jpg|Oven build
2015/12/rkw14.jpg|Oven build
2015/12/rkw15.jpg|Oven build
2015/12/rkw16.jpg|Oven build
2015/12/rkw17.jpg|Oven build
2015/12/ovendoor.jpg|Oven door
"""),
        },
        {
            "id": "rosemary-fence", "title": "Rosemary support and fence", "text": [],
            "images": _lines("""
2015/12/image17.jpeg|
2016/01/image141.jpeg|
"""),
        },
        {
            "id": "gazebo", "title": "Gazebo", "text": [],
            "images": _lines("""
2015/12/0221.jpg|Gazebo build
2015/12/0251.jpg|Gazebo build
2015/12/0281.jpg|Gazebo build
2015/12/c10.jpg|Gazebo build
"""),
        },
        {
            "id": "trellis", "title": "Trellis", "text": [],
            "images": _lines("""
2015/12/image16.jpeg|
"""),
        },
        {
            "id": "flowers", "title": "Flowers from my garden", "text": [],
            "images": _lines("""
2015/12/dsc_3083.jpg|
2015/12/dsc_3095.jpg|
2015/12/dsc_3097.jpg|
2015/12/dsc_3121.jpg|
2015/12/dsc_3273.jpg|
2015/12/dsc_3954.jpg|
2015/12/dsc_3966.jpg|
2015/12/dsc_0009.jpg|
2015/12/dsc_3299.jpg|
2015/12/dsc_0072.jpg|
2015/12/dsc_0073.jpg|
2015/12/dsc_0079.jpg|
2015/12/dsc_0117.jpg|
"""),
        },
        {
            "id": "pond", "title": "Pond", "text": [],
            "images": _lines("""
2015/12/dsc_0034.jpg|
"""),
        },
    ],
}

WORKSHOP = {
    "title": "Workshop",
    "intro": ["Shop-built tools, jigs and fixtures. Building the tools is half the fun."],
    "sections": [
        {
            "id": "band-saw", "title": "Band saw",
            "text": ["The band saw is in progress. The frame is in clamps, waiting for the glue to dry."],
            "images": _lines("2015/12/sawframe.jpg|Band saw frame in clamps"),
        },
        {
            "id": "box-joint-jig", "title": "Box joint jig",
            "text": ["Idea from Ibuildit.com."],
            "images": _lines("2015/12/image47.jpeg|Box joint jig"),
        },
        {
            "id": "clamping-system", "title": "Clamping system",
            "text": [
                "The clamps slide to accommodate larger panels, and there is support to hold them "
                "almost horizontal while gluing. Everything swings back to the wall for curing, which "
                "saves space in a small shop.",
            ],
            "images": _lines("""
2015/12/image36.jpeg|
2015/12/image38.jpeg|
2015/12/image381.jpeg|
"""),
        },
        {
            "id": "cyclone", "title": "Cyclone dust separator", "text": ["Dust separator build."],
            "images": _lines("""
2015/12/image39.jpeg|Cyclone dust separator
2015/12/image40.jpeg|
2015/12/image401.jpeg|
2015/12/image44.jpeg|
2015/12/image402.jpeg|
2015/12/image441.jpeg|
"""),
        },
        {
            "id": "crosscut-sled", "title": "Crosscut sled",
            "text": [
                "A crosscut sled for my table saw. It has T-tracks for clamping and replaceable "
                "plexiglass inserts to accommodate dado blades.",
            ],
            "images": _lines("""
2015/12/image33.jpeg|
2015/12/image332.jpeg|
2015/12/image331.jpeg|
"""),
        },
        {
            "id": "drum-sander", "title": "Drum sander",
            "text": ["The drum sander is complete and works excellently. Plans are from shigshop.com."],
            "images": _lines("""
2015/12/image29.jpeg|Finished drum sander
2015/12/image251.jpeg|Drum sander build
2015/12/image261.jpeg|Drum sander build
2015/12/image262.jpeg|Drum sander build
2015/12/image25.jpeg|Drum sander build
2015/12/image24.jpeg|Drum sander build
2015/12/image27.jpeg|Drum sander build
2015/12/image301.jpeg|Drum sander build
2015/12/image311.jpeg|Drum sander build
2015/12/image31.jpeg|Drum sander build
"""),
        },
        {
            "id": "paint-booth", "title": "Paint booth",
            "text": [
                "The paint booth is in progress. It will have four spring-loaded roll-up shades as "
                "sides and a duct connecting it to an air cleaner. Everything has to be easy to remove "
                "or set up. The hanging shades can swing either way, and it will be secured to the "
                "ceiling when not in use.",
            ],
            "images": _lines("""
2015/12/image49.jpeg|
2015/12/image48-2.jpeg|
2015/12/image48-1.jpeg|
2015/12/image54.jpeg|
"""),
        },
    ],
}

DESIGN_3D = {
    "title": "3D printing and design",
    "intro": ["Designing in CAD, printing the parts, and finding out what works."],
    "sections": [
        {
            "id": "jurassic-park", "title": "Jurassic Park birthday",
            "text": [
                "For my grandson’s 2nd birthday I created a Jurassic Park installation from different "
                "materials: 3D printed flowers, paper vines and palm trees, silk leaves, cardboard "
                "pillars, a wooden gate, self-adhesive wallpaper and more. I also 3D printed a few "
                "dinosaur bones, a skull and two full T-Rex skeletons.",
                "When the right side door is open, a dinosaur head jumps in front of your face. I "
                "painted flames on thin plastic and put tea candles behind them to work as torches on "
                "the gate pillars. Behind the gate was a play area with more fossils and other "
                "dinosaur toys.",
            ],
            "images": _lines("""
2023/11/image-60.png|
2023/11/image-58.png|
2023/11/image-57.png|
2023/11/3d7.jpg|
2023/11/3d6.jpg|
2023/11/2020d.jpg|
2023/11/3d8.jpg|
"""),
        },
        {
            "id": "ball-blaster", "title": "Ping-pong ball launcher (Ball Blaster 3000)",
            "text": ["The design in CAD, then the printed parts."],
            "images": _lines("""
2023/11/isak-3000-1.jpg|Design
2023/11/isak-3000-4.jpg|Design
2023/11/isak-3000-5.jpg|Design
2023/11/3d22-1.jpg|3D printing
2023/11/3d23-1.jpg|3D printing
2023/11/3d25.jpg|3D printing
"""),
        },
        {
            "id": "successful-failures", "title": "Successful failures", "text": [],
            "images": _lines("""
2023/11/successful-failure-01.jpg|Successful failure
2023/11/succfail.jpg|Successful failure
2023/11/succfail1-3.jpg|Successful failure
"""),
        },
    ],
}

OTHER = {
    "title": "More projects",
    "intro": ["Ship models, carvings, jewelry and a house addition."],
    "sections": [
        {
            "id": "hms-bounty", "title": "HMS Bounty model",
            "text": ["There is still a little bit of rigging left, and the sails."],
            "images": _lines("""
2016/01/dsc_5272.jpg|HMS Bounty model
2016/01/image15.jpeg|
2016/01/image16.jpeg|
2016/01/image17.jpeg|
2016/01/image18.jpeg|
2016/01/image181.jpeg|
2016/01/image182.jpeg|
2016/01/image171.jpeg|
2016/01/image172.jpeg|
2016/01/image19.jpeg|
2016/01/image191.jpeg|
2016/01/image20.jpeg|
2016/01/image201.jpeg|
2015/12/image52.jpeg|HMS Bounty detail
"""),
        },
        {
            "id": "family-crest", "title": "Family crest",
            "text": [
                "Carved from maple that was originally planned for firewood. I cut short boards with "
                "a small chainsaw and dried them for almost a year in paper bags before using one for "
                "the crest. Layout, then starting with the Z because it has three levels. The finished "
                "crest is placed above the brick oven door.",
            ],
            "images": _lines("""
2016/01/image36.jpeg|Family crest
2016/01/image10.jpeg|Layout
2016/01/image11.jpeg|Z was the beginning
2015/12/image.png|Finished crest above the brick oven door
"""),
        },
        {
            "id": "3d-cutting-board", "title": "3D cutting board build",
            "text": ["Having fun with 3D during a cutting board build."],
            "images": _lines("""
2016/01/image26.jpeg|
2016/01/image32.jpeg|
2016/01/image33.jpeg|
2016/01/image34.jpeg|
2016/01/image35.jpeg|
"""),
        },
        {
            "id": "coin-rings", "title": "Coin rings",
            "text": ["Rings made from coins."],
            "images": _lines("""
2016/01/image5.jpeg|Alabama state quarter
2016/01/image71.jpeg|Canadian large cent, from Queen Victoria’s time
2016/01/swiss23.jpg|Swiss two francs
2016/01/swiss13.jpg|Swiss two francs
2016/01/peace11.jpg|Peace dollar, 1923, choice uncirculated silver dollar
2016/01/peace21.jpg|Peace dollar, 1923, choice uncirculated silver dollar
2016/01/image67.jpeg|Chuck E. Cheese coin
2016/01/wasilver1.jpg|Washington State silver quarter
2016/01/wasilver.jpg|Washington State silver quarter
2016/01/fdr1.jpg|Presidents of USA one dollar coin
2016/01/fdr2.jpg|Presidents of USA one dollar coin
2016/01/uli1.jpg|Presidents of USA one dollar coin
2016/01/uli2.jpg|Presidents of USA one dollar coin
2016/01/bf12.jpg|Ben Franklin silver half dollar
2016/01/bf11.jpg|Ben Franklin silver half dollar
"""),
        },
        {
            "id": "hallway-addition", "title": "Hallway addition",
            "text": [
                "This is ten years earlier: the front porch is remodeled. While working on the tile "
                "design I was thinking that one day it would become part of the house.",
                "I got the permit and started building. Considering all the crafts involved, I think I "
                "did a pretty good job. The roof structure was complicated. The components were ordered "
                "from a truss company, but putting it together was like a puzzle, and just lifting it "
                "up by myself was an achievement. I had to learn how to roof valleys and ridges, and "
                "had to cover everything a few times because of rain. I tried to match the existing "
                "facade, stone front and brick side. Brick laying and stone work: thank you, YouTube.",
            ],
            "images": _lines("""
2016/01/image58-1.jpeg|
2016/01/image62.jpeg|
2016/01/image61.jpeg|
2016/01/image61-1.jpeg|
2016/01/img_07851.jpg|
2016/01/img_07841.jpg|
2016/01/img_07981.jpg|
2016/01/img_08001.jpg|
2016/01/img_08031.jpg|
2016/01/img_08021.jpg|
2016/01/img_08241.jpg|
2016/01/img_08261.jpg|
2016/01/img_08661.jpg|
2016/01/img_08201.jpg|
"""),
        },
    ],
}

# ----------------------------------------------------------------------------
# SHOP NEWS
# ----------------------------------------------------------------------------
NEWS_DATE = "November 27, 2023"   # date of the "End of the year edition" post on the old site

NEWS_INTRO = [
    "After a long time, I finally started updating the website. The most significant change is "
    "the gallery, which now shows what I was working on, broken down by year. All pages got some "
    "cosmetic changes, and there are some new pages too. I am bringing all of the content up to "
    "date, so you can see older things I worked on but did not document earlier, and a lot of "
    "new content.",
    "This year was full of activity, including some travel and quite a few art shows. Here is a "
    "quick list of events.",
]

NEWS_EVENTS = [
    ("2023/11/federal.jpg", "Federal Way Annual Art Show",
     "This was the first year, and I plan to participate in the future."),
    ("2023/11/cityhall.jpg", "Normandy Park City Hall exhibit",
     "A three-month commitment. I sold a few paintings, met quite a few cool young people, and "
     "would like to do it again with a new collection."),
    ("2023/11/cove.jpg", "Artists United Annual Cove Art Show and Sale",
     "Lots of work, but the most fun event of the year. I sold some paintings."),
    ("2023/11/seatac.jpg", "City of SeaTac Art Show",
     "One of my paintings was the winner, and the City of SeaTac purchased it."),
    ("2023/11/stfran.jpg", "Parish Bazaar at St. Francis Church",
     "A first for me. Nice people and an interesting event. I sold some paintings and might "
     "participate again."),
    ("2023/11/vision.jpg", "Vision 2024, the annual Burien arts event",
     "It is always fun, and it raises funds for schools’ art programs. I sold 7 of my 8 panels "
     "and donated the last one."),
]

NEWS_POSTS = [
    {
        "id": "coming-soon-2026-12", "date": "December 17, 2026", "title": "New 2024 and 2025 art coming soon!",
        "text": [
            "I have been busy in the studio and the shop. New paintings, collages, mixed media pieces and "
            "woodworking projects from 2024 and 2025 are on their way to the website. Check back soon!",
        ],
        "images": [],
    },
    {
        "id": "new-paintings-2023-03", "date": "March 19, 2023", "title": "New paintings",
        "text": [],
        "images": _lines("""
2023/03/9be03155-2f06-443c-a7ff-02868bbb20b9.jpeg|“Night Patrol”, India ink and watercolor
2023/03/92a0a8d3-31ed-484a-bfb6-861d539b7693.jpeg|“Bubble Trouble”, watercolor on Yupo paper
2023/03/bcaae3f0-ebc0-4a84-8c33-c02539fec225.jpeg|“Out From The Fog”, walnut ink
2023/03/64115638-9349-43f0-8d16-a405849d7d9c.jpeg|“Archer”, linocut print
2023/03/18751816-9364-4054-8b66-5123a03b8d65.jpeg|“Unruly Dwarfs”, watercolored print
2023/03/d309441c-c8e0-4818-8255-0daae0d78f31.jpeg|“Valentines”, mixed media: watercolor, acrylic, pressed flowers, batik printed heart and gel medium
2023/03/28af65c2-fe87-4556-a929-33b9b667f35e.jpeg|“Ocean Shores”, watercolor
2023/03/e931f763-f178-40a7-ac8a-6e9238504d5a.jpeg|“Luna”, linocut print
2023/03/5af73ec4-e8ee-4abb-af84-ef7ccde50584.jpeg|“Courtyard Gate”, watercolor
2023/03/dc328e4f-66f0-451b-acbb-c325bb6ee492.jpeg|“Unexpected Flowers #1”, still in work, watercolor on Yupo paper
2023/03/fb6544e3-f9e4-4fd4-bbdc-e09ef49ca4eb.jpeg|“Unexpected Flowers #2”, still in work
2023/03/236e550a-eef4-42ed-b329-5b86711d6414.jpeg|“Courtyard Gate”, detail
2023/03/b47a5029-bc26-4a8d-a3a7-9081c22f09ca.jpeg|“Snowstorm Snowman”, watercolor on Yupo paper
2023/03/e03dffbf-dd99-412d-931e-c86799493003.jpeg|“Courtyard Gate”, watercolor on paper
2023/03/fc516507-167e-491c-add7-88736d73bb23.jpeg|“End Of The Journey”, watercolor on Yupo paper
2023/03/38803b56-1f68-4927-8e68-4fc66c878a02.jpeg|“Playtime”, watercolor on Yupo paper
2023/03/191ab0fe-efa4-48f2-9883-97025bd9a6c1.jpeg|“From The Deep”, watercolor on Yupo paper
2023/03/c9455dba-a284-4ee7-ae26-fbdd1cb3ed0a.jpeg|Photograph “3D Watercolor”
2023/03/36505397-f3d1-46b4-9181-dc038316032b.jpeg|“Blue Freeze”, mixed media: watercolor, acrylic, ink and gel medium
2023/03/07df5cd1-05df-47cf-9cfc-c16cf99ab8ea.jpeg|Photograph “Hana”
2023/03/image.jpg|“Natural Existence”, watercolor on Yupo paper
"""),
    },
    {
        "id": "new-paintings-2022-11", "date": "November 7, 2022", "title": "Lighthouses and Vision 2022",
        "text": [
            "Watercolor, 26×30. Lighthouses in the Highline Heritage Museum, and three more.",
            "Burien gala, Vision 2022: nine wood panels, 8×8. Top row, Crazy Daisies, watercolor and "
            "ink. Middle row, Blue Freeze, watercolor. Bottom row, Third Moon Rising, watercolor on Yupo.",
        ],
        "images": _lines("""
2022/11/cf9cf213-fef6-495d-8ca3-1e5ea9793b6c.jpeg|Lighthouse, watercolor, 26×30
2022/11/daa864f0-5d0b-4334-8997-07412ec8ea2f.jpeg|
2022/11/ceaa3718-b93d-403b-b378-fe7ec20556f7.jpeg|
2022/11/04865685-702f-4d49-8430-456c4cd95c86.jpeg|
2022/11/e6babc1f-3e33-42ca-a912-42f642436dd5.jpeg|Vision 2022 panels
"""),
    },
    {
        "id": "new-paintings-2022-10", "date": "October 30, 2022", "title": "New paintings and the Annual Cove Show",
        "text": [],
        "images": _lines("""
2022/10/18c987c1-1295-44d9-afa1-57812adf9ed0.jpeg|Yaquina Head Lighthouse, Oregon, watercolor, 10×10
2022/10/3ea3fed8-65dc-4c28-8bab-f1cf6773df03.jpeg|“Aztec Sun”, watercolor on Yupo
2022/10/19c63b60-dffb-4ab4-bfa9-94312ea05030.jpeg|“Natural Look”, watercolor on Yupo
2022/10/e86b958e-7442-4b61-804f-9eb3332ea2af.jpeg|“42”, watercolor on Yupo
2022/10/49a95df1-5a28-4a19-871a-7b76253e22b6.jpeg|Annual Cove Show 2022
"""),
    },
    {
        "id": "pirate-ship", "date": "December 28, 2021", "title": "Pirate ship build",
        "text": ["A birthday surprise for my grandson."],
        "images": _lines("""
2021/12/57b0151d-5726-42e0-8c38-76dbe58afacc-edited.jpeg|Halfway through, in the garage
2021/12/2b6ba8d3-00c0-4440-b484-14dd75e4d654-edited.jpeg|Completed and installed
2021/12/1d4b3cb4-1993-458d-b54a-27a392958b81-edited.jpeg|
2021/12/b0c9772c-4caa-4159-b048-d4a5b8c18b7b-edited.jpeg|
2021/12/ae22ea6b-2789-4fcc-80bf-0bd9c678069b-edited.jpeg|
"""),
    },
    {
        "id": "daisies", "date": "December 28, 2021", "title": "Fun with daisies",
        "text": ["Watercolor and ink."],
        "images": _lines("""
2021/12/8db02851-e8b0-428d-a625-e844bb240054.jpeg|
2021/12/f6f0ac2f-3752-4f17-8b7f-be7e7297f93d.jpeg|
2021/12/5d18dca9-ecb5-4c1a-8caa-642c78f05901.jpeg|
"""),
    },
    {
        "id": "new-paintings-2021-12", "date": "December 28, 2021", "title": "New paintings",
        "text": [],
        "images": _lines("""
2021/12/64b50268-953a-4c43-a8e5-936e649ccd43.jpeg|“Fall Colors”, watercolor
2021/12/bb1e0d7d-9848-4973-a891-811d83b81e81.jpeg|“Missing Leprechaun”, watercolor and ink
2021/12/e750622b-fc6a-47e3-96c6-8740361dc73a.jpeg|“Rialto Beach”, Olympic National Park, watercolor
2021/12/b062cf8c-71d9-46c4-9f26-4efa8b36a5db.jpeg|“Blue Jay”, watercolor and ink
2021/12/bbac2f0f-584a-4edc-be53-a3dd9a3154a7.jpeg|“Leaf Season #1”, watercolor
2021/12/67eb51e9-53cf-48b8-861c-5a30d77cfba6.jpeg|“Leaf Season #2”, watercolor
2021/12/b288c001-1726-408a-991c-74d5f158871b.jpeg|“Leaf Season #3”, watercolor
"""),
    },
]
