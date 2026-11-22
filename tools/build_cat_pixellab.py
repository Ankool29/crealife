"""Essai : sprites de chats générés par PixelLab (art/pixellab/*.png, chat
gris uni de profil, fond transparent) passés à la même moulinette que les
planches dessinées : lumière égalisée, posés sur la toile du jeu, masques de
pelage (_m1, _m2) pour le shader.

Usage : python tools/build_cat_pixellab.py
Sortie : assets/chat_pl/ (PNG + chat.json, même format que assets/chat_px/).
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

import build_cat_pixel as bp

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "art/pixellab"
OUT = ROOT / "assets/chat_pl"
# animation du jeu -> (préfixe des images PixelLab, pose pour les zones du corps)
ANIMS = {
    "marche": ("walk", "debout"), "repos": ("idle", "debout"), "manger": ("eating", "tete_basse"),
    "boire": ("drinking", "tete_basse"), "toilette": ("licking", "assis"), "accroupi": ("sitting", "debout"),
    "se_coucher": ("sitting-on-belly", "couche"), "couche": ("seated-on-belly-idle", "couche"),
    "sauter": ("jump", "debout"), "bailler": ("yawning", "debout"), "colere": ("angry", "debout"),
}


def load(path):
    im = np.asarray(Image.open(path).convert("RGBA")).astype(float) / 255.0
    a = im[..., 3] > 0.5
    ys, xs = np.where(a)
    sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    return im[sl][..., :3], a[sl]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {"size": [bp.W, bp.H], "anchor": [bp.W / 2, bp.H - 1], "animations": {},
                "head_top": -48, "body_center": [0, -22], "mouth": [26, -14]}
    for anim, (prefix, pose) in ANIMS.items():
        files = sorted(SRC.glob(f"{prefix}_[0-9]*.png"), key=lambda p: int(p.stem.split("_")[-1]))
        frames = bp.place(bp.normalize_light([load(f) for f in files]))
        names = []
        for i, img in enumerate(frames):
            name = f"{anim}_{i}"
            m1, m2 = bp.make_masks(img, pose)
            bp.save(img, OUT / f"{name}.png")
            bp.save(m1, OUT / f"{name}_m1.png")
            bp.save(m2, OUT / f"{name}_m2.png")
            names.append(name)
        manifest["animations"][anim] = names
        print(f"{anim}: {len(names)} images")
    (OUT / "chat.json").write_text(json.dumps(manifest, indent="\t"))


if __name__ == "__main__":
    main()
