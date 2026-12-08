# Eenmalig, handmatig uit te voeren script (eis 6.10: een handmatige generatie volstaat).
# Vereisten (in een venv op game01): pip install anvil-parser2 Pillow
#
# Herbruiken (nieuwe momentopname):
#   1. sudo docker cp minecraft:/data/world/dimensions/minecraft/overworld/region <REGIO_DIR>
#   2. <venv>/bin/python generate_map.py
#
# Methode (decisions-log #27): leest de Anvil-regionbestanden (.mca) rechtstreeks via de ingebouwde
# WORLD_SURFACE-heightmap (negeert grotten, geen trage per-blok scan nodig), en genereert een statische PNG
# van enkel de effectief gegenereerde (verkende) zone. Geen serverplugin (vanilla, geen mods, decisions #21),
# geen continu renderproces.

import time
import anvil
from PIL import Image

REGIO_DIR = "/home/bram/game01/world-map/region-snapshot"
MIN_BUILD_HEIGHT = -64

KLEUREN = {
    "grass_block": (86, 149, 69), "short_grass": (96, 161, 77), "tall_grass": (96, 161, 77),
    "fern": (80, 140, 70), "oak_leaves": (60, 110, 55), "spruce_leaves": (45, 90, 55),
    "birch_leaves": (110, 150, 75), "leaf_litter": (110, 90, 55), "dandelion": (200, 190, 60),
    "poppy": (190, 60, 60), "wildflowers": (170, 150, 90), "dirt": (134, 96, 67),
    "coarse_dirt": (120, 85, 60), "podzol": (90, 65, 45), "stone": (128, 128, 128),
    "andesite": (136, 136, 136), "granite": (150, 110, 95), "diorite": (190, 190, 190),
    "sand": (219, 207, 163), "red_sand": (190, 110, 60), "sandstone": (219, 207, 163),
    "gravel": (136, 126, 120), "water": (62, 110, 185), "ice": (160, 200, 230),
    "snow": (240, 240, 250), "snow_block": (240, 240, 250), "clay": (160, 166, 173),
    "oak_log": (102, 81, 48), "oak_planks": (160, 130, 80), "cobblestone": (120, 120, 120),
    "mossy_cobblestone": (100, 120, 100), "tuff": (105, 105, 100), "deepslate": (70, 70, 72),
    "coal_ore": (60, 60, 60), "iron_ore": (170, 150, 130), "mud": (80, 70, 60),
    "mangrove_roots": (90, 70, 55), "moss_block": (90, 130, 60),
    "azure_bluet": (190, 200, 190), "birch_log": (205, 198, 175), "brown_mushroom": (150, 100, 70),
    "bush": (70, 120, 60), "cornflower": (100, 120, 190), "lava": (216, 100, 10),
    "lilac": (170, 120, 170), "rose_bush": (180, 70, 90), "seagrass": (40, 120, 90),
    "tall_seagrass": (40, 120, 90), "vine": (60, 100, 50),
}
DEFAULT_KLEUR = (255, 0, 255)  # onbekend/niet gemapt blok: opvallend magenta, zodat het opvalt

def decode_9bit(long_array, aantal=256):
    waarden = []
    for l in long_array:
        l = l & 0xFFFFFFFFFFFFFFFF
        for i in range(7):
            waarden.append((l >> (9 * i)) & 0x1FF)
            if len(waarden) >= aantal:
                return waarden
    return waarden

onbekende_blokken = set()

def kleur_voor(block_id):
    if block_id in KLEUREN:
        return KLEUREN[block_id]
    onbekende_blokken.add(block_id)
    return DEFAULT_KLEUR

# Wereld loopt van -512 t.e.m. 511 op beide assen (chunks -32..31), regions -1/0 x -1/0
img_size = 1024
offset = 512  # wereld-x/z -512 -> pixel 0
img = Image.new("RGBA", (img_size, img_size), (0, 0, 0, 0))  # transparant = niet gegenereerd
pixels = img.load()

start = time.time()
verwerkte_chunks = 0
overgeslagen_chunks = 0

for region_cx in (-1, 0):
    for region_cz in (-1, 0):
        pad = f"{REGIO_DIR}/r.{region_cx}.{region_cz}.mca"
        region = anvil.Region.from_file(pad)
        for lcx in range(32):
            for lcz in range(32):
                try:
                    chunk = anvil.Chunk.from_region(region, lcx, lcz)
                except Exception:
                    overgeslagen_chunks += 1
                    continue
                status = chunk.data.get("Status")
                if status is not None and "full" not in str(status):
                    overgeslagen_chunks += 1
                    continue
                if "Heightmaps" not in chunk.data or "WORLD_SURFACE" not in chunk.data["Heightmaps"]:
                    overgeslagen_chunks += 1
                    continue
                hoogtes = decode_9bit(chunk.data["Heightmaps"]["WORLD_SURFACE"])
                if len(hoogtes) < 256:
                    overgeslagen_chunks += 1
                    continue
                chunk_wereld_x = chunk.x * 16
                chunk_wereld_z = chunk.z * 16
                for idx, raw in enumerate(hoogtes):
                    lx = idx % 16
                    lz = idx // 16
                    y_blok = raw + MIN_BUILD_HEIGHT - 1
                    try:
                        block = chunk.get_block(lx, y_blok, lz)
                        block_id = block.id
                    except Exception:
                        block_id = None
                    kleur = kleur_voor(block_id) if block_id else (0, 0, 0, 0)
                    px = chunk_wereld_x + lx + offset
                    pz = chunk_wereld_z + lz + offset
                    if 0 <= px < img_size and 0 <= pz < img_size:
                        r, g, b = kleur[:3]
                        pixels[px, pz] = (r, g, b, 255)
                verwerkte_chunks += 1

elapsed = time.time() - start
print(f"Klaar in {elapsed:.1f}s. Verwerkte chunks: {verwerkte_chunks}, overgeslagen (niet gegenereerd): {overgeslagen_chunks}")
print("Onbekende/niet-gemapte bloktypes:", sorted(onbekende_blokken))

bbox = img.getbbox()
print("Bounding box van effectief verkende zone (pixels):", bbox)
if bbox:
    img_crop = img.crop(bbox).convert("RGB")
    img_crop.save("/home/bram/game01/world-map/public/kaart.png")
    print("Opgeslagen als /home/bram/game01/world-map/public/kaart.png, afmetingen:", img_crop.size)
else:
    print("Geen gegenereerde chunks gevonden, geen afbeelding opgeslagen.")