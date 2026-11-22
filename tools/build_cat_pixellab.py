"""Sprites des chats, générés par PixelLab (art/pixellab/<animation>_<n>.png :
un chat gris uni de profil, tourné vers la droite, toile 92×92 transparente).

Chaque animation du jeu reprend des images d'une animation PixelLab. Les
images d'une même animation gardent le même cadrage (pas de tremblement).
La lumière du pelage est égalisée, puis on calcule les masques de pelage
(_m1, _m2) lus par src/view/shaders/cat.gdshader, avec les fonctions de
build_cat_pixel.py ; seules les zones du corps (tête, queue, pattes) sont
trouvées autrement : d'après l'œil et l'épaisseur de la silhouette, ce qui
marche aussi pour les poses inhabituelles (saut, toilette).

Usage : python tools/build_cat_pixellab.py
Sortie : assets/chat_pl/ (PNG + chat.json).
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

import build_cat_pixel as bp

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "art/pixellab"
OUT = ROOT / "assets/chat_pl"
W, H = 80, 64                    # toile du jeu (le saut monte haut)
# animation du jeu -> (animation PixelLab, images retenues ou None pour toutes, pose)
ANIMS = {
    "repos": ("idle", None, "debout"),
    "assis": ("licking", [0, 3, 0, 7, 0, 5], "assis"),
    "toilette": ("licking", None, "assis"),
    "marche": ("walk", None, "debout"),
    "manger": ("eating", None, "tete_basse"),
    "prendre": ("eating", [0, 1, 2, 3], "tete_basse"),
    "examiner": ("drinking", None, "tete_basse"),
    "pousser": ("sitting", None, "debout"),
    "frapper": ("angry", None, "debout"),
    "parler": ("yawning", None, "debout"),
    "dormir": ("seated-on-belly-idle", None, "couche"),
    "mort": ("seated-on-belly-idle", [0], "couche"),
    "sauter": ("jump", None, "debout"),
}


def load(name, i):
    im = np.asarray(Image.open(SRC / f"{name}_{i}.png").convert("RGBA")).astype(float) / 255.0
    return im[..., :3], im[..., 3] > 0.5


def lift_far_side(rgb, a):
    """Pattes du côté opposé : PixelLab les assombrit beaucoup, ce qui donne
    des pattes grises aux chats blancs. On garde l'effet, en plus léger."""
    lum = rgb @ [0.299, 0.587, 0.114]
    sat = rgb.max(-1) - rgb.min(-1)
    fur = a & (lum > 0.2) & (sat < 0.12)
    if not fur.any():
        return rgb
    ref = np.median(lum[fur])
    dark = fur & (lum < ref * 0.85)
    k = np.ones_like(lum)
    k[dark] = (lum[dark] + 0.6 * (ref * 0.85 - lum[dark])) / np.maximum(lum[dark], 1e-3)
    return np.clip(rgb * k[..., None], 0, 1)


def frame_box(frames):
    """Cadrage commun : pieds sur la dernière ligne, corps de la 1re image au milieu."""
    bottom = max(np.where(a)[0].max() for _, a in frames)
    opened = ndimage.binary_opening(frames[0][1], iterations=3)
    xs = np.where(opened.any(0))[0]
    cx = (xs.min() + xs.max()) / 2.0
    return int(round(W / 2 - cx)), H - 1 - bottom


def put(rgb, a, dx, dy):
    img = np.zeros((H, W, 4))
    ys, xs = np.where(a)
    ty, tx = ys + dy, xs + dx
    ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
    img[ty[ok], tx[ok], :3] = rgb[ys[ok], xs[ok]]
    img[ty[ok], tx[ok], 3] = 1
    return img


_eye = {}


def regions_from_shape(a, pose):
    """0 corps, 1 tête, 2 queue, 3 pattes. La tête : autour de l'œil. Queue
    et pattes : les parties fines de la silhouette, la queue à l'arrière."""
    yy, xx = np.mgrid[0:H, 0:W]
    reg = np.zeros((H, W), int)
    thick = ndimage.binary_opening(a, structure=np.ones((5, 5)))
    thin = a & ~thick
    ex, ey = _eye.get("pos") or _guess_eye(a)
    head = a & ((xx - ex) ** 2 / 11.0 ** 2 + (yy - ey - 2) ** 2 / 10.0 ** 2 < 1.0) & (xx > ex - 10)
    head |= a & (yy < ey) & (np.abs(xx - ex) < 7)                        # oreilles
    reg[head] = 1
    lab, n = ndimage.label(thin & ~head)
    tail_id, best = 0, 1e9
    for i in range(1, n + 1):
        part = lab == i
        if part.sum() < 4:
            continue
        x_rear = xx[part].min()
        if x_rear < best:
            best, tail_id = x_rear, i
    for i in range(1, n + 1):
        part = lab == i
        if part.sum() < 4:
            continue
        if i == tail_id and xx[part].mean() < ex - 20:
            reg[part] = 2
        elif yy[part].mean() > ey + 3:
            reg[part] = 3
    # pattes : les rangées du bas nettement plus étroites que le corps
    rest = a & (reg == 0)
    width = rest.sum(1)
    if width.max() > 0:
        y = H - 1
        while y > 0 and width[y] < 0.5 * width.max():
            y -= 1
        reg[(yy > y) & rest] = 3
    ys, xs = np.where(a)
    X = (xx - xs.min()) / max(1, xs.max() - xs.min())
    Y = (yy - ys.min()) / max(1, ys.max() - ys.min())
    return reg, X, Y


def _guess_eye(a):
    ys, xs = np.where(a)
    return xs.max() - 6, ys.min() + 8


def find_eye(img):
    rgb = img[..., :3]
    g = (rgb[..., 1] > rgb[..., 0] + 0.1) & (rgb[..., 1] > rgb[..., 2] + 0.05) & (img[..., 3] > 0)
    if not g.any():
        return None
    lab, n = ndimage.label(g)
    sizes = ndimage.sum(g, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    if sizes[k - 1] < 2:
        return None
    ys, xs = np.where(lab == k)
    return float(xs.mean()), float(ys.mean())


bp.W, bp.H = W, H
bp.regions = regions_from_shape


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    manifest = {"size": [W, H], "anchor": [W / 2, H - 1], "animations": {},
                "head_top": -44, "body_center": [0, -22], "mouth": [26, -14]}
    for anim, (src, keep, pose) in ANIMS.items():
        count = len(list(SRC.glob(f"{src}_[0-9]*.png")))
        raw = [load(src, i) for i in range(count)]
        raw = [(lift_far_side(rgb, a), a) for rgb, a in raw]
        raw = bp.normalize_light(raw)
        dx, dy = frame_box(raw)
        imgs = [put(rgb, a, dx, dy) for rgb, a in raw]
        names = []
        last_eye = None
        built = {}
        for i in (keep if keep is not None else range(count)):
            name = f"{anim}_{i}"
            if i not in built:
                img = imgs[i]
                eye = find_eye(img)
                if eye is None or (last_eye and np.hypot(eye[0] - last_eye[0], eye[1] - last_eye[1]) > 12):
                    eye = last_eye
                last_eye = eye
                _eye["pos"] = eye
                m1, m2 = bp.make_masks(img, pose)
                bp.save(img, OUT / f"{name}.png")
                bp.save(m1, OUT / f"{name}_m1.png")
                bp.save(m2, OUT / f"{name}_m2.png")
                built[i] = name
            names.append(built[i])
        manifest["animations"][anim] = names
        print(f"{anim} : {len(names)} images")
    (OUT / "chat.json").write_text(json.dumps(manifest, indent="\t"))


if __name__ == "__main__":
    main()
