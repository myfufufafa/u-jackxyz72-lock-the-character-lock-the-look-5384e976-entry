"""Write the locked-character AI video formula to /output/entry.txt."""

import os

FORMULA = (
    "1 LOCK TARA. Sheet: front/side/back,6 faces,4 poses. Paste verbatim: "
    "'Tara,10,round face,7 nose freckles,gap tooth,copper "
    "jaw bob,teal hoodie#0E7C7B,mustard scarf#E9B44C,navy shorts,sneakers,"
    "4-head body,flat gouache,ink outline.' Seed4177+sheet as char ref"
    "(w.8)+LoRA/adapter if supported; vary action/place.\n"
    "2 SHOT '[ID]+[1 action]+[wide/med/close,lens,move]+[place,time]+warm "
    "key,soft shadow. Neg:new outfit,extra fingers,face change,text.' "
    "5s/shot.\n"
    "3 CONTINUITY reuse seed/refs/wardrobe/props/bg plate; start from "
    "last frame(img2vid) or match-cut on motion; check scarf side,"
    "freckles,hex vs sheet.\n"
    "4 VOICE 1 preset/clone locked: bright,pitch+2,145wpm. Lines "
    "first,\u226412 words/5s; lip-sync to track,stressed vowels; "
    "ambience-24dB,music-18dB under speech,SFX on action.\n"
    "5 QC 720p,best of4,upscale2x,interp.24fps if smooth; denoise/"
    "deflicker,inpaint hands/face; export1080x1920 H.264 CRF16,-14LUFS.\n"
    "FIX drift>ref w.9,regen still; outfit>restate ID+neg; lips>shorten "
    "line; flicker>lower motion."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
