"""
generate_avatars.py
Generates 13 crisp, charming, stylized cartoon avatar PNGs (1024x1024)
for the remaining characters M through Y to complete all 25 letters:
Mara, Noah, Owen, Priya, Quinn, Roy, Sophia, Tom, Uma, Victor, Wendy, Xander, Yara.
"""

from PIL import Image, ImageDraw
import math
import os

OUTPUT_DIR = "frontend/public/avatars"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Helper for drawing antialiased shapes
def make_canvas(bg_color):
    # 2048x2048 canvas for 2x supersampling
    img = Image.new("RGBA", (2048, 2048), bg_color)
    draw = ImageDraw.Draw(img)
    return img, draw

def save_avatar(img, filename):
    out = img.resize((1024, 1024), Image.Resampling.LANCZOS)
    out.convert("RGB").save(os.path.join(OUTPUT_DIR, filename), "PNG")
    print(f"Generated {filename}")

def draw_circle(draw, center, radius, fill, outline=None, width=1):
    cx, cy = center
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=fill, outline=outline, width=width)

def draw_rounded_rect(draw, bbox, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(bbox, radius=radius, fill=fill, outline=outline, width=width)

# 13. Mara - Female Astronaut (Teal / Cosmic, Sleek space collar)
def gen_mara():
    img, draw = make_canvas("#ccfbf1") # Soft pastel teal
    # Outer circle badge frame
    draw_circle(draw, (1024, 1024), 940, fill="#134e4a")
    draw_circle(draw, (1024, 1024), 920, fill="#f0fdfa")

    # Space suit shoulders
    draw.pieslice([400, 1100, 1648, 2300], 180, 360, fill="#e2e8f0")
    draw.pieslice([420, 1120, 1628, 2280], 180, 360, fill="#f8fafc")
    # Suit collar ring
    draw_rounded_rect(draw, [760, 1260, 1288, 1420], radius=50, fill="#cbd5e1", outline="#0d9488", width=16)

    # Face & Neck
    draw_rounded_rect(draw, [920, 1060, 1128, 1300], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 880), 320, fill="#fcd34d") # warm skin
    draw_circle(draw, (1024, 870), 300, fill="#ffedd5")

    # Dark hair with space ponytail
    draw.pieslice([710, 560, 1338, 1080], 180, 360, fill="#1e293b")
    draw_circle(draw, (730, 850), 100, fill="#1e293b")
    draw_circle(draw, (1318, 850), 100, fill="#1e293b")

    # Eyes & confident smile
    draw_circle(draw, (900, 860), 32, fill="#0f172a")
    draw_circle(draw, (1148, 860), 32, fill="#0f172a")
    draw_circle(draw, (910, 850), 10, fill="#ffffff")
    draw_circle(draw, (1158, 850), 10, fill="#ffffff")
    draw.arc([944, 920, 1104, 1020], 0, 180, fill="#b45309", width=18)

    # Communications headset
    draw_rounded_rect(draw, [690, 800, 750, 960], radius=25, fill="#0d9488")
    draw.line([750, 920, 880, 960], fill="#0f766e", width=14)
    draw_circle(draw, (880, 960), 22, fill="#14b8a6")
    save_avatar(img, "mara.png")

# 14. Noah - Male Clerk (Sky blue, Glasses & Tie)
def gen_noah():
    img, draw = make_canvas("#e0f2fe")
    draw_circle(draw, (1024, 1024), 940, fill="#0369a1")
    draw_circle(draw, (1024, 1024), 920, fill="#f8fafc")

    # Shirt & Tie
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#bae6fd")
    # Collar
    draw.polygon([(1024, 1350), (840, 1140), (1024, 1220)], fill="#ffffff")
    draw.polygon([(1024, 1350), (1208, 1140), (1024, 1220)], fill="#f1f5f9")
    # Red patterned necktie
    draw.polygon([(984, 1220), (1064, 1220), (1084, 1600), (1024, 1720), (964, 1600)], fill="#e11d48")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 290, fill="#ffedd5")

    # Neat brown haircut
    draw_rounded_rect(draw, [740, 560, 1308, 800], radius=80, fill="#451a03")
    draw_circle(draw, (1024, 660), 260, fill="#78350f")

    # Stylish black glasses
    draw_rounded_rect(draw, [820, 790, 980, 910], radius=35, fill=None, outline="#0f172a", width=22)
    draw_rounded_rect(draw, [1068, 790, 1228, 910], radius=35, fill=None, outline="#0f172a", width=22)
    draw.line([980, 850, 1068, 850], fill="#0f172a", width=20)

    # Eyes & Smile
    draw_circle(draw, (900, 850), 26, fill="#0f172a")
    draw_circle(draw, (1148, 850), 26, fill="#0f172a")
    draw.arc([944, 920, 1104, 1000], 0, 180, fill="#9a3412", width=16)

    # Pencil behind right ear
    draw.polygon([(1220, 720), (1280, 640), (1310, 660), (1250, 740)], fill="#f59e0b")
    save_avatar(img, "noah.png")

# 15. Owen - Male Clerk (Warm Peach, Headset & Lanyard)
def gen_owen():
    img, draw = make_canvas("#ffedd5")
    draw_circle(draw, (1024, 1024), 940, fill="#c2410c")
    draw_circle(draw, (1024, 1024), 920, fill="#fffaf5")

    # Orange/Amber Polo Shirt
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#ea580c")
    # Lanyard
    draw.line([900, 1200, 1000, 1600], fill="#0284c7", width=20)
    draw.line([1148, 1200, 1048, 1600], fill="#0284c7", width=20)
    draw_rounded_rect(draw, [964, 1580, 1084, 1750], radius=15, fill="#ffffff", outline="#64748b", width=8)

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 290, fill="#ffedd5")

    # Short spiky hair
    draw.pieslice([740, 560, 1308, 920], 180, 360, fill="#1c1917")

    # Friendly eyes & bright smile
    draw_circle(draw, (910, 850), 30, fill="#1c1917")
    draw_circle(draw, (1138, 850), 30, fill="#1c1917")
    draw_circle(draw, (920, 840), 10, fill="#ffffff")
    draw_circle(draw, (1148, 840), 10, fill="#ffffff")
    draw.arc([930, 900, 1118, 1030], 0, 180, fill="#9a3412", width=20)

    # Customer Support Headset
    draw.arc([750, 580, 1298, 980], 170, 370, fill="#475569", width=26)
    draw_rounded_rect(draw, [710, 780, 770, 920], radius=25, fill="#0f172a")
    draw.line([740, 890, 870, 960], fill="#0f172a", width=14)
    draw_circle(draw, (870, 960), 20, fill="#ef4444")
    save_avatar(img, "owen.png")

# 16. Priya - Female Farmer (Sage Green, Braid & Gardening apron)
def gen_priya():
    img, draw = make_canvas("#dcfce7")
    draw_circle(draw, (1024, 1024), 940, fill="#15803d")
    draw_circle(draw, (1024, 1024), 920, fill="#f0fdf4")

    # Green Overalls
    draw.pieslice([440, 1160, 1608, 2300], 180, 360, fill="#166534")
    # Yellow shirt under
    draw.pieslice([540, 1160, 1508, 2000], 180, 360, fill="#fde047")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#d97706")
    draw_circle(draw, (1024, 850), 280, fill="#f59e0b") # warm brown skin

    # Braided black hair
    draw_circle(draw, (1024, 680), 290, fill="#18181b")
    draw_circle(draw, (770, 1020), 80, fill="#18181b")
    draw_circle(draw, (760, 1140), 70, fill="#18181b")

    # Wide woven sunhat
    draw.ellipse([640, 520, 1408, 760], fill="#fef08a", outline="#ca8a04", width=16)
    draw_rounded_rect(draw, [820, 420, 1228, 620], radius=80, fill="#fde047")
    draw_rounded_rect(draw, [820, 580, 1228, 620], radius=10, fill="#15803d")

    # Gentle eyes & smile
    draw_circle(draw, (910, 850), 28, fill="#18181b")
    draw_circle(draw, (1138, 850), 28, fill="#18181b")
    draw.arc([940, 900, 1108, 1000], 0, 180, fill="#78350f", width=18)
    save_avatar(img, "priya.png")

# 17. Quinn - Female Doctor (Aqua, Mint scrubs, Stethoscope)
def gen_quinn():
    img, draw = make_canvas("#ccfbf1")
    draw_circle(draw, (1024, 1024), 940, fill="#0f766e")
    draw_circle(draw, (1024, 1024), 920, fill="#f0fdfa")

    # Mint Doctor Scrubs
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#2dd4bf")
    draw.polygon([(1024, 1340), (900, 1150), (1148, 1150)], fill="#14b8a6")

    # Stethoscope
    draw.arc([780, 1060, 1268, 1500], 0, 180, fill="#0f172a", width=22)
    draw_circle(draw, (1024, 1500), 40, fill="#94a3b8", outline="#0f172a", width=8)

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 280, fill="#ffedd5")

    # Auburn tied-back hair
    draw_circle(draw, (1024, 660), 270, fill="#7c2d12")
    draw_circle(draw, (770, 780), 90, fill="#7c2d12")
    draw_circle(draw, (1278, 780), 90, fill="#7c2d12")

    # Thin cat-eye glasses
    draw_rounded_rect(draw, [830, 800, 970, 890], radius=25, fill=None, outline="#0d9488", width=18)
    draw_rounded_rect(draw, [1078, 800, 1218, 890], radius=25, fill=None, outline="#0d9488", width=18)
    draw.line([970, 845, 1078, 845], fill="#0d9488", width=16)

    # Eyes & Warm Smile
    draw_circle(draw, (900, 845), 24, fill="#0f172a")
    draw_circle(draw, (1148, 845), 24, fill="#0f172a")
    draw.arc([944, 915, 1104, 995], 0, 180, fill="#9a3412", width=16)
    save_avatar(img, "quinn.png")

# 18. Roy - Male Guard (Steel Blue, Beret & Radio)
def gen_roy():
    img, draw = make_canvas("#e2e8f0")
    draw_circle(draw, (1024, 1024), 940, fill="#1e3a8a")
    draw_circle(draw, (1024, 1024), 920, fill="#f8fafc")

    # Navy security tactical uniform
    draw.pieslice([420, 1150, 1628, 2300], 180, 360, fill="#1e293b")
    # Golden star shield badge
    draw_rounded_rect(draw, [760, 1260, 880, 1400], radius=25, fill="#f59e0b", outline="#b45309", width=10)

    # Face & Strong chin
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 870), 280, fill="#ffedd5")

    # Dark Military Beret
    draw.pieslice([720, 520, 1348, 920], 170, 370, fill="#0f172a")
    draw_circle(draw, (860, 680), 40, fill="#f59e0b") # Gold emblem

    # Confident eyes & mustache
    draw_circle(draw, (910, 860), 28, fill="#0f172a")
    draw_circle(draw, (1138, 860), 28, fill="#0f172a")
    # Classic neat mustache
    draw_rounded_rect(draw, [940, 920, 1108, 960], radius=15, fill="#334155")
    draw.arc([960, 950, 1088, 1010], 0, 180, fill="#9a3412", width=14)

    # Radio shoulder mic
    draw_rounded_rect(draw, [1220, 1180, 1340, 1340], radius=20, fill="#334155")
    draw.line([1280, 1180, 1280, 1100], fill="#0f172a", width=12)
    save_avatar(img, "roy.png")

# 19. Sophia - Female Doctor (Seafoam, Scrub Cap & Glasses)
def gen_sophia():
    img, draw = make_canvas("#ccfbf1")
    draw_circle(draw, (1024, 1024), 940, fill="#047857")
    draw_circle(draw, (1024, 1024), 920, fill="#f0fdf4")

    # White Lab Coat over surgical scrubs
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#ffffff")
    draw.polygon([(1024, 1360), (920, 1150), (1128, 1150)], fill="#059669")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 280, fill="#ffedd5")

    # Teal Surgical Scrub Cap
    draw_rounded_rect(draw, [740, 520, 1308, 790], radius=70, fill="#059669")
    draw_circle(draw, (1024, 620), 260, fill="#10b981")
    # Red Cross on cap
    draw_rounded_rect(draw, [1004, 580, 1044, 660], radius=8, fill="#ffffff")
    draw_rounded_rect(draw, [984, 600, 1064, 640], radius=8, fill="#ffffff")

    # Kind spectacles
    draw_rounded_rect(draw, [830, 800, 970, 890], radius=30, fill=None, outline="#475569", width=16)
    draw_rounded_rect(draw, [1078, 800, 1218, 890], radius=30, fill=None, outline="#475569", width=16)
    draw.line([970, 845, 1078, 845], fill="#475569", width=16)

    # Eyes & smile
    draw_circle(draw, (900, 845), 24, fill="#0f172a")
    draw_circle(draw, (1148, 845), 24, fill="#0f172a")
    draw.arc([940, 915, 1108, 995], 0, 180, fill="#9a3412", width=16)
    save_avatar(img, "sophia.png")

# 20. Tom - Male Lawyer (Gold / Slate, Sharp Suit & Tie)
def gen_tom():
    img, draw = make_canvas("#fef3c7")
    draw_circle(draw, (1024, 1024), 940, fill="#b45309")
    draw_circle(draw, (1024, 1024), 920, fill="#fffbeb")

    # Charcoal Tailored Suit
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#1e293b")
    # White dress shirt V
    draw.polygon([(1024, 1380), (880, 1150), (1168, 1150)], fill="#ffffff")
    # Gold / Burgundy Silk Tie
    draw.polygon([(990, 1200), (1058, 1200), (1074, 1650), (1024, 1750), (974, 1650)], fill="#b91c1c")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 280, fill="#ffedd5")

    # Groomed brown hairstyle with side part
    draw_rounded_rect(draw, [760, 560, 1288, 800], radius=70, fill="#292524")
    draw_circle(draw, (1024, 650), 250, fill="#44403c")

    # Confident sharp eyes & smile
    draw_circle(draw, (910, 850), 28, fill="#0f172a")
    draw_circle(draw, (1138, 850), 28, fill="#0f172a")
    draw_circle(draw, (920, 840), 10, fill="#ffffff")
    draw_circle(draw, (1148, 840), 10, fill="#ffffff")
    draw.arc([940, 910, 1108, 1010], 0, 180, fill="#9a3412", width=18)
    save_avatar(img, "tom.png")

# 21. Uma - Female Astronaut (Indigo / High-tech suit)
def gen_uma():
    img, draw = make_canvas("#e0e7ff")
    draw_circle(draw, (1024, 1024), 940, fill="#3730a3")
    draw_circle(draw, (1024, 1024), 920, fill="#eef2ff")

    # Futuristic space suit
    draw.pieslice([420, 1150, 1628, 2300], 180, 360, fill="#312e81")
    # Glowing collar
    draw_rounded_rect(draw, [740, 1260, 1308, 1420], radius=50, fill="#6366f1", outline="#818cf8", width=14)

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 860), 280, fill="#ffedd5")

    # Sleek dark bob haircut
    draw_circle(draw, (1024, 680), 290, fill="#0f172a")
    draw_circle(draw, (770, 880), 100, fill="#0f172a")
    draw_circle(draw, (1278, 880), 100, fill="#0f172a")

    # Glowing visor halo
    draw.arc([710, 580, 1338, 1140], 190, 350, fill="#818cf8", width=22)

    # Bright eyes & adventurous smile
    draw_circle(draw, (910, 860), 28, fill="#312e81")
    draw_circle(draw, (1138, 860), 28, fill="#312e81")
    draw_circle(draw, (920, 850), 10, fill="#ffffff")
    draw_circle(draw, (1148, 850), 10, fill="#ffffff")
    draw.arc([940, 915, 1108, 1005], 0, 180, fill="#9a3412", width=18)
    save_avatar(img, "uma.png")

# 22. Victor - Male Lawyer (Distinguished silver hair, formal robe)
def gen_victor():
    img, draw = make_canvas("#f1f5f9")
    draw_circle(draw, (1024, 1024), 940, fill="#334155")
    draw_circle(draw, (1024, 1024), 920, fill="#ffffff")

    # Formal Court Robes / Black Suit
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#0f172a")
    # Court neck jabot / white collar
    draw_rounded_rect(draw, [960, 1200, 1088, 1420], radius=20, fill="#f8fafc", outline="#cbd5e1", width=8)

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 850), 280, fill="#ffedd5")

    # Distinguished Silver Hair
    draw_rounded_rect(draw, [750, 560, 1298, 780], radius=70, fill="#94a3b8")
    draw_circle(draw, (1024, 650), 250, fill="#cbd5e1")

    # Wireframe glasses
    draw_circle(draw, (900, 845), 65, fill=None, outline="#b45309", width=14)
    draw_circle(draw, (1148, 845), 65, fill=None, outline="#b45309", width=14)
    draw.line([965, 845, 1083, 845], fill="#b45309", width=14)

    # Wise eyes & friendly elder smile
    draw_circle(draw, (900, 845), 24, fill="#1e293b")
    draw_circle(draw, (1148, 845), 24, fill="#1e293b")
    draw.arc([940, 910, 1108, 990], 0, 180, fill="#9a3412", width=16)
    save_avatar(img, "victor.png")

# 23. Wendy - Female Detective (Plum, Fedora & Notebook)
def gen_wendy():
    img, draw = make_canvas("#fae8ff")
    draw_circle(draw, (1024, 1024), 940, fill="#86198f")
    draw_circle(draw, (1024, 1024), 920, fill="#fdf4ff")

    # Detective Trenchcoat
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#701a75")
    # Popped collar
    draw.polygon([(820, 1100), (960, 1280), (840, 1340)], fill="#86198f")
    draw.polygon([(1228, 1100), (1088, 1280), (1208, 1340)], fill="#86198f")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 860), 280, fill="#ffedd5")

    # Stylish purple-tint fedora hat
    draw.ellipse([640, 580, 1408, 760], fill="#581c87", outline="#3b0764", width=14)
    draw_rounded_rect(draw, [800, 420, 1248, 640], radius=60, fill="#701a75")
    draw_rounded_rect(draw, [800, 600, 1248, 640], radius=10, fill="#facc15") # Gold ribbon band

    # Keen sharp eyes & sly investigative smirk
    draw_circle(draw, (910, 860), 28, fill="#3b0764")
    draw_circle(draw, (1138, 860), 28, fill="#3b0764")
    draw_circle(draw, (920, 850), 10, fill="#ffffff")
    draw_circle(draw, (1148, 850), 10, fill="#ffffff")
    draw.arc([940, 915, 1118, 995], 0, 170, fill="#86198f", width=18)
    save_avatar(img, "wendy.png")

# 24. Xander - Male Guard (Slate, Watchman Beanie & Vest)
def gen_xander():
    img, draw = make_canvas("#f1f5f9")
    draw_circle(draw, (1024, 1024), 940, fill="#0f172a")
    draw_circle(draw, (1024, 1024), 920, fill="#ffffff")

    # Heavy nightwatch vest
    draw.pieslice([420, 1150, 1628, 2300], 180, 360, fill="#1e293b")
    # Neon safety stripes
    draw.line([640, 1340, 1408, 1340], fill="#facc15", width=24)

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 870), 280, fill="#ffedd5")

    # Dark knit watchman beanie
    draw_rounded_rect(draw, [760, 520, 1288, 780], radius=80, fill="#0f172a")
    draw_rounded_rect(draw, [740, 720, 1308, 790], radius=30, fill="#334155")

    # Rugged eyes & sturdy beard
    draw_circle(draw, (910, 860), 28, fill="#0f172a")
    draw_circle(draw, (1138, 860), 28, fill="#0f172a")
    # Stubble / short beard
    draw.pieslice([840, 900, 1208, 1150], 0, 180, fill="#475569")
    draw_rounded_rect(draw, [940, 930, 1108, 960], radius=10, fill="#ffedd5")
    save_avatar(img, "xander.png")

# 25. Yara - Female Cook (Coral / Baker Bandana)
def gen_yara():
    img, draw = make_canvas("#ffe4e6")
    draw_circle(draw, (1024, 1024), 940, fill="#e11d48")
    draw_circle(draw, (1024, 1024), 920, fill="#fff1f2")

    # White chef uniform with red buttons
    draw.pieslice([440, 1150, 1608, 2300], 180, 360, fill="#ffffff")
    draw.line([1024, 1150, 1024, 1750], fill="#e2e8f0", width=10)
    draw_circle(draw, (980, 1350), 18, fill="#e11d48")
    draw_circle(draw, (980, 1500), 18, fill="#e11d48")

    # Face
    draw_rounded_rect(draw, [920, 1040, 1128, 1260], radius=40, fill="#fed7aa")
    draw_circle(draw, (1024, 860), 280, fill="#ffedd5")

    # Cheerful Baker Bandana
    draw_rounded_rect(draw, [740, 560, 1308, 780], radius=70, fill="#fb7185")
    draw_circle(draw, (1024, 600), 240, fill="#f43f5e")

    # Bright smiling eyes & joyful grin
    draw_circle(draw, (910, 860), 28, fill="#0f172a")
    draw_circle(draw, (1138, 860), 28, fill="#0f172a")
    draw_circle(draw, (920, 850), 10, fill="#ffffff")
    draw_circle(draw, (1148, 850), 10, fill="#ffffff")
    draw.arc([930, 910, 1118, 1020], 0, 180, fill="#be123c", width=20)
    save_avatar(img, "yara.png")

if __name__ == "__main__":
    gen_mara()
    gen_noah()
    gen_owen()
    gen_priya()
    gen_quinn()
    gen_roy()
    gen_sophia()
    gen_tom()
    gen_uma()
    gen_victor()
    gen_wendy()
    gen_xander()
    gen_yara()
    print("All 13 remaining avatars successfully created!")
