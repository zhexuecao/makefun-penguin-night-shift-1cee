"""Write the entry picture to /output/entry.png.

The picture (entry.jpg, 1024x1024) shows a lone penguin on the night
shift at a tiny lighthouse: nightcap on, yawning, one flipper
propping its eyelid open and the other on the lamp crank, keeping
the beam lit for two sleepy blanket-tucked boats.  It was made with
an image model and revised through several edit rounds (feet flat on
the rock, beam landing on the nearer boat, crank grip, eyelid gag).
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(here, "entry.jpg"), "rb") as f:
        picture = f.read()
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(picture)


if __name__ == "__main__":
    main()
