"""PIP LOCK entry: a character-consistency formula for AI video."""

LINES = (
    "PIP LOCK: fox courier, same face/voice",
    "1 SHEET front/side/back+6 expressions, white bg. Paste: 'Pip, 3-head-tall fox, cream muzzle, notched left ear, teal hoodie #0E7C7B, mustard scarf, brown satchel, amber eyes, flat 2D storybook' No paraphrasing anchors/palette.",
    "2 CONTINUITY seed=base+shot#; refs sheet+last frame .65-.8; LoRA .7 if supported; lock wardrobe/props/bg/scene; N end=N+1 start; retry: 1 change only.",
    "3 SHOT [anchors]+[1 verb]+[35mm eye-level slow push-in]+[light]+[style]; neg 'morphing face, outfit change, extra fingers, text, watermark, flicker'; 4-6s 24fps.",
    "4 SOUND 1 voice bright alto 150wpm -14LUFS; record first, animate to it; lip-sync stressed syllables 80ms lead; ambience -24dB, duck music -12dB, SFX on action.",
    "5 FINISH pick by face-match; deflicker, inpaint hands/eyes, 24-48fps pans only, upscale 2x last; export 1080x1920 H.264 16Mbps sRGB.",
    "6 FIX drift:raise ref/lower motion; outfit:repeat anchors/shorten; sync:retime/regen mouth; flicker:lock bg/lower cfg.",
)


def build_entry():
    return "\n".join(LINES)


ENTRY = build_entry()


def save(path, text):
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass


def main():
    print(ENTRY)
    save("/output/entry.txt", ENTRY)
    save("entry.txt", ENTRY)


if __name__ == "__main__":
    main()
