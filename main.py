import os

ENTRY = """CHARACTER: Sheet first (turnaround + 4 expressions) = @MiloRef. Every gen: attach @MiloRef, seed 4217, first: "Milo, small orange tabby cat, big green eyes, blue knitted scarf, Pixar-style 3D."
QUALITY: 1080x1920 9:16, 24fps, Pixar-style 3D, warm key 3200K, motion 0.35; negative: morphing, extra limbs, flicker.
SOUND: Voice: ElevenLabs clone "MiloWarm" only. Same rain loop -18dB; piano motif 72 BPM, 4 notes/scene, ducked -12dB under voice; mix -14 LUFS.
WORKFLOW: Flux sheet -> keyframe/scene -> Kling i2v 5s (first=keyframe, last=next) -> last frame chains scenes -> CapCut+audio -> Topaz 2x. Template: [character]+[action]+[camera]+[lighting]+[style]+seed.
S1: Milo walks alone in rain, unlit lantern in paw, slow push-in, grey-blue light.
S2: Lantern lights warm gold, rain to sparkles, static camera, 3200K.
S3: Milo shares light with friends under one umbrella, slow pan right.
CHECK: seed 4217? @MiloRef? scarf+eyes same? MiloWarm? rain -18dB? Drift: ref weight up; flicker: motion 0.25."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
